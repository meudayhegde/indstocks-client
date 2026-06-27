"""
INDstocks Instruments Master API

Download the CSV instrument master for finding security IDs.
"""

import csv
import io
from typing import List, Dict, Any


class InstrumentsAPI:
    """Instruments master download API."""

    def __init__(self, client):
        self._client = client

    async def get_instruments(self, source: str) -> str:
        """
        Download the instrument master CSV for a market segment.

        Args:
            source: Market segment. One of: "equity", "fno", "index"

        Returns:
            Raw CSV string.

        Note:
            This endpoint returns CSV, not JSON. The CSV columns include:
            EXCH, SEGMENT, SECURITY_ID, INSTRUMENT_NAME, EXPIRY_CODE,
            TRADING_SYMBOL, LOT_UNITS, CUSTOM_SYMBOL, EXPIRY_DATE,
            STRIKE_PRICE, OPTION_TYPE, TICK_SIZE, EXPIRY_FLAG,
            SEM_EXCH_INSTRUMENT_TYPE, SERIES, SYMBOL_NAME
        """
        response = await self._client.get(
            "/market/instruments",
            params={"source": source},
            rate_limit_category="data",
            raw_response=True,
        )
        return response.text

    async def get_instruments_parsed(self, source: str) -> List[Dict[str, str]]:
        """
        Download and parse the instrument master CSV into a list of dicts.

        Args:
            source: Market segment. One of: "equity", "fno", "index"

        Returns:
            List of dicts, one per instrument row.
        """
        csv_text = await self.get_instruments(source)
        reader = csv.DictReader(io.StringIO(csv_text))
        return list(reader)
