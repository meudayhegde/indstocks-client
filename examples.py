"""
INDstocks API Client — Usage Examples

Comprehensive examples demonstrating all API capabilities.
"""

import asyncio
from indstocks import INDstocksClient


# ============================================================
# 1. Basic Setup & User Management
# ============================================================

async def example_user_management():
    """Get user profile and account funds."""
    async with INDstocksClient(access_token="YOUR_TOKEN") as client:
        # Get profile
        profile = await client.user.get_profile()
        print("Profile:", profile["data"])

        # Get funds
        funds = await client.user.get_funds()
        data = funds["data"]
        print(f"SOD Balance: ₹{data['sod_balance']}")
        print(f"Withdrawal Balance: ₹{data['withdrawal_balance']}")
        print(f"Realized P&L: ₹{data['realized_pnl']}")
        print(f"Unrealized P&L: ₹{data['unrealized_pnl']}")


# ============================================================
# 2. Market Data
# ============================================================

async def example_market_data():
    """Fetch real-time quotes and historical data."""
    async with INDstocksClient(access_token="YOUR_TOKEN") as client:
        # Full quotes with all details
        quotes = await client.market_data.get_full_quotes("NSE_3045,NSE_11536")
        for code, data in quotes["data"].items():
            print(f"{code}: ₹{data['live_price']} ({data['day_change_percentage']}%)")

        # Lightweight LTP only
        ltp = await client.market_data.get_ltp("NSE_3045,NSE_11536")
        print("LTP:", ltp["data"])

        # Market depth
        depth = await client.market_data.get_market_depth("NSE_3045")
        print("Depth:", depth["data"])

        # Historical candles (1-minute, last 7 days max)
        import time
        end = int(time.time() * 1000)
        start = end - 86400000  # 1 day ago
        candles = await client.market_data.get_historical(
            interval="1minute",
            scrip_codes="NSE_3045",
            start_time=start,
            end_time=end,
        )
        print(f"Got {len(candles['data']['candles'])} candles")


# ============================================================
# 3. Instruments Master
# ============================================================

async def example_instruments():
    """Download and parse instrument master."""
    async with INDstocksClient(access_token="YOUR_TOKEN") as client:
        # Raw CSV
        csv_data = await client.instruments.get_instruments("equity")

        # Parsed as list of dicts
        instruments = await client.instruments.get_instruments_parsed("fno")
        # Find NIFTY futures
        nifty_futures = [
            i for i in instruments
            if "NIFTY" in i.get("TRADING_SYMBOL", "") and i.get("OPTION_TYPE", "") == ""
        ]
        print("NIFTY Futures:", nifty_futures[:3])


# ============================================================
# 4. Standard Orders
# ============================================================

async def example_orders():
    """Place, modify, cancel, and track orders."""
    async with INDstocksClient(access_token="YOUR_TOKEN") as client:
        # Place a LIMIT buy order
        order = await client.orders.place_order(
            txn_type="BUY",
            exchange="NSE",
            segment="EQUITY",
            product="CNC",
            order_type="LIMIT",
            validity="DAY",
            security_id="3045",
            qty=1,
            limit_price=790.00,
            algo_id="99999",
        )
        order_id = order["data"]["order_id"]
        print(f"Order placed: {order_id}")

        # Get order book (all orders for the day)
        order_book = await client.orders.get_order_book()
        for o in order_book:
            print(f"  {o['id']}: {o['name']} {o['txn_type']} "
                  f"Qty:{o['requested_qty']} Status:{o['status']}")

        # Get single order details
        detail = await client.orders.get_order(order_id, "EQUITY")
        print("Order detail:", detail["data"])

        # Modify order
        modified = await client.orders.modify_order(
            order_id=order_id,
            segment="EQUITY",
            qty=2,
            limit_price=791.00,
        )

        # Cancel order
        cancelled = await client.orders.cancel_order(order_id, "EQUITY")

        # Get trades for an order
        trades = await client.orders.get_trades("DRV-2049")

        # Get trade book
        trade_book = await client.orders.get_trade_book("DERIVATIVE")
        for t in trade_book:
            print(f"  Trade: {t['scrip_code']} Qty:{t['quantity']} @ ₹{t['price']}")


# ============================================================
# 5. Smart Orders (GTT)
# ============================================================

async def example_smart_orders():
    """Place smart orders with stop-loss and target legs."""
    async with INDstocksClient(access_token="YOUR_TOKEN") as client:
        # LIMIT order with stop-loss and target
        smart = await client.smart_orders.place_smart_order(
            txn_type="BUY",
            exchange="NSE",
            segment="DERIVATIVE",
            product="MARGIN",
            order_type="LIMIT",
            validity="DAY",
            security_id="51011",
            qty=75,
            limit_price=37,
            sl_trigger_price=34,
            sl_limit_price=33,
            tgt_trigger_price=41,
            tgt_limit_price=38,
            algo_id="99999",
        )

        # Response contains both parent and child order IDs
        order_data = smart["data"]["order_data"][0]
        parent_id = order_data["order_id"]
        child_id = order_data["child_order_details"]["order_id"]
        print(f"Parent: {parent_id}, Child: {child_id}")

        # Modify parent order
        await client.smart_orders.modify_smart_order(
            order_id=parent_id,
            segment="DERIVATIVE",
            algo_id="99999",
            order_type="LIMIT",
            qty=100,
            limit_price=36.5,
        )

        # Cancel child order separately
        await client.smart_orders.cancel_smart_order(child_id, "DERIVATIVE")

        # Trigger-Market order
        trigger = await client.smart_orders.place_smart_order(
            txn_type="BUY",
            exchange="NSE",
            segment="EQUITY",
            product="CNC",
            order_type="TRIGGER",
            validity="DAY",
            security_id="3045",
            qty=10,
            trigger_price=1520.00,
            algo_id="99999",
        )

        # Trigger-Limit order
        trigger_limit = await client.smart_orders.place_smart_order(
            txn_type="BUY",
            exchange="NSE",
            segment="DERIVATIVE",
            product="MARGIN",
            order_type="TRIGGER",
            validity="DAY",
            security_id="51011",
            qty=75,
            trigger_price=38.50,
            trigger_limit_price=38.75,
            algo_id="99999",
        )


