# WebSocket Streaming

INDstocks provides two WebSocket endpoints for real-time streaming.

## Endpoints

| Endpoint | Description |
|----------|-------------|
| `wss://ws-prices.indstocks.com/api/v1/ws/prices` | Real-time price feed |
| `wss://ws-order-updates.indstocks.com/api/v1/ws/trades` | Order status & trade updates |

## Authentication

Pass the `Authorization` header with your access token during the WebSocket handshake.

```
Authorization: <your_access_token>
```

## Connection Limits

- Max **3 active connections** per user
- Max **3000 instruments** per connection

---

## Price Feed

### URL

```
wss://ws-prices.indstocks.com/api/v1/ws/prices
```

### Subscription Message

**LTP Mode:**
```json
{
  "action": "subscribe",
  "mode": "ltp",
  "instruments": ["NSE:2885", "BSE:500325"]
}
```

**Quote Mode:**
```json
{
  "action": "subscribe",
  "mode": "quote",
  "instruments": ["NSE:2885"]
}
```

### Unsubscribe

```json
{
  "action": "unsubscribe",
  "mode": "ltp",
  "instruments": ["NSE:2885"]
}
```

### Instrument Format

`SEGMENT:TOKEN` — colon-separated, not underscore.

| Segment | Prefix | Example |
|---------|--------|---------|
| NSE Equity | `NSE` | `NSE:2885` |
| BSE Equity | `BSE` | `BSE:500325` |
| NSE F&O | `NFO` | `NFO:51011` |
| NSE Index | `NIDX` | `NIDX:26000` |

### LTP Response

```json
{
  "mode": "ltp",
  "instrument": "2885",
  "timestamp": 1750138351089,
  "data": {
    "ltp": 1426
  }
}
```

---

## Order Updates

### URL

```
wss://ws-order-updates.indstocks.com/api/v1/ws/trades
```

### Subscription Message

```json
{
  "action": "subscribe",
  "mode": "order_updates"
}
```

### Order Update Response

```json
{
  "type": "order",
  "order_id": "INDM20250512ABC123",
  "order_status": "PARTIALLY_EXECUTED",
  "filled_quantity": 5,
  "remaining_quantity": 5,
  "average_price": 2500.40,
  "timestamp": 1678886530456
}
```

### Order Status Values

| Status | Description |
|--------|-------------|
| `QUEUED` | Order queued for processing |
| `O-PENDING` | After Market Order pending |
| `SL-PENDING` | Stop Loss pending trigger |
| `PROCESSING` | Being processed |
| `INITIATED` | Sent to exchange |
| `SUCCESS` | Fully executed |
| `CANCELLED` | Cancelled |
| `MODIFIED` | Successfully modified |
| `PENDING` | Pending at exchange |
| `EXPIRED` | Expired without execution |
| `FAILED` | Execution failed |
| `PARTIALLY_FILLED` | Partially executed |
| `PARTIALLY_FILLED_CANCELLED` | Partial fill, rest cancelled |
| `PARTIALLY_FILLED_EXPIRED` | Partial fill, rest expired |
| `ABORTED` | Aborted due to system/validation |
