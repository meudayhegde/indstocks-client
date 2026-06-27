"""
INDstocks Async API Client

Core HTTP client with authentication, request handling, and error management.
"""

import asyncio
import json
import logging
from typing import Optional, Any, Dict
from urllib.parse import urljoin

import httpx

from .exceptions import raise_from_response, INDstocksException
from .user import UserAPI
from .market_data import MarketDataAPI
from .instruments import InstrumentsAPI
from .orders import OrdersAPI
from .smart_orders import SmartOrdersAPI
from .portfolio import PortfolioAPI
from .margin import MarginAPI
from .utility import UtilityAPI
from .websocket import WebSocketClient

logger = logging.getLogger(__name__)

# Rate limits (requests per minute) from API docs
RATE_LIMITS = {
    "order": 10,
    "data": 5,
    "quote": 5,
    "non_trading": 15,
}


class INDstocksClient:
    """
    Async HTTP client for the INDstocks Trading API v1.

    Usage:
        async with INDstocksClient(access_token="YOUR_TOKEN") as client:
            profile = await client.user.get_profile()
            quotes = await client.market_data.get_full_quotes("NSE_3045")

    Args:
        access_token: INDstocks API access token (from dashboard).
        base_url: API base URL. Defaults to https://api.indstocks.com.
        timeout: Request timeout in seconds. Defaults to 30.
        max_retries: Maximum retries on 5xx/network errors. Defaults to 3.
        rate_limit_pause: Whether to respect rate limits with delays. Defaults to True.
    """

    BASE_URL = "https://api.indstocks.com"

    def __init__(
        self,
        access_token: str,
        base_url: Optional[str] = None,
        timeout: float = 30.0,
        max_retries: int = 3,
        rate_limit_pause: bool = True,
    ):
        self._access_token = access_token
        self._base_url = (base_url or self.BASE_URL).rstrip("/")
        self._timeout = timeout
        self._max_retries = max_retries
        self._rate_limit_pause = rate_limit_pause

        # Rate limit tracking: simple timestamp-based
        self._last_request_time: Dict[str, float] = {
            "order": 0.0,
            "data": 0.0,
            "quote": 0.0,
            "non_trading": 0.0,
        }

        self._client: Optional[httpx.AsyncClient] = None

        # API sub-modules (lazy-initialized)
        self._user: Optional[UserAPI] = None
        self._market_data: Optional[MarketDataAPI] = None
        self._instruments: Optional[InstrumentsAPI] = None
        self._orders: Optional[OrdersAPI] = None
        self._smart_orders: Optional[SmartOrdersAPI] = None
        self._portfolio: Optional[PortfolioAPI] = None
        self._margin: Optional[MarginAPI] = None
        self._utility: Optional[UtilityAPI] = None

    # ---- Context Manager ----

    async def __aenter__(self):
        await self._ensure_client()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.close()

    async def close(self):
        """Close the underlying HTTP client."""
        if self._client is not None:
            await self._client.aclose()
            self._client = None

    async def _ensure_client(self):
        """Lazily create the httpx client."""
        if self._client is None:
            self._client = httpx.AsyncClient(
                base_url=self._base_url,
                timeout=httpx.Timeout(self._timeout),
                headers={
                    "Authorization": self._access_token,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
            )

    # ---- Rate Limiting ----

    async def _respect_rate_limit(self, category: str):
        """Pause if needed to respect rate limits."""
        if not self._rate_limit_pause:
            return
        rpm = RATE_LIMITS.get(category)
        if rpm is None:
            return
        min_interval = 60.0 / rpm
        elapsed = asyncio.get_event_loop().time() - self._last_request_time.get(category, 0)
        if elapsed < min_interval:
            await asyncio.sleep(min_interval - elapsed)
        self._last_request_time[category] = asyncio.get_event_loop().time()

    # ---- Core Request Methods ----

    async def _request(
        self,
        method: str,
        path: str,
        params: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None,
        rate_limit_category: str = "non_trading",
        raw_response: bool = False,
    ) -> Dict[str, Any]:
        """
        Make an HTTP request with retry logic and error handling.

        Args:
            method: HTTP method (GET, POST).
            path: API path (e.g., "/user/profile").
            params: Query parameters.
            json_data: JSON request body.
            rate_limit_category: Rate limit bucket ("order", "data", "quote", "non_trading").
            raw_response: If True, return raw httpx Response instead of parsed JSON.

        Returns:
            Parsed JSON response data dict, or raw Response if raw_response=True.

        Raises:
            INDstocksException: On API errors.
        """
        await self._ensure_client()

        await self._respect_rate_limit(rate_limit_category)

        # Some GET endpoints take a body (e.g., /order, /margin)
        content = None
        if method.upper() == "GET" and json_data:
            content = json.dumps(json_data)

        last_exception = None
        for attempt in range(self._max_retries + 1):
            try:
                response = await self._client.request(
                    method=method,
                    url=path,
                    params=params,
                    json=json_data if method.upper() != "GET" else None,
                    content=content,
                )

                if raw_response:
                    return response

                # Success case
                if 200 <= response.status_code < 300:
                    data = response.json()
                    if data.get("status") == "error":
                        raise_from_response(response.status_code, data)
                    return data

                # Retryable errors
                if response.status_code in (429, 503, 504):
                    last_exception = None
                    if attempt < self._max_retries:
                        wait = (2 ** attempt) * 1.0
                        logger.warning(
                            f"Retryable error {response.status_code}, attempt {attempt + 1}/{self._max_retries + 1}, "
                            f"waiting {wait}s"
                        )
                        await asyncio.sleep(wait)
                        continue

                # Parse error response
                try:
                    error_data = response.json()
                except Exception:
                    error_data = response.text
                raise_from_response(response.status_code, error_data)

            except (httpx.TimeoutException, httpx.NetworkError) as e:
                last_exception = e
                if attempt < self._max_retries:
                    wait = (2 ** attempt) * 1.0
                    logger.warning(
                        f"Network error, attempt {attempt + 1}/{self._max_retries + 1}, waiting {wait}s: {e}"
                    )
                    await asyncio.sleep(wait)
                    continue
                raise INDstocksException(f"Network error after {self._max_retries + 1} attempts: {e}") from e

        if last_exception:
            raise INDstocksException(f"Request failed after {self._max_retries + 1} attempts") from last_exception
        raise INDstocksException("Request failed")

    async def get(
        self,
        path: str,
        params: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None,
        rate_limit_category: str = "non_trading",
        raw_response: bool = False,
    ) -> Dict[str, Any]:
        """Make a GET request."""
        return await self._request("GET", path, params=params, json_data=json_data, rate_limit_category=rate_limit_category, raw_response=raw_response)

    async def post(
        self,
        path: str,
        json_data: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
        rate_limit_category: str = "non_trading",
    ) -> Dict[str, Any]:
        """Make a POST request."""
        return await self._request("POST", path, params=params, json_data=json_data, rate_limit_category=rate_limit_category)

    # ---- API Module Accessors ----

    @property
    def user(self) -> UserAPI:
        """User management APIs (profile, funds)."""
        if self._user is None:
            self._user = UserAPI(self)
        return self._user

    @property
    def market_data(self) -> MarketDataAPI:
        """Market data APIs (quotes, LTP, market depth)."""
        if self._market_data is None:
            self._market_data = MarketDataAPI(self)
        return self._market_data

    @property
    def instruments(self) -> InstrumentsAPI:
        """Instruments master API."""
        if self._instruments is None:
            self._instruments = InstrumentsAPI(self)
        return self._instruments

    @property
    def orders(self) -> OrdersAPI:
        """Order management APIs (place, modify, cancel, order book)."""
        if self._orders is None:
            self._orders = OrdersAPI(self)
        return self._orders

    @property
    def smart_orders(self) -> SmartOrdersAPI:
        """Smart Order (GTT) APIs."""
        if self._smart_orders is None:
            self._smart_orders = SmartOrdersAPI(self)
        return self._smart_orders

    @property
    def portfolio(self) -> PortfolioAPI:
        """Portfolio & holdings APIs."""
        if self._portfolio is None:
            self._portfolio = PortfolioAPI(self)
        return self._portfolio

    @property
    def margin(self) -> MarginAPI:
        """Margin calculator API."""
        if self._margin is None:
            self._margin = MarginAPI(self)
        return self._margin

    @property
    def utility(self) -> UtilityAPI:
        """Utility APIs (option chain, Greeks)."""
        if self._utility is None:
            self._utility = UtilityAPI(self)
        return self._utility

    def websocket(self) -> WebSocketClient:
        """Create a new WebSocket client instance."""
        return WebSocketClient(access_token=self._access_token)
