"""
INDstocks API Exceptions

Maps API error types to Python exceptions for clean error handling.
"""

import json
from typing import Optional, Any


class INDstocksException(Exception):
    """Base exception for all INDstocks API errors."""

    def __init__(
        self,
        message: str,
        status_code: Optional[int] = None,
        error_type: Optional[str] = None,
        response_data: Optional[dict] = None,
    ):
        super().__init__(message)
        self.status_code = status_code
        self.error_type = error_type
        self.response_data = response_data or {}


class InputException(INDstocksException):
    """400 - Invalid request: malformed JSON, missing parameters, incorrect types."""
    pass


class TokenException(INDstocksException):
    """403 - Invalid, expired, or revoked access token."""
    pass


class UserException(INDstocksException):
    """403 - User lacks permission (account status, segment activation)."""
    pass


class NotFoundException(INDstocksException):
    """404 - Endpoint or resource not found."""
    pass


class MethodNotAllowedException(INDstocksException):
    """405 - Wrong HTTP method used."""
    pass


class DataException(INDstocksException):
    """400 - Invalid market/historical data parameters."""
    pass


class NetworkException(INDstocksException):
    """503 - Temporary upstream service issue."""
    pass


class GeneralException(INDstocksException):
    """500 - Unexpected server error."""
    pass


class ServiceUnavailableException(INDstocksException):
    """503 - API temporarily down."""
    pass


class GatewayTimeoutException(INDstocksException):
    """504 - Timeout communicating with upstream service."""
    pass


class OrderException(INDstocksException):
    """400 - Order rejection from Risk Management System."""
    pass


# Mapping from API error_type to exception class
_ERROR_TYPE_MAP = {
    "InputException": InputException,
    "TokenException": TokenException,
    "UserException": UserException,
    "NotFoundException": NotFoundException,
    "MethodNotAllowedException": MethodNotAllowedException,
    "DataException": DataException,
    "NetworkException": NetworkException,
    "GeneralException": GeneralException,
    "ServiceUnavailableException": ServiceUnavailableException,
    "GatewayTimeoutException": GatewayTimeoutException,
    "OrderException": OrderException,
}


def raise_from_response(status_code: int, response_data: Any) -> None:
    """
    Parse API error response and raise the appropriate exception.

    Args:
        status_code: HTTP status code from the response.
        response_data: Parsed JSON response body.

    Raises:
        Appropriate INDstocksException subclass.
    """
    if isinstance(response_data, dict):
        error_type = response_data.get("error_type", "")
        message = response_data.get("message", "Unknown error")
        exception_cls = _ERROR_TYPE_MAP.get(error_type, INDstocksException)
        raise exception_cls(
            message=message,
            status_code=status_code,
            error_type=error_type,
            response_data=response_data,
        )
    elif isinstance(response_data, str):
        raise INDstocksException(
            message=response_data,
            status_code=status_code,
        )
    else:
        raise INDstocksException(
            message=f"Unexpected error (HTTP {status_code})",
            status_code=status_code,
        )
