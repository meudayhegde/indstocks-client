# Smart Orders (GTT)

Smart Orders (Good Till Triggered) allow you to place multi-leg orders with simultaneous stop-loss and target legs, as well as Trigger orders.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/smart/order` | Place a new multi-leg smart order |
| `POST` | `/smart/order/modify` | Modify a pending smart order |
| `POST` | `/smart/order/cancel` | Cancel a pending smart order |

## Supported Segments

Smart Orders are supported for both **Equity** and **Derivative** instruments.

---

## How Smart Orders Work

When you place a smart order, the system creates **two linked orders**:

1. **Parent Order** — The primary order (MARKET, LIMIT, or TRIGGER) sent to the exchange first. If the limit price is outside circuit bounds, the parent is placed as a GTT order instead.
2. **Child Order** — A GTT order containing the stop-loss and/or target legs. It only activates once the parent order is successfully executed.

### Order ID Prefixes

| Prefix | Type |
|--------|------|
| `EQ-` | Equity parent order |
| `DRV-` | Derivative parent order |
| `GTT-` | Child order (always), or parent when price outside circuit |

### Placement Response

```json
{
  "status": "success",
  "data": {
    "order_data": [
      {
        "order_id": "DRV-28131451",
        "order_status": "CREATED",
        "child_order_details": {
          "order_id": "GTT-2914581",
          "order_status": "CREATED"
        }
      }
    ]
  }
}
```

### Modification & Cancellation

Parent and child orders are **independent** — you must operate on each separately:

- Use `/smart/order/modify` with the **parent** `order_id` (e.g., `DRV-28131451`)
- Use `/smart/order/modify` with the **child** `order_id` (e.g., `GTT-2914581`)
- Same applies for `/smart/order/cancel`

**Child Order Lifecycle:** The child order will not activate until the parent is executed. If the parent is cancelled, rejected, or fails, the child remains inactive.

---

## POST /smart/order

Place a new multi-leg smart order.

### Request Body

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `txn_type` | string | ✅ | `BUY` or `SELL` |
| `exchange` | string | ✅ | `NSE` |
| `segment` | string | ✅ | `EQUITY` or `DERIVATIVE` |
| `product` | string | ✅ | Equity: `CNC`, `INTRADAY`; Derivative: `MARGIN`, `INTRADAY` |
| `order_type` | string | ✅ | `LIMIT`, `MARKET`, or `TRIGGER` |
| `validity` | string | ✅ | `DAY` |
| `security_id` | string | ✅ | Instrument identifier |
| `qty` | integer | ✅ | Order quantity |
| `algo_id` | string | ✅ | `"99999"` (NSE) or `"9999999999999999"` (BSE) |
| `limit_price` | number | ❌ | Required for LIMIT orders |
| `trigger_price` | number | ❌ | Required for TRIGGER orders. Must be multiple of tick size. BUY: > CMP, SELL: < CMP |
| `trigger_limit_price` | number | ❌ | Optional limit price for trigger-limit. Must be multiple of tick size |
| `sl_trigger_price` | number | ❌ | Stop-loss trigger price (requires `sl_limit_price`) |
| `tgt_trigger_price` | number | ❌ | Target trigger price (requires `tgt_limit_price`) |
| `sl_limit_price` | number | ❌ | Stop-loss limit price (required with `sl_trigger_price`) |
| `tgt_limit_price` | number | ❌ | Target limit price (required with `tgt_trigger_price`) |

### Example: LIMIT with SL & Target (Derivative)

```bash
curl -X POST 'https://api.indstocks.com/smart/order' \
  -H 'Authorization: YOUR_ACCESS_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{
    "txn_type": "BUY",
    "exchange": "NSE",
    "segment": "DERIVATIVE",
    "product": "MARGIN",
    "order_type": "LIMIT",
    "validity": "DAY",
    "security_id": "51011",
    "qty": 75,
    "limit_price": 37,
    "sl_trigger_price": 34,
    "tgt_trigger_price": 41,
    "sl_limit_price": 33,
    "tgt_limit_price": 38,
    "algo_id": "99999"
  }'
