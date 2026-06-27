# Market Data — Real-time Quotes

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/market/quotes/full` | Full market snapshot (up to 1000 instruments) |
| `GET` | `/market/quotes/ltp` | Lightweight LTP only |
| `GET` | `/market/quotes/mkt` | 5-level market depth |

### Common Query Parameter

All quote endpoints accept: `scrip-codes` — comma-separated instrument IDs in `SEGMENT_TOKEN` format (e.g., `NSE_3045,NSE_11536`)

---

## GET /market/quotes/full

Full market snapshot with price, OHLC, volume, circuit limits, and market depth.

### Request

```bash
curl 'https://api.indstocks.com/market/quotes/full?scrip-codes=NSE_3045,NSE_11536' \
  -H 'Authorization: YOUR_ACCESS_TOKEN'
```

### Response

```json
{
  "status": "success",
  "data": {
    "NSE_3045": {
      "live_price": 788.8,
      "day_change": -3.5,
      "day_change_percentage": -0.44,
      "day_low": 788.35,
      "day_high": 795.5,
      "day_open": 792.5,
      "prev_close": 792.3,
      "52week_high": 899,
      "52week_low": 680,
      "upper_circuit": 871.5,
      "lower_circuit": 713.1,
      "market_depth": {},
      "volume": 3546732
    }
  }
}
```

### Response Fields

| Field | Type | Description |
|-------|------|-------------|
| `live_price` | number | Current last traded price |
| `day_change` | number | Absolute change from previous close |
| `day_change_percentage` | number | Percentage change |
| `day_low` | number | Day's lowest price |
| `day_high` | number | Day's highest price |
| `day_open` | number | Day's opening price |
| `prev_close` | number | Previous day's closing price |
| `52week_high` | number | 52-week high |
| `52week_low` | number | 52-week low |
| `upper_circuit` | number | Upper circuit limit |
| `lower_circuit` | number | Lower circuit limit |
| `market_depth` | object | Bid/ask depth data |
| `volume` | number | Traded volume |

---

## GET /market/quotes/ltp

Lightweight endpoint returning only the last traded price.

### Request

```bash
curl 'https://api.indstocks.com/market/quotes/ltp?scrip-codes=NSE_3045,NSE_11536' \
  -H 'Authorization: YOUR_ACCESS_TOKEN'
```

### Response

```json
{
  "status": "success",
  "data": {
    "NSE_3045": {
      "live_price": 792.5
    }
  }
}
```

---

## GET /market/quotes/mkt

Returns 5-level market depth (bid/ask ladder).

### Request

```bash
curl 'https://api.indstocks.com/market/quotes/mkt?scrip-codes=NSE_3045' \
  -H 'Authorization: YOUR_ACCESS_TOKEN'
```

### Response

The response includes a `market_depth` object with `aggregate` and `depth` arrays containing price/quantity pairs at each level.
