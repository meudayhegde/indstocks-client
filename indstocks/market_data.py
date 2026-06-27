"""
INDstocks Market Data APIs

Real-time quotes: full snapshot, LTP, and market depth.
"""

from typing import Dict, Any


class MarketDataAPI:
    """Market data and real-time quote APIs."""

    def __init__(self, client):
        self._client = client

    async def get_full_quotes(self, scrip_codes: str) -> Dict[str, Any]:
        """
        Get full market snapshot for up to 1000 instruments.

        Args:
            scrip_codes: Comma-separated instrument IDs in SEGMENT_TOKEN format.
                         Example: "NSE_3045,NSE_11536"

        Returns:
            dict keyed by scrip code with: live_price, day_change, day_change_percentage,
            day_low, day_high, day_open, prev_close, 52week_high, 52week_low,
            upper_circuit, lower_circuit, market_depth, volume
        """
        return await self._client.get(
            "/market/quotes/full",
            params={"scrip-codes": scrip_codes},
            rate_limit_category="quote",
        )

    async def get_ltp(self, scrip_codes: str) -> Dict[str, Any]:
        """
        Get lightweight last traded price only.

        Args:
            scrip_codes: Comma-separated instrument IDs.

        Returns:
            dict keyed by scrip code with: live_price
        """
        return await self._client.get(
            "/market/quotes/ltp",
            params={"scrip-codes": scrip_codes},
            rate_limit_category="quote",
        )

    async def get_market_depth(self, scrip_codes: str) -> Dict[str, Any]:
        """
        Get 5-level market depth (bid/ask ladder).

        Args:
            scrip_codes: Comma-separated instrument IDs.

        Returns:
            dict with market_depth containing aggregate and depth arrays.
        """
        return await self._client.get(
            "/market/quotes/mkt",
            params={"scrip-codes": scrip_codes},
            rate_limit_category="quote",
        )

    async def get_historical(
        self,
        interval: str,
        scrip_codes: str,
        start_time: int,
        end_time: int,
    ) -> Dict[str, Any]:
        """
        Get historical OHLCV candle data.

        Args:
            interval: Candle interval. One of: "1second", "5second", "10second", "15second",
                      "1minute", "2minute", "3minute", "4minute", "5minute", "10minute",
                      "15minute", "30minute", "60minute", "120minute", "180minute", "240minute",
                      "1day", "1week", "1month"
            scrip_codes: Comma-separated instrument IDs.
            start_time: Start timestamp in Unix epoch milliseconds.
            end_time: End timestamp in Unix epoch milliseconds.

        Returns:
            dict with data.candles: list of [timestamp, open, high, low, close, volume]

        Time Range Limits:
            Seconds/Minutes (≤30min): 7 days
            1-4 Hour: 14 days
            1 Day/Week/Month: 1 year
        """
        return await self._client.get(
            f"/market/historical/{interval}",
            params={
                "scrip-codes": scrip_codes,
                "start_time": start_time,
                "end_time": end_time,
            },
            rate_limit_category="data",
        )
