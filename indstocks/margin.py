"""
INDstocks Margin Calculator API

Pre-trade margin estimation with charges breakdown.
"""

from typing import Dict, Any


class MarginAPI:
    """Margin calculator API."""

    def __init__(self, client):
        self._client = client

    async def calculate_margin(
        self,
        segment: str,
        exchange: str,
        security_id: str,
        txn_type: str,
        quantity: int,
        price: float,
        product: str,
    ) -> Dict[str, Any]:
        """
        Calculate margin requirement for a prospective order.

        Args:
            segment: "EQUITY" or "DERIVATIVE"
            exchange: "NSE" or "BSE"
            security_id: Instrument identifier.
            txn_type: "BUY" or "SELL"
            quantity: Order quantity.
            price: Price per unit.
            product: "CNC", "INTRADAY", or "MARGIN"

        Returns:
            dict with margin fields:
                total_margin, span_margin, hedge_benefit, exposure_margin,
                available_balance, var_margin, insufficient_balance,
                delivery_margin, brokerage
            And charges breakdown:
                stt, exchange_charges, stamp_duty, sebi_turn_over_charges,
                brokerage (₹5 flat), gst (18%), IPFTCharges, total_charges

        Note:
            All amounts in INR. Brokerage is flat ₹5 per order.
        """
        return await self._client.get(
            "/margin",
            json_data={
                "segment": segment,
                "exchange": exchange,
                "securityID": security_id,
                "txnType": txn_type,
                "quantity": str(quantity),
                "price": str(price),
                "product": product,
            },
            rate_limit_category="order",
        )
