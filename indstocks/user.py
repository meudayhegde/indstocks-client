"""
INDstocks User Management API

Profile and funds/balance endpoints.
"""

from typing import Dict, Any


class UserAPI:
    """User management APIs."""

    def __init__(self, client):
        self._client = client

    async def get_profile(self) -> Dict[str, Any]:
        """
        Get the authenticated user's profile.

        Returns:
            dict with keys: user_id, email, first_name, last_name, demat_id,
            is_nse_onboarded, is_bse_onboarded, is_nse_fno_onboarded, is_bse_fno_onboarded
        """
        return await self._client.get("/user/profile")

    async def get_funds(self) -> Dict[str, Any]:
        """
        Get available and utilized funds.

        Returns:
            dict with keys: sod_balance, pledge_received, pledge_remained,
            detailed_avl_balance (option_sell, future, option_buy, eq_mis, eq_cnc, eq_mtf),
            withdrawal_balance, funds_added, funds_withdrawn, realized_pnl, unrealized_pnl
        """
        return await self._client.get("/funds")
