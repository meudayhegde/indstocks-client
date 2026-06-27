# Order Management

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/order` | Place a new order |
| `POST` | `/order/modify` | Modify a pending order |
| `POST` | `/order/cancel` | Cancel a pending order |
| `GET` | `/order-book` | Get today's order book |
| `GET` | `/order` | Get details for a single order |
| `GET` | `/trades/{order_id}` | Get trades for a specific order |
| `GET` | `/trade-book` | Get trade book for a segment |

---

## POST /order

Place a standard trading order.

### Request Body

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `txn_type` | string | ✅ | `BUY` or `SELL` |
| `exchange` | string | ✅ | `NSE` or `BSE` |
| `segment` | string | ✅ | `EQUITY` or `DERIVATIVE` |
| `product` | string | ✅ | `CNC`, `INTRADAY`, or `MARGIN` |
| `order_type` | string | ✅ | `LIMIT` or `MARKET` |
| `validity` | string | ✅ | `DAY` or `IOC` |
| `security_id` | string | ✅ | Instrument identifier |
| `qty` | integer | ✅ | Order quantity |
| `algo_id` | string | ✅ | `"99999"` (NSE) or `"9999999999999999"` (BSE) |
| `limit_price` | number | ❌ | Required for LIMIT orders |
| `is_amo` | boolean | ❌ | `true` for After Market Orders, default `false` |

### Example Request (LIMIT)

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

### Success Response

```json
{
  "status": "success",
  "data": {
    "order_id": "DRV-29301125",
    "order_status": "O-PENDING"
  }
}
```

### Important Notes

- **MARKET orders are converted to LIMIT** at the live price before execution
- Pure MARKET orders are not supported by API trading

### Validations

| Rule | Description |
|------|-------------|
| `DayValidityAllowed` | Order must use DAY validity |
| `QtyMustBeAboveZero` | Quantity must be > 0 |
| `LimitPriceMustBeAboveZero` | Limit price must be > 0 |
| `QtyWithinFreezeQty` | Quantity must be below freeze limit |
| `AmoMustBeTrue` | AMO flag required for after-market orders |
| `PriceWithinRange` | Price must be within circuit range |
| `MaxValueOfOption` | Max option value enforced |
| `QtyMultipleOfLotSize` | Quantity must be multiple of lot size (F&O) |

---

## POST /order/modify

Modify a pending order.

### Request Body

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `order_id` | string | ✅ | Order ID to modify |
| `segment` | string | ✅ | `EQUITY` or `DERIVATIVE` |
| `qty` | integer | ✅ | New quantity |
| `limit_price` | number | ✅ | New limit price |

### Example Request

```bash
curl -X POST 'https://api.indstocks.com/order/modify' \
  -H 'Authorization: YOUR_ACCESS_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{
    "segment": "DERIVATIVE",
    "limit_price": 73,
    "qty": 75,
    "order_id": "DRV-2049"
  }'
```

---

## POST /order/cancel

Cancel a pending order.

### Request Body

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `order_id` | string | ✅ | Order ID to cancel |
| `segment` | string | ✅ | `EQUITY` or `DERIVATIVE` |

### Example Request

```bash
curl -X POST 'https://api.indstocks.com/order/cancel' \
  -H 'Authorization: YOUR_ACCESS_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{
    "segment": "DERIVATIVE",
    "order_id": "DRV-2049"
  }'
```

---

## GET /order-book

Get all orders for the current trading day.

### Request

```bash
curl 'https://api.indstocks.com/order-book' \
  -H 'Authorization: YOUR_ACCESS_TOKEN'
