"""
INDstocks Smart Orders (GTT) API

Multi-leg Good Till Triggered orders with stop-loss and target legs.
Also supports Trigger orders.
"""

from typing import Dict, Any, Optional


class SmartOrdersAPI:
    """Smart Order (GTT) and Trigger order APIs."""

    def __init__(self, client):
        self._client = client

    async def place_smart_order(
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
        trigger_price: Optional[float] = None,
        trigger_limit_price: Optional[float] = None,
        sl_trigger_price: Optional[float] = None,
        tgt_trigger_price: Optional[float] = None,
        sl_limit_price: Optional[float] = None,
        tgt_limit_price: Optional[float] = None,
    ) -> Dict[str, Any]:
        """
        Place a new multi-leg smart order (GTT).

        Args:
            txn_type: "BUY" or "SELL"
            exchange: "NSE" (smart orders currently NSE only)
            segment: "EQUITY" or "DERIVATIVE"
            product: Equity: "CNC", "INTRADAY"; Derivative: "MARGIN", "INTRADAY"
            order_type: "LIMIT", "MARKET", or "TRIGGER"
            validity: "DAY"
            security_id: Instrument identifier.
            qty: Order quantity.
            algo_id: "99999" for NSE.
            limit_price: Required for LIMIT orders.
            trigger_price: Required for TRIGGER orders. Must be multiple of tick size.
                           BUY: must be > CMP, SELL: must be < CMP.
            trigger_limit_price: Optional limit for trigger-limit orders.
            sl_trigger_price: Stop-loss trigger price (requires sl_limit_price).
            tgt_trigger_price: Target trigger price (requires tgt_limit_price).
            sl_limit_price: Stop-loss limit price.
            tgt_limit_price: Target limit price.

        Returns:
            dict with order_data containing parent and child order details.

        Note:
            Creates a parent order (sent to exchange) and a child GTT order (with SL/target legs).
            The child order only activates after the parent is executed.
            Parent and child must be modified/cancelled separately.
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
        }

        if limit_price is not None:
            body["limit_price"] = limit_price
        if trigger_price is not None:
            body["trigger_price"] = trigger_price
        if trigger_limit_price is not None:
            body["trigger_limit_price"] = trigger_limit_price
        if sl_trigger_price is not None:
            body["sl_trigger_price"] = sl_trigger_price
        if tgt_trigger_price is not None:
            body["tgt_trigger_price"] = tgt_trigger_price
        if sl_limit_price is not None:
            body["sl_limit_price"] = sl_limit_price
        if tgt_limit_price is not None:
            body["tgt_limit_price"] = tgt_limit_price

        return await self._client.post("/smart/order", json_data=body, rate_limit_category="order")

    async def modify_smart_order(
        self,
        order_id: str,
        segment: str,
        algo_id: str,
        order_type: Optional[str] = None,
        qty: Optional[int] = None,
        limit_price: Optional[float] = None,
        trigger_price: Optional[float] = None,
        trigger_limit_price: Optional[float] = None,
        sl_trigger_price: Optional[float] = None,
        tgt_trigger_price: Optional[float] = None,
        sl_limit_price: Optional[float] = None,
        tgt_limit_price: Optional[float] = None,
    ) -> Dict[str, Any]:
        """
        Modify a pending smart order.

        Args:
            order_id: The order ID to modify (parent or child).
            segment: "EQUITY" or "DERIVATIVE"
            algo_id: "99999"
            order_type: Must match the existing order type if provided.
            qty: New quantity.
            limit_price: New limit price.
            trigger_price: New trigger price.
            trigger_limit_price: New trigger limit.
            sl_trigger_price: New SL trigger.
            tgt_trigger_price: New target trigger.
            sl_limit_price: New SL limit.
            tgt_limit_price: New target limit.

        Returns:
            API response dict.

        Note:
            order_type must match the existing order's type — mismatch will be rejected.
            Modify parent and child orders separately using their respective order IDs.
        """
        body: Dict[str, Any] = {
            "order_id": order_id,
            "segment": segment,
            "algo_id": algo_id,
        }

        if order_type is not None:
            body["order_type"] = order_type
        if qty is not None:
            body["qty"] = qty
        if limit_price is not None:
            body["limit_price"] = limit_price
        if trigger_price is not None:
            body["trigger_price"] = trigger_price
        if trigger_limit_price is not None:
            body["trigger_limit_price"] = trigger_limit_price
        if sl_trigger_price is not None:
            body["sl_trigger_price"] = sl_trigger_price
        if tgt_trigger_price is not None:
            body["tgt_trigger_price"] = tgt_trigger_price
        if sl_limit_price is not None:
            body["sl_limit_price"] = sl_limit_price
        if tgt_limit_price is not None:
            body["tgt_limit_price"] = tgt_limit_price

        return await self._client.post("/smart/order/modify", json_data=body, rate_limit_category="order")

    async def cancel_smart_order(self, order_id: str, segment: str) -> Dict[str, Any]:
        """
        Cancel a pending smart order.

        Args:
            order_id: The order ID to cancel (parent or child).
            segment: "EQUITY" or "DERIVATIVE"

        Returns:
            API response dict.

        Note:
            Cancel parent and child orders separately.
        """
        return await self._client.post(
            "/smart/order/cancel",
            json_data={"order_id": order_id, "segment": segment},
            rate_limit_category="order",
        )
