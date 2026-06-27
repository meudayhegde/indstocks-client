"""
INDstocks Portfolio & Holdings API

Equity holdings (Demat) and open positions.
"""

from typing import Dict, Any, List


class PortfolioAPI:
    """Portfolio, holdings, and positions APIs."""

    def __init__(self, client):
        self._client = client

    async def get_holdings(self) -> List[Dict[str, Any]]:
        """
        Get current equity holdings from Demat account.

        Returns:
            List of holding dicts with: security_id, trading_symbol, exchange_segment,
            isin, quantity, average_price, last_traded_price, close_price,
            market_value, pnl_absolute, pnl_percent
        """
        result = await self._client.get("/portfolio/holdings")
        return result.get("data", [])

    async def get_positions(
        self, segment: str, product: str
    ) -> Dict[str, Any]:
        """
        Get open positions including intraday and F&O.

        Args:
            segment: "equity" or "derivative"
            product: For derivative: "margin", "intraday"
                     For equity: "cnc", "intraday"

        Returns:
            dict with net_positions and day_positions lists.
            Each position has: security_id, trading_symbol, exchange_segment,
            net_quantity, average_price, last_traded_price, market_value,
            pnl_absolute, multiplier, position_type
        """
        result = await self._client.get(
            "/portfolio/positions",
            params={"segment": segment, "product": product},
        )
        data = result.get("data", {})
        # API may return a list directly instead of {net_positions, day_positions}
        if isinstance(data, list):
            return {"net_positions": data, "day_positions": []}
        return data
