# INDstocks API Documentation

Comprehensive human-readable documentation for the INDstocks Trading API v1.

**Base URL:** `https://api.indstocks.com`

## Table of Contents

| # | Document | Description |
|---|----------|-------------|
| 1 | [Getting Started](01-getting-started.md) | Quick start tutorial, prerequisites, first API call |
| 2 | [Authentication & Conventions](02-authentication.md) | Auth token, API conventions, rate limits, error format |
| 3 | [User Management](03-user-management.md) | Profile, funds & balances |
| 4 | [Market Data](04-market-data.md) | Real-time quotes (full, LTP, market depth) |
| 5 | [Instruments Master](05-instruments.md) | CSV instrument master for all segments |
| 6 | [Historical Data](06-historical-data.md) | OHLCV candles for all timeframes |
| 7 | [WebSocket Streaming](07-websocket-streaming.md) | Real-time price feed & order updates |
| 8 | [Order Management](08-order-management.md) | Place, modify, cancel orders; order book, trade book |
| 9 | [Smart Orders (GTT)](09-smart-orders.md) | Multi-leg GTT orders with stop-loss & target |
| 10 | [Margin Calculator](10-margin-calculator.md) | Pre-trade margin estimation with charges breakdown |
| 11 | [Portfolio & Holdings](11-portfolio.md) | Holdings, positions, P&L |
| 12 | [Utility APIs](12-utilities.md) | Option chain, expiries, Greeks |
| 13 | [Error Codes](13-error-codes.md) | All error types, HTTP codes, order rejections |

## Quick Links

- **Official API Docs:** https://api-docs.indstocks.com
- **API Base URL:** `https://api.indstocks.com`
- **WebSocket Prices:** `wss://ws-prices.indstocks.com/api/v1/ws/prices`
- **WebSocket Orders:** `wss://ws-order-updates.indstocks.com/api/v1/ws/trades`

## Key Features

- Token-based authentication (24h expiry)
- RESTful JSON APIs
- Real-time WebSocket streaming
- Smart Orders (GTT) with stop-loss & target legs
- Multi-asset support (NSE Equity, F&O, BSE)
- Flat ₹5 brokerage per order
- Free API access
