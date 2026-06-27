# Margin Calculator

Calculate margin requirements and charges before placing an order.

## Endpoint

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/margin` | Calculate margin requirement |

---

## GET /margin

### Request Body

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `segment` | string | ✅ | `EQUITY` or `DERIVATIVE` |
| `exchange` | string | ✅ | `NSE` or `BSE` |
| `securityID` | string | ✅ | Instrument identifier |
| `txnType` | string | ✅ | `BUY` or `SELL` |
| `quantity` | string | ✅ | Order quantity |
| `price` | string | ✅ | Price per unit |
| `product` | string | ✅ | `CNC`, `INTRADAY`, or `MARGIN` |

### Example Request

```bash
curl -X GET 'https://api.indstocks.com/margin' \
  -H 'Authorization: YOUR_ACCESS_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{
    "segment": "DERIVATIVE",
    "txnType": "BUY",
    "quantity": "75",
    "price": "10",
    "product": "MARGIN",
    "securityID": "40131",
    "exchange": "NSE"
  }'
```

### Response

```json
{
  "status": "success",
  "data": {
    "total_margin": 750,
    "span_margin": 0,
    "hedge_benefit": 0,
    "exposure_margin": 0,
    "available_balance": 0,
    "var_margin": 0,
    "insufficient_balance": 0,
    "delivery_margin": 0,
    "brokerage": 0,
    "charges": {
      "stt": 0,
      "exchange_charges": 0,
      "stamp_duty": 0,
      "sebi_turn_over_charges": 0,
      "brokerage": 5,
      "gst": 0.9,
      "IPFTCharges": 0,
      "total_charges": 5.9
    }
  }
}
```

### Margin Fields

| Field | Type | Description |
|-------|------|-------------|
| `total_margin` | number | Total margin required |
| `span_margin` | number | SPAN margin (F&O) |
| `hedge_benefit` | number | Margin benefit from hedges |
| `exposure_margin` | number | Exposure margin (F&O) |
| `available_balance` | number | Balance after margin deduction |
| `var_margin` | number | Value at Risk margin |
| `insufficient_balance` | number | Shortfall if balance insufficient |
| `delivery_margin` | number | Delivery margin (equity) |
| `brokerage` | number | Flat ₹5 brokerage |

### Charges Breakdown

| Field | Type | Description |
|-------|------|-------------|
| `stt` | number | Securities Transaction Tax |
| `exchange_charges` | number | Exchange transaction charges |
| `stamp_duty` | number | Government stamp duty |
| `sebi_turn_over_charges` | number | SEBI turnover charges |
| `brokerage` | number | Brokerage (₹5 flat) |
| `gst` | number | GST @ 18% on brokerage & charges |
| `IPFTCharges` | number | Investor Protection Fund Trust |
| `total_charges` | number | Sum of all charges |

### Notes

- All amounts in **INR**
- Brokerage is **flat ₹5** per order regardless of size
- GST is **18%** on brokerage and other charges
