# Portfolio & Holdings

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/portfolio/holdings` | Get equity holdings (Demat) |
| `GET` | `/portfolio/positions` | Get open positions |

---

## GET /portfolio/holdings

Retrieves the user's current equity holdings from their Demat account.

### Request

```bash
curl 'https://api.indstocks.com/portfolio/holdings' \
  -H 'Authorization: YOUR_ACCESS_TOKEN'
```

### Response

```json
{
  "status": "success",
  "data": [
    {
      "security_id": "12345",
      "trading_symbol": "RELIANCE-EQ",
      "exchange_segment": "NSE_EQ",
      "isin": "INE002A01018",
      "quantity": 50,
      "average_price": 2200.00,
      "last_traded_price": 2505.10,
      "close_price": 2495.00,
      "market_value": 125255.00,
      "pnl_absolute": 15255.00,
      "pnl_percent": 13.87
    }
  ]
}
```

### Response Fields

| Field | Type | Description |
|-------|------|-------------|
| `security_id` | string | Instrument identifier |
| `trading_symbol` | string | Trading symbol |
| `exchange_segment` | string | Exchange segment |
| `isin` | string | ISIN code |
| `quantity` | integer | Holding quantity |
| `average_price` | number | Average buy price |
| `last_traded_price` | number | Current LTP |
| `close_price` | number | Previous close |
| `market_value` | number | Current market value |
| `pnl_absolute` | number | Absolute P&L |
| `pnl_percent` | number | P&L percentage |

---

## GET /portfolio/positions

Retrieves the user's open positions including intraday and F&O positions.

### Query Parameters

| Parameter | Type | Required | Values |
|-----------|------|----------|--------|
| `segment` | string | Yes | `equity` or `derivative` |
| `product` | string | Yes | Derivative: `margin`, `intraday`; Equity: `cnc`, `intraday` |

### Request — Derivative Positions

```bash
curl 'https://api.indstocks.com/portfolio/positions?segment=derivative&product=margin' \
  -H 'Authorization: YOUR_ACCESS_TOKEN'
```

### Request — Equity Positions

```bash
curl 'https://api.indstocks.com/portfolio/positions?segment=equity&product=cnc' \
  -H 'Authorization: YOUR_ACCESS_TOKEN'
```

### Response

```json
{
  "status": "success",
  "data": {
    "net_positions": [
      {
        "security_id": "67890",
        "trading_symbol": "NIFTY25MAYFUT",
        "exchange_segment": "NSE_FNO",
        "net_quantity": 100,
        "average_price": 18500.00,
        "last_traded_price": 18550.50,
        "market_value": 1855050.00,
        "pnl_absolute": 5050.00,
        "multiplier": 50,
        "position_type": "open"
      }
    ],
    "day_positions": []
  }
}
```

### Response Fields

| Field | Type | Description |
|-------|------|-------------|
| `security_id` | string | Instrument identifier |
| `trading_symbol` | string | Trading symbol |
| `exchange_segment` | string | Exchange segment |
| `net_quantity` | integer | Net position quantity |
| `average_price` | number | Average entry price |
| `last_traded_price` | number | Current LTP |
| `market_value` | number | Current market value |
| `pnl_absolute` | number | Absolute P&L |
| `multiplier` | number | Lot multiplier (F&O) |
| `position_type` | string | Position type |