```

### Response Fields

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Order ID (`DRV-`, `EQ-`, or `GTT-` prefix) |
| `exch_order_id` | string | Exchange-assigned order ID |
| `name` | string | Instrument name |
| `security_id` | string | Instrument identifier |
| `txn_type` | string | `BUY` or `SELL` |
| `exchange` | string | `NSE` or `BSE` |
| `segment` | string | `EQUITY` or `DERIVATIVE` |
| `product` | string | `CNC`, `INTRADAY`, `MARGIN` |
| `order_type` | string | `LIMIT`, `MARKET`, `OCO` |
| `validity` | string | `DAY`, `IOC` |
| `requested_qty` | integer | Ordered quantity |
| `traded_qty` | integer | Executed quantity |
| `requested_price` | string | Order price |
| `traded_price` | string | Average fill price |
| `status` | string | Current order status |
| `sl_trigger_price` | string | Stop-loss trigger (smart orders) |
| `sl_limit_price` | string | Stop-loss limit (smart orders) |
| `tgt_trigger_price` | string | Target trigger (smart orders) |
| `tgt_limit_price` | string | Target limit (smart orders) |
| `extra_info` | string | Rejection reason or exchange message |
| `created_at` | string | ISO 8601 creation timestamp |
| `updated_at` | string | ISO 8601 update timestamp |

---

## GET /order

Get complete details for a single order.

### Request Body (GET with body)

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `order_id` | string | ✅ | Order ID |
| `segment` | string | ✅ | `EQUITY` or `DERIVATIVE` |

### Request

```bash
curl -X GET 'https://api.indstocks.com/order' \
  -H 'Authorization: YOUR_ACCESS_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"order_id": "DRV-27373858", "segment": "DERIVATIVE"}'
```

---

## GET /trades/{order_id}

Get executed trades for a specific order.

### Request

```bash
curl 'https://api.indstocks.com/trades/DRV-2049' \
  -H 'Authorization: YOUR_ACCESS_TOKEN'
```

### Response Fields

| Field | Type | Description |
|-------|------|-------------|
| `trade_id` | string | Trade identifier |
| `order_id` | string | Parent order ID |
| `exchange_order_id` | string | Exchange order ID |
| `exchange_trade_id` | string | Exchange trade ID |
| `exchange_segment` | string | Exchange segment |
| `security_id` | string | Instrument ID |
| `trading_symbol` | string | Trading symbol |
| `transaction_type` | string | `BUY` or `SELL` |
| `product_type` | string | Product type |
| `quantity` | integer | Traded quantity |
| `price` | number | Execution price |
| `trade_timestamp` | string | Trade timestamp |

---

## GET /trade-book

Get all executed trades for a segment.

### Query Parameters

| Parameter | Type | Required | Values |
|-----------|------|----------|--------|
| `segment` | string | Yes | `EQUITY` or `DERIVATIVE` |

### Request

```bash
curl 'https://api.indstocks.com/trade-book?segment=DERIVATIVE' \
  -H 'Authorization: YOUR_ACCESS_TOKEN'
```

### Response Fields

| Field | Type | Description |
|-------|------|-------------|
| `fill_id` | integer | Unique trade fill ID |
| `exch_order_id` | string | Exchange order ID |
| `quantity` | integer | Traded quantity |
| `price` | number | Execution price |
| `trade_date` | string | Trade timestamp (ISO 8601) |
| `trade_serial_no` | string | Exchange trade serial number |
| `scrip_code` | string | Security/instrument code |

---

## Order Status Types

| Status | Description |
|--------|-------------|
| `QUEUED` | Queued for processing |
| `O-PENDING` | After Market Order pending |
| `SL-PENDING` | Stop Loss pending trigger |
| `PROCESSING` | Currently processing |
| `ABORTED` | Aborted (system/validation) |
| `INITIATED` | Sent to exchange |
| `SUCCESS` | Fully executed |
| `CANCELLED` | Cancelled |
| `MODIFIED` | Modified |
| `PENDING` | Pending at exchange |
| `EXPIRED` | Expired |
| `FAILED` | Failed |
| `PARTIALLY FILLED` | Partially executed |
| `PARTIALLY FILLED - CANCELLED` | Partial fill, rest cancelled |
| `PARTIALLY FILLED - EXPIRED` | Partial fill, rest expired |

### Order ID Prefixes

| Prefix | Meaning |
|--------|---------|
| `EQ-` | Equity parent order |
| `DRV-` | Derivative parent order |
| `GTT-` | Good Till Triggered (child order, or parent when price outside circuit) |
