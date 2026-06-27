# User Management

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/user/profile` | Get current user profile |
| `GET` | `/funds` | Get available & utilized funds |

---

## GET /user/profile

Returns the authenticated user's profile details including segment onboarding status.

### Request

```bash
curl 'https://api.indstocks.com/user/profile' \
  -H 'Authorization: YOUR_ACCESS_TOKEN'
```

### Response

```json
{
  "status": "success",
  "data": {
    "user_id": "1234567",
    "email": "john.doe@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "demat_id": "",
    "is_nse_onboarded": true,
    "is_bse_onboarded": true,
    "is_nse_fno_onboarded": true,
    "is_bse_fno_onboarded": true
  }
}
```

### Response Fields

| Field | Type | Description |
|-------|------|-------------|
| `user_id` | string | Unique user identifier |
| `email` | string | Registered email address |
| `first_name` | string | User's first name |
| `last_name` | string | User's last name |
| `demat_id` | string | Demat account ID (may be empty) |
| `is_nse_onboarded` | boolean | NSE equity segment status |
| `is_bse_onboarded` | boolean | BSE equity segment status |
| `is_nse_fno_onboarded` | boolean | NSE F&O segment status |
| `is_bse_fno_onboarded` | boolean | BSE F&O segment status |

---

## GET /funds

Returns the user's available and utilized funds including P&L and segment-wise balances.

### Request

```bash
curl 'https://api.indstocks.com/funds' \
  -H 'Authorization: YOUR_ACCESS_TOKEN'
```

### Response

```json
{
  "status": "success",
  "data": {
    "sod_balance": 4996.47,
    "pledge_received": 0,
    "pledge_remained": 0,
    "detailed_avl_balance": {
      "option_sell": 2980.40,
      "future": 2980.40,
      "option_buy": 4449.65,
      "eq_mis": 2980.40,
      "eq_cnc": 2980.40,
      "eq_mtf": 2980.40
    },
    "withdrawal_balance": 2983.47,
    "funds_added": 0,
    "funds_withdrawn": 0,
    "realized_pnl": -751.92,
    "unrealized_pnl": 62.15
  }
}
```

### Response Fields

| Field | Type | Description |
|-------|------|-------------|
| `sod_balance` | number | Start-of-day balance |
| `pledge_received` | number | Collateral margin received |
| `pledge_remained` | number | Remaining pledged amount |
| `detailed_avl_balance` | object | Segment-wise available balance |
| `detailed_avl_balance.option_sell` | number | Available for option selling |
| `detailed_avl_balance.future` | number | Available for futures |
| `detailed_avl_balance.option_buy` | number | Available for option buying |
| `detailed_avl_balance.eq_mis` | number | Available for equity MIS |
| `detailed_avl_balance.eq_cnc` | number | Available for equity CNC |
| `detailed_avl_balance.eq_mtf` | number | Available for equity MTF |
| `withdrawal_balance` | number | Amount available for withdrawal |
| `funds_added` | number | Funds added today |
| `funds_withdrawn` | number | Funds withdrawn today |
| `realized_pnl` | number | Realized profit/loss |
| `unrealized_pnl` | number | Unrealized (MTM) profit/loss |
