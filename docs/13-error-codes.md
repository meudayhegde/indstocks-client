# Error Codes

All API errors follow a consistent JSON structure with HTTP status codes.

## Error Response Format

```json
{
  "status": "error",
  "message": "A human-readable error message providing details about the error.",
  "error_type": "TokenException"
}
```

## HTTP Status Codes

- `2xx` — Success
- `4xx` — Client error (invalid request, bad auth, bad parameters)
- `5xx` — Server error

---

## General API Errors

| Error Type | HTTP Code | Description |
|-----------|-----------|-------------|
| `InputException` | 400 | Invalid request (malformed JSON, missing parameters, incorrect types) |
| `TokenException` | 403 | Invalid, expired, or revoked access token |
| `UserException` | 403 | User lacks permission (account status, missing segment activation) |
| `NotFoundException` | 404 | Endpoint or resource not found (e.g., invalid order ID) |
| `MethodNotAllowedException` | 405 | Wrong HTTP method used |
| `DataException` | 400 | Invalid market/historical data parameters (bad timeframe, invalid token) |
| `NetworkException` | 503 | Temporary upstream service issue — safe to retry |
| `GeneralException` | 500 | Unexpected server error |
| `ServiceUnavailableException` | 503 | API temporarily down for maintenance/overload |
| `GatewayTimeoutException` | 504 | Timeout communicating with upstream service — safe to retry |

---

## Order-Specific Errors

When an order is rejected, it returns `OrderException` (400) with one of these RMS messages:

| RMS Message | Description |
|-------------|-------------|
| `RMS: Margin exceeds ...` | Insufficient margin for the order |
| `RMS: Rule: Check ...` | Custom risk rule triggered |
| `RMS: Blocked for ...` | Account/security blocked by RMS |
| `The instrument is not tradable.` | Security not available in requested segment |
| `The quantity is not a multiple of the lot size.` | F&O quantity must be lot size multiple |
| `The price is out of the circuit limit.` | Price outside daily circuit range |
| `Order price must be a multiple of the tick size.` | Price not valid tick size multiple |
| `Market orders are blocked for this instrument.` | Market orders disabled — use LIMIT |
| `The order quantity exceeds the freeze limit.` | Quantity above exchange max — split into smaller orders |
| `Position could not be found.` | Order doesn't exist or already completed |
| `The order is already pending...` | Order already at exchange, cannot modify |
