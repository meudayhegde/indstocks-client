"""
INDstocks WebSocket Client

Real-time streaming for price feeds and order updates.
"""

import asyncio
import json
import logging
from typing import Optional, Callable, Awaitable, List

import websockets
from websockets.client import WebSocketClientProtocol

logger = logging.getLogger(__name__)

# WebSocket endpoints
WS_PRICES_URL = "wss://ws-prices.indstocks.com/api/v1/ws/prices"
WS_ORDERS_URL = "wss://ws-order-updates.indstocks.com/api/v1/ws/trades"

# Callback types
PriceCallback = Callable[[dict], Awaitable[None]]
OrderCallback = Callable[[dict], Awaitable[None]]


class WebSocketClient:
    """
    WebSocket client for INDstocks real-time streaming.

    Supports:
    - Price feed (LTP and full quotes)
    - Order status & trade updates

    Usage:
        ws = client.websocket()

        # Define async callbacks
        async def on_ltp(data):
            print(f"LTP: {data}")

        async def on_order(data):
            print(f"Order update: {data}")

        # Start price feed
        await ws.subscribe_prices(["NSE:2885"], mode="ltp", callback=on_ltp)

        # Start order updates
        await ws.subscribe_orders(callback=on_order)

        # Run until disconnected
        await ws.run_forever()
    """

    def __init__(self, access_token: str):
        self._access_token = access_token
        self._price_ws: Optional[WebSocketClientProtocol] = None
        self._order_ws: Optional[WebSocketClientProtocol] = None
        self._price_callbacks: List[PriceCallback] = []
        self._order_callbacks: List[OrderCallback] = []
        self._running = False
        self._tasks: List[asyncio.Task] = []

    @property
    def is_connected(self) -> bool:
        """Check if any WebSocket connections are active."""
        return self._running

    def on_price(self, callback: PriceCallback):
        """Register a callback for price feed messages."""
        self._price_callbacks.append(callback)

    def on_order(self, callback: OrderCallback):
        """Register a callback for order update messages."""
        self._order_callbacks.append(callback)

    async def subscribe_prices(
        self,
        instruments: List[str],
        mode: str = "ltp",
        callback: Optional[PriceCallback] = None,
    ):
        """
        Subscribe to real-time price feed.

        Args:
            instruments: List of instrument tokens in SEGMENT:TOKEN format.
                         Example: ["NSE:2885", "BSE:500325", "NFO:51011", "NIDX:26000"]
            mode: "ltp" for last traded price only, "quote" for full quote.
            callback: Optional async callback for price updates.

        Note:
            Max 3000 instruments per connection.
            Max 3 active connections per user.
        """
        if callback:
            self._price_callbacks.append(callback)

        subscribe_msg = json.dumps({
            "action": "subscribe",
            "mode": mode,
            "instruments": instruments,
        })

        await self._connect_price_feed(subscribe_msg)

    async def unsubscribe_prices(self, instruments: List[str], mode: str = "ltp"):
        """Unsubscribe from specific instruments on the price feed."""
        if self._price_ws:
            msg = json.dumps({
                "action": "unsubscribe",
                "mode": mode,
                "instruments": instruments,
            })
            await self._price_ws.send(msg)

    async def subscribe_orders(self, callback: Optional[OrderCallback] = None):
        """
        Subscribe to order status and trade updates.

        Args:
            callback: Optional async callback for order updates.
        """
        if callback:
            self._order_callbacks.append(callback)

        subscribe_msg = json.dumps({
            "action": "subscribe",
            "mode": "order_updates",
        })

        await self._connect_order_feed(subscribe_msg)

    async def _connect_price_feed(self, subscribe_msg: str):
        """Connect to the price feed WebSocket."""
        if self._price_ws:
            await self._price_ws.send(subscribe_msg)
            return

        async def listen():
            try:
                async with websockets.connect(
                    WS_PRICES_URL,
                    additional_headers={"Authorization": self._access_token},
                    ping_interval=30,
                    ping_timeout=10,
                ) as ws:
                    self._price_ws = ws
                    await ws.send(subscribe_msg)
                    logger.info("Connected to price feed WebSocket")

                    async for message in ws:
                        data = json.loads(message)
                        for cb in self._price_callbacks:
                            try:
                                await cb(data)
                            except Exception as e:
                                logger.error(f"Price callback error: {e}")
            except asyncio.CancelledError:
                pass
            except Exception as e:
                logger.error(f"Price feed error: {e}")
            finally:
                self._price_ws = None

        task = asyncio.create_task(listen())
        self._tasks.append(task)

    async def _connect_order_feed(self, subscribe_msg: str):
        """Connect to the order updates WebSocket."""
        if self._order_ws:
            await self._order_ws.send(subscribe_msg)
            return

        async def listen():
            try:
                async with websockets.connect(
                    WS_ORDERS_URL,
                    additional_headers={"Authorization": self._access_token},
                    ping_interval=30,
                    ping_timeout=10,
                ) as ws:
                    self._order_ws = ws
                    await ws.send(subscribe_msg)
                    logger.info("Connected to order updates WebSocket")

                    async for message in ws:
                        data = json.loads(message)
                        for cb in self._order_callbacks:
                            try:
                                await cb(data)
                            except Exception as e:
                                logger.error(f"Order callback error: {e}")
            except asyncio.CancelledError:
                pass
            except Exception as e:
                logger.error(f"Order feed error: {e}")
            finally:
                self._order_ws = None

        task = asyncio.create_task(listen())
        self._tasks.append(task)

    async def run_forever(self):
        """Block until all WebSocket connections are closed."""
        self._running = True
        try:
            if self._tasks:
                await asyncio.gather(*self._tasks)
        except asyncio.CancelledError:
            pass
        finally:
            self._running = False

    async def close(self):
        """Close all WebSocket connections."""
        for task in self._tasks:
            task.cancel()
        if self._tasks:
            await asyncio.gather(*self._tasks, return_exceptions=True)
        self._tasks.clear()
        self._price_ws = None
        self._order_ws = None
        self._running = False
        self._price_callbacks.clear()
        self._order_callbacks.clear()
