# Historical Data

## Endpoint

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/market/historical/{interval}` | Get OHLCV candle data |

---

## GET /market/historical/{interval}

Returns historical OHLCV candles for one or more instruments.

### Path Parameter

| Parameter | Type | Supported Values |
|-----------|------|-----------------|
| `interval` | string | `1second`, `5second`, `10second`, `15second`, `1minute`, `2minute`, `3minute`, `4minute`, `5minute`, `10minute`, `15minute`, `30minute`, `60minute`, `120minute`, `180minute`, `240minute`, `1day`, `1week`, `1month` |

### Query Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `scrip-codes` | string | Yes | Comma-separated instrument IDs (e.g., `NSE_3045`) |
| `start_time` | integer | Yes | Start timestamp in Unix epoch milliseconds |
| `end_time` | integer | Yes | End timestamp in Unix epoch milliseconds |

### Time Range Limits

| Interval Type | Max Range |
|---------------|-----------|
| Seconds / Minutes (≤30min) | 7 days |
| 1 Hour / 2 Hour / 3 Hour / 4 Hour | 14 days |
| 1 Day / 1 Week / 1 Month | 1 year |

### Request

```bash
curl 'https://api.indstocks.com/market/historical/1minute?scrip-codes=NSE_3045&start_time=1750055540000&end_time=1750141940000' \
  -H 'Authorization: YOUR_ACCESS_TOKEN'
```

### Response

```json
{
  "status": "success",
  "data": {
    "candles": [
      [1678886400000, 2500.0, 2501.5, 2499.5, 2501.0, 500],
      [1678886460000, 2501.0, 2502.0, 2500.5, 2501.8, 650]
    ]
  }
}
```

### Candle Format

Each candle is an array: `[timestamp, open, high, low, close, volume]`

| Index | Field | Type |
|-------|-------|------|
| 0 | `timestamp` | integer (Unix ms) |
| 1 | `open` | number |
| 2 | `high` | number |
| 3 | `low` | number |
| 4 | `close` | number |
| 5 | `volume` | number |