# ============================================================
# 6. Margin Calculator
# ============================================================

async def example_margin():
    """Calculate margin before placing an order."""
    async with INDstocksClient(access_token="YOUR_TOKEN") as client:
        margin = await client.margin.calculate_margin(
            segment="DERIVATIVE",
            exchange="NSE",
            security_id="40131",
            txn_type="BUY",
            quantity=75,
            price=10,
            product="MARGIN",
        )
        data = margin["data"]
        print(f"Total Margin: ₹{data['total_margin']}")
        print(f"Brokerage: ₹{data['brokerage']}")
        print(f"Total Charges: ₹{data['charges']['total_charges']}")
        print(f"GST: ₹{data['charges']['gst']}")
        print(f"STT: ₹{data['charges']['stt']}")


# ============================================================
# 7. Portfolio
# ============================================================

async def example_portfolio():
    """Check holdings and positions."""
    async with INDstocksClient(access_token="YOUR_TOKEN") as client:
        # Equity holdings (Demat)
        holdings = await client.portfolio.get_holdings()
        for h in holdings:
            print(f"{h['trading_symbol']}: {h['quantity']} shares, "
                  f"Avg ₹{h['average_price']}, P&L ₹{h['pnl_absolute']}")

        # Derivative positions
        positions = await client.portfolio.get_positions("derivative", "margin")
        for p in positions.get("net_positions", []):
            print(f"{p['trading_symbol']}: Qty {p['net_quantity']}, "
                  f"P&L ₹{p['pnl_absolute']}")

        # Equity intraday positions
        eq_positions = await client.portfolio.get_positions("equity", "intraday")


# ============================================================
# 8. Utility APIs
# ============================================================

async def example_utility():
    """Option chain and Greeks (Coming Soon)."""
    async with INDstocksClient(access_token="YOUR_TOKEN") as client:
        # Get option chain for NIFTY
        chain = await client.utility.get_option_chain(
            token="NIDX_40000001",
            count=10,
            expiry="17-JUL-2025",
        )
        for opt in chain:
            print(f"{opt['symbol']}: {opt['optionType']} {opt['strikePrice']}")

        # Get available expiries
        expiries = await client.utility.get_option_chain_symbols("NIDX_40000001")
        print("Available expiries:", expiries["data"]["expiries"])

        # Get Greeks
        greeks = await client.utility.get_greeks(["NFO_43797", "BFO_43798"])
        for g in greeks:
            print(f"Delta: {g['delta']:.4f}, Theta: {g['theta']:.2f}")


# ============================================================
# 9. WebSocket Streaming
# ============================================================

async def example_websocket():
    """Real-time price and order streaming."""
    async with INDstocksClient(access_token="YOUR_TOKEN") as client:
        ws = client.websocket()

        # Define callbacks
        async def on_ltp(data):
            instrument = data.get("instrument", "")
            ltp = data.get("data", {}).get("ltp", 0)
            print(f"[LTP] {instrument}: ₹{ltp}")

        async def on_quote(data):
            print(f"[Quote] {data}")

        async def on_order_update(data):
            order_id = data.get("order_id", "")
            status = data.get("order_status", "")
            print(f"[Order] {order_id}: {status}")

        # Subscribe
        await ws.subscribe_prices(
            instruments=["NSE:2885", "NSE:3045", "NSE:11536"],
            mode="ltp",
        )
        ws.on_price(on_ltp)
        ws.on_price(on_quote)

        await ws.subscribe_orders()
        ws.on_order(on_order_update)

        # Run until interrupted
        try:
            await ws.run_forever()
        except KeyboardInterrupt:
            await ws.close()


# ============================================================
# 10. Error Handling
# ============================================================

async def example_error_handling():
    """Robust error handling pattern."""
    from indstocks import (
        TokenException,
        InputException,
        OrderException,
        NetworkException,
    )

    async with INDstocksClient(
        access_token="YOUR_TOKEN",
        max_retries=3,
        rate_limit_pause=True,
    ) as client:
        try:
            order = await client.orders.place_order(
                txn_type="BUY",
                exchange="NSE",
                segment="EQUITY",
                product="CNC",
                order_type="LIMIT",
                validity="DAY",
                security_id="3045",
                qty=1,
                limit_price=790.00,
                algo_id="99999",
            )
            print(f"Success: {order['data']['order_id']}")

        except TokenException:
            print("Authentication failed — refresh your access token")
        except InputException as e:
            print(f"Invalid parameters: {e}")
        except OrderException as e:
            print(f"Order rejected: {e}")
        except NetworkException:
            print("Network error — will retry automatically")


# ============================================================
# Run examples
# ============================================================

if __name__ == "__main__":
    asyncio.run(example_user_management())