```

### Example: Trigger-Market (Equity)

```bash
curl -X POST 'https://api.indstocks.com/smart/order' \
  -H 'Authorization: YOUR_ACCESS_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{
    "txn_type": "BUY",
    "exchange": "NSE",
    "segment": "EQUITY",
    "product": "CNC",
    "order_type": "TRIGGER",
    "validity": "DAY",
    "security_id": "3045",
    "qty": 10,
    "trigger_price": 1520.00,
    "algo_id": "99999"
  }'
```

### Example: Trigger-Limit (Derivative)

```bash
curl -X POST 'https://api.indstocks.com/smart/order' \
  -H 'Authorization: YOUR_ACCESS_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{
    "txn_type": "BUY",
    "exchange": "NSE",
    "segment": "DERIVATIVE",
    "product": "MARGIN",
    "order_type": "TRIGGER",
    "validity": "DAY",
    "security_id": "51011",
    "qty": 75,
    "trigger_price": 38.50,
    "trigger_limit_price": 38.75,
    "algo_id": "99999"
  }'
```

### Validations

| Rule | Description |
|------|-------------|
| `QtyMustBeAboveZero` | Quantity > 0 |
| `LimitPriceMustBeAboveZero` | Limit price > 0 |
| `QtyWithinFreezeQty` | Quantity below freeze limit |
| `MaxValueOfOption` | Max option value enforced |
| `QtyMultipleOfLotSize` | Quantity multiple of lot size |
| `MaxSlTriggerPrice` | SL trigger < limit price |
| `MaxSlLimitPrice` | SL limit < SL trigger |
| `MinTgtTriggerPrice` | Target trigger > limit price |
| `MinTgtLimitPrice` | Target limit > target trigger |
| `TriggerPriceMustBeAboveZero` | Trigger price > 0 for TRIGGER orders |
| `TriggerPriceTickSize` | Trigger price multiple of tick size |
| `TriggerPriceVsCMP` (BUY) | Trigger > CMP |
| `TriggerPriceVsCMP` (SELL) | Trigger < CMP |

### Important Notes

- **MARKET orders** are converted to LIMIT at live price
- If `trigger_limit_price` is omitted, it defaults to `trigger_price` (trigger-market becomes trigger-limit)
- Stop-loss/target legs require their corresponding limit prices
- If limit price is outside circuit bounds, the parent order becomes a GTT order

---

## POST /smart/order/modify

### Request Body

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `order_id` | string | ✅ | Order ID to modify |
| `segment` | string | ✅ | `EQUITY` or `DERIVATIVE` |
| `algo_id` | string | ✅ | `"99999"` |
| `order_type` | string | ❌ | Must match existing order type |
| `qty` | integer | ❌ | New quantity |
| `limit_price` | number | ❌ | New limit price |
| `trigger_price` | number | ❌ | New trigger price |
| `trigger_limit_price` | number | ❌ | New trigger limit |
| `sl_trigger_price` | number | ❌ | New SL trigger |
| `tgt_trigger_price` | number | ❌ | New target trigger |
| `sl_limit_price` | number | ❌ | New SL limit |
| `tgt_limit_price` | number | ❌ | New target limit |

### Example Request

```bash
curl -X POST 'https://api.indstocks.com/smart/order/modify' \
  -H 'Authorization: YOUR_ACCESS_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{
    "order_id": "DRV-123",
    "segment": "DERIVATIVE",
    "algo_id": "99999",
    "order_type": "LIMIT",
    "qty": 20,
    "limit_price": 0.35,
    "sl_trigger_price": 0.15,
    "tgt_trigger_price": 41,
    "sl_limit_price": 0.1,
    "tgt_limit_price": 42
  }'
```

**Note:** `order_type` in the modify request must match the existing order's type — mismatch will be rejected.

---

## POST /smart/order/cancel

### Request Body

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `order_id` | string | ✅ | Order ID to cancel |
| `segment` | string | ✅ | `EQUITY` or `DERIVATIVE` |

### Example Request

```bash
curl -X POST 'https://api.indstocks.com/smart/order/cancel' \
  -H 'Authorization: YOUR_ACCESS_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{
    "segment": "DERIVATIVE",
    "order_id": "123456789"
  }'
```
