# Getting Started

## Prerequisites

1. **INDstocks Account** — Register at INDstocks and complete KYC verification
2. **Access Token** — Generate from the INDstocks dashboard → API section
3. **Segments Activated** — Ensure NSE/BSE/F&O segments are onboarded

## Your First API Call

### Check Profile

```bash
curl 'https://api.indstocks.com/user/profile' \
  -H 'Authorization: YOUR_ACCESS_TOKEN' \
  -H 'Content-Type: application/json'
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "user_id": "5960668",
    "email": "john@example.com",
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

### Fetch Market Data

```bash
curl 'https://api.indstocks.com/market/quotes/full?scrip-codes=NSE_2885,NSE_11536' \
  -H 'Authorization: YOUR_ACCESS_TOKEN'
```

### Place an Order

```bash
curl -X POST 'https://api.indstocks.com/order' \
  -H 'Authorization: YOUR_ACCESS_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{
    "txn_type": "BUY",
    "exchange": "BSE",
    "segment": "EQUITY",
    "product": "CNC",
    "order_type": "LIMIT",
    "limit_price": 850,
    "validity": "DAY",
    "security_id": "500112",
    "qty": 1,
    "is_amo": false,
    "algo_id": "99999"
  }'
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "order_id": "DRV-29301125",
    "order_status": "O-PENDING"
  }
}
```

## Important Notes

- **Market orders** are automatically converted to LIMIT at the live price — pure MARKET is not supported
- **Never commit** your access token to source control
- **Tokens expire after 24 hours** — you must generate a new one daily
- **Use small quantities** for initial testing
- **`algo_id`**: Use `"99999"` for NSE, `"9999999999999999"` for BSE
