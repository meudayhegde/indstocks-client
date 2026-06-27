"""
INDstocks Order Management API

Place, modify, cancel orders. Order book, trade book, trade details.
"""

from typing import Dict, Any, Optional, List


class OrdersAPI:
    """Standard order management APIs."""

    def __init__(self, client):
        self._client = client

    async def place_order(
        self,
        txn_type: str,
        exchange: str,
        segment: str,
        product: str,
        order_type: str,
        validity: str,
        security_id: str,
        qty: int,
        algo_id: str,
        limit_price: Optional[float] = None,
        is_amo: bool = False,
    ) -> Dict[str, Any]:
        """
        Place a new standard order.

        Args:
            txn_type: "BUY" or "SELL"
            exchange: "NSE" or "BSE"
            segment: "EQUITY" or "DERIVATIVE"
            product: "CNC", "INTRADAY", or "MARGIN"
            order_type: "LIMIT" or "MARKET" (MARKET is converted to LIMIT at live price)
            validity: "DAY" or "IOC"
            security_id: Instrument identifier from instruments master.
            qty: Order quantity.
            algo_id: "99999" for NSE, "9999999999999999" for BSE.
            limit_price: Required for LIMIT orders.
            is_amo: True for After Market Orders, default False.

        Returns:
            dict with order_id and order_status.

        Note:
            MARKET orders are automatically converted to LIMIT at the current live price.
        """
        body: Dict[str, Any] = {
            "txn_type": txn_type,
            "exchange": exchange,
            "segment": segment,
            "product": product,
            "order_type": order_type,
            "validity": validity,
            "security_id": security_id,
            "qty": qty,
            "algo_id": algo_id,
            "is_amo": is_amo,
        }
        if limit_price is not None:
            body["limit_price"] = limit_price

        return await self._client.post("/order", json_data=body, rate_limit_category="order")

    async def modify_order(
        self,
        order_id: str,
        segment: str,
        qty: int,
        limit_price: float,
    ) -> Dict[str, Any]:
        """
        Modify a pending standard order.

        Args:
            order_id: The order ID to modify.
            segment: "EQUITY" or "DERIVATIVE"
            qty: New quantity.
            limit_price: New limit price.

        Returns:
            API response dict.
        """
        return await self._client.post(
            "/order/modify",
            json_data={
                "order_id": order_id,
                "segment": segment,
                "qty": qty,
                "limit_price": limit_price,
            },
            rate_limit_category="order",
        )

    async def cancel_order(self, order_id: str, segment: str) -> Dict[str, Any]:
        """
        Cancel a pending standard order.

        Args:
            order_id: The order ID to cancel.
            segment: "EQUITY" or "DERIVATIVE"

        Returns:
            API response dict.
        """
        return await self._client.post(
            "/order/cancel",
            json_data={"order_id": order_id, "segment": segment},
            rate_limit_category="order",
        )

    async def get_order_book(self) -> List[Dict[str, Any]]:
        """
        Get all orders for the current trading day.

        Returns:
            List of order dicts with fields: id, exch_order_id, name, security_id,
            txn_type, exchange, segment, product, order_type, validity,
            requested_qty, traded_qty, requested_price, traded_price,
            sl_trigger_price, sl_limit_price, tgt_trigger_price, tgt_limit_price,
            status, extra_info, created_at, updated_at
        """
        result = await self._client.get("/order-book", rate_limit_category="order")
        data = result.get("data")
        if data is None:
            return []
        return data if isinstance(data, list) else [data]

    async def get_order(self, order_id: str, segment: str) -> Dict[str, Any]:
        """
        Get complete details for a single order.

        Args:
            order_id: The order ID.
            segment: "EQUITY" or "DERIVATIVE"

        Returns:
            Full order detail dict.
        """
        return await self._client.get(
            "/order",
            json_data={"order_id": order_id, "segment": segment},
            rate_limit_category="order",
        )

    async def get_trades(self, order_id: str) -> List[Dict[str, Any]]:
        """
        Get executed trades for a specific order.

        Args:
            order_id: The order ID.

        Returns:
            List of trade dicts with: trade_id, order_id, exchange_order_id,
            exchange_trade_id, exchange_segment, security_id, trading_symbol,
            transaction_type, product_type, quantity, price, trade_timestamp
        """
        result = await self._client.get(f"/trades/{order_id}", rate_limit_category="order")
        return result.get("data", [])

    async def get_trade_book(self, segment: str) -> List[Dict[str, Any]]:
        """
        Get all executed trades for a segment.

        Args:
            segment: "EQUITY" or "DERIVATIVE"

        Returns:
            List of trade dicts with: fill_id, exch_order_id, quantity,
            price, trade_date, trade_serial_no, scrip_code
        """
        result = await self._client.get(
            "/trade-book",
            params={"segment": segment},
            rate_limit_category="order",
        )
        data = result.get("data")
        if data is None:
            return []
        return data if isinstance(data, list) else [data]
