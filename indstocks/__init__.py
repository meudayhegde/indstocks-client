"""
INDstocks Trading API Client

Async Python client for the INDstocks Trading API v1.
Provides full access to trading, market data, portfolio, and WebSocket streaming.

Base URL: https://api.indstocks.com
Docs: https://api-docs.indstocks.com
"""

from .client import INDstocksClient
from .exceptions import (
    INDstocksException,
    InputException,
    TokenException,
    UserException,
    NotFoundException,
    MethodNotAllowedException,
    DataException,
    NetworkException,
    GeneralException,
    ServiceUnavailableException,
    GatewayTimeoutException,
    OrderException,
)

__version__ = "1.0.0"
__all__ = [
    "INDstocksClient",
    "INDstocksException",
    "InputException",
    "TokenException",
    "UserException",
    "NotFoundException",
    "MethodNotAllowedException",
    "DataException",
    "NetworkException",
    "GeneralException",
    "ServiceUnavailableException",
    "GatewayTimeoutException",
    "OrderException",
]
