# Instruments Master

## Endpoint

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/market/instruments` | Download instrument master CSV |

---

## GET /market/instruments

Returns a CSV file containing all tradable instruments for a given market segment. This is essential for finding the correct `security_id` for orders and market data subscriptions.

### Query Parameter

| Parameter | Type | Required | Values |
|-----------|------|----------|--------|
| `source` | string | Yes | `equity`, `fno`, `index` |

### Request

```bash
curl 'https://api.indstocks.com/market/instruments?source=fno' \
  -H 'Authorization: YOUR_ACCESS_TOKEN'
```

### Response Format

**Note:** This endpoint returns a raw **CSV file**, not JSON.

### CSV Columns

| Column | Description |
|--------|-------------|
| `EXCH` | Exchange code (NSE, BSE, NFO, etc.) |
| `SEGMENT` | Market segment |
| `SECURITY_ID` | Unique instrument identifier (use for orders) |
| `INSTRUMENT_NAME` | Full instrument name |
| `EXPIRY_CODE` | Expiry code (F&O) |
| `TRADING_SYMBOL` | Exchange trading symbol |
| `LOT_UNITS` | Lot size (F&O) |
| `CUSTOM_SYMBOL` | Custom display symbol |
| `EXPIRY_DATE` | Expiry date (F&O) |
| `STRIKE_PRICE` | Strike price (options) |
| `OPTION_TYPE` | CE (Call) or PE (Put) |
| `TICK_SIZE` | Minimum price movement |
| `EXPIRY_FLAG` | Expiry status flag |
| `SEM_EXCH_INSTRUMENT_TYPE` | Instrument type code |
| `SERIES` | Series (EQ, BE, etc.) |
| `SYMBOL_NAME` | Company/symbol name |

### Usage

1. Download the CSV for your target segment
2. Find the `SECURITY_ID` of the instrument you want to trade
3. Use the `SECURITY_ID` in order placement, market data, and WebSocket subscriptions
