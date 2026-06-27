# Authentication & API Conventions

## Base URL

```
https://api.indstocks.com
```

## Authentication

All protected endpoints require an access token in the `Authorization` header:

```
Authorization: <your_access_token>
```

- Tokens are generated from the INDstocks dashboard (API section)
- Tokens are valid for **24 hours**
- Never commit tokens to source control

## Request & Response Format

- **Request body:** JSON (`Content-Type: application/json`)
- **Response body:** JSON
- **Exception:** `/market/instruments` returns CSV

### Success Response

```json
{
  "status": "success",
  "data": { ... }
}
```

### Error Response

```json
{
  "status": "error",
  "message": "A human-readable error message providing details about the error.",
  "error_type": "TokenException"
}
```

## HTTP Methods

| Method | Usage |
|--------|-------|
| `GET` | Retrieve data |
| `POST` | Create/modify/cancel |

## Timestamps

- Displayed in **IST** timezone
- API parameters use **Unix epoch milliseconds**

## Rate Limits

| API Category | Requests/Minute |
|-------------|----------------|
| Order APIs | 10 |
| Data APIs | 5 |
| Quote APIs | 5 |
| Non-Trading APIs | 15 |
| Order modifications | Max 25 per order |

### WebSocket Limits

- Max **3 active connections** per user
- Max **3000 instruments** per connection

## Instrument Identifier Format

Scrip codes follow the pattern: `SEGMENT_TOKEN`

- `NSE_3045` — NSE equity token 3045
- `BSE_500325` — BSE equity token 500325
- `NFO_51011` — NSE F&O token 51011

WebSocket uses colon notation: `NSE:2885`

## algo_id Values

| Exchange | algo_id |
|----------|---------|
| NSE | `"99999"` |
| BSE | `"9999999999999999"` |
