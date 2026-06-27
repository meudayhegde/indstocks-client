# Utility APIs

> **Status:** Currently under development — coming soon.

## Endpoints

| Method | Path | Description | Status |
|--------|------|-------------|--------|
| `GET` | `/option-chain` | Get option chain for an instrument | Coming Soon |
| `GET` | `/option-chain-symbols` | Get available expiry dates | Coming Soon |
| `POST` | `/greeks` | Calculate option Greeks | Coming Soon |

---

## GET /option-chain

Retrieve option chain data for a specific instrument and expiry date.

### Request Body

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `token` | string | Yes | Index token (e.g., `"NIDX_40000001"` for NIFTY) |
| `count` | string | Yes | Number of strikes on each side |
| `expiry` | string | Yes | Expiry date in `DD-MMM-YYYY` format (e.g., `"17-JUL-2025"`) |

### Example Request

```bash
curl -X GET 'https://api.indstocks.com/option-chain' \
  -H 'Authorization: YOUR_ACCESS_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{
    "token": "NIDX_40000001",
    "count": "10",
    "expiry": "17-JUL-2025"
  }'
```

### Response

```json
{
  "status": "success",
  "data": [
    {
      "exchange": "NFO",
      "symbol": "BANKNIFTY28MAR24C45100",
      "token": "66652",
      "optionType": "CE",
      "strikePrice": "45100.00",
      "pricePrecision": "2",
      "tickSize": "0.05",
      "lotSize": "15"
    },
    {
      "exchange": "NFO",
      "symbol": "BANKNIFTY28MAR24P45100",
      "token": "66653",
      "optionType": "PE",
      "strikePrice": "45100.00",
      "pricePrecision": "2",
      "tickSize": "0.05",
      "lotSize": "15"
    }
  ]
}
```

---

## GET /option-chain-symbols

Get the list of available expiry dates for option symbols.

### Request Body

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `token` | string | Yes | Index token (e.g., `"NIDX_40000001"`) |

### Example Request

```bash
curl -X GET 'https://api.indstocks.com/option-chain-symbols' \
  -H 'Authorization: YOUR_ACCESS_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"token": "NIDX_40000001"}'
```

### Response

```json
{
  "status": "success",
  "data": {
    "expiries": [
      "05-SEP-2024",
      "12-SEP-2024",
      "19-SEP-2024",
      "26-SEP-2024",
      "03-OCT-2024",
      "31-OCT-2024",
      "28-NOV-2024",
      "26-DEC-2024"
    ]
  }
}
```

**Note:** Expiry dates are in `DD-MMM-YYYY` format and sorted chronologically.

---

## POST /greeks

Calculate option Greeks (delta, gamma, theta, vega) for specified instruments.

### Request Body

Array of instrument tokens in format `NFO_TOKEN` or `BFO_TOKEN`.

### Example Request

```bash
curl -X POST 'https://api.indstocks.com/greeks' \
  -H 'Authorization: YOUR_ACCESS_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '[NFO_43797, BFO_43798]'
```

### Response

```json
{
  "status": "success",
  "data": [
    {
      "iv": 0.16202843326302246,
      "delta": -0.805477854173547,
      "gamma": 0.00044036985056966155,
      "theta": -48.87731964443301,
      "vega": 2.9009721614423136
    },
    {
      "iv": 0.24180179126861037,
      "delta": 0.24836677957405004,
      "gamma": 0.0003400777113221101,
      "theta": -61.900704895596824,
      "vega": 3.3432775633298264
    }
  ]
}
```

### Greeks Fields

| Field | Type | Description |
|-------|------|-------------|
| `iv` | number | Implied Volatility (decimal, e.g., 0.16 = 16%) |
| `delta` | number | Delta (-1 to 1) |
| `gamma` | number | Gamma (always positive) |
| `theta` | number | Theta (typically negative for bought options) |
| `vega` | number | Vega (typically positive) |
