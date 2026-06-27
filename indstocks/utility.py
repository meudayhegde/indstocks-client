"""
INDstocks Utility APIs

Option chain, expiry dates, and Greeks calculation.
"""

from typing import Dict, Any, List


class UtilityAPI:
    """Utility APIs for option chain, expiries, and Greeks."""

    def __init__(self, client):
        self._client = client

    async def get_option_chain(
        self, token: str, count: int, expiry: str
    ) -> List[Dict[str, Any]]:
        """
        Get option chain for a specific instrument and expiry.

        Args:
            token: Index token (e.g., "NIDX_40000001" for NIFTY).
            count: Number of strikes on each side.
            expiry: Expiry date in DD-MMM-YYYY format (e.g., "17-JUL-2025").

        Returns:
            List of option instruments with: exchange, symbol, token,
            optionType (CE/PE), strikePrice, pricePrecision, tickSize, lotSize

        Status: Coming Soon
        """
        result = await self._client.get(
            "/option-chain",
            json_data={
                "token": token,
                "count": str(count),
                "expiry": expiry,
            },
            rate_limit_category="data",
        )
        return result.get("data", [])

    async def get_option_chain_symbols(self, token: str) -> Dict[str, Any]:
        """
        Get available expiry dates for option symbols.

        Args:
            token: Index token (e.g., "NIDX_40000001").

        Returns:
            dict with expiries list in DD-MMM-YYYY format, sorted chronologically.

        Status: Coming Soon
        """
        return await self._client.get(
            "/option-chain-symbols",
            json_data={"token": token},
            rate_limit_category="data",
        )

    async def get_greeks(self, tokens: List[str]) -> List[Dict[str, Any]]:
        """
        Calculate option Greeks for specified instruments.

        Args:
            tokens: List of instrument tokens in NFO_TOKEN or BFO_TOKEN format.
                    Example: ["NFO_43797", "BFO_43798"]

        Returns:
            List of dicts with: iv, delta, gamma, theta, vega

        Status: Coming Soon
        """
        result = await self._client.post(
            "/greeks",
            json_data=tokens,  # API accepts raw array
            rate_limit_category="data",
        )
        return result.get("data", [])
