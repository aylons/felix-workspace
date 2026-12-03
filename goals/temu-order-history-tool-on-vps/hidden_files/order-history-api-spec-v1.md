# Temu Order History API v1 — build spec (read-only)

Requested by Gustavo via Felix, 2026-10-09. Deterministic, read-only, token-economical.

## Base & auth
- Base: `https://<vps>/v1/temu/`
- Auth: existing bridge bearer token. No new credentials.

## Endpoints

### 1. `GET /v1/temu/accounts`
List connected Temu accounts.
→ `{ "accounts": [{ "account_id": "temu-1", "email_masked": "t***@aylons.com", "status": "ok" }] }`

### 2. `GET /v1/temu/orders`
Paginated order listing with filters.
- Query: `account_id` (required), `since`, `until` (ISO8601 dates), `status`, `page` (default 1), `per_page` (default 20, max 100)
- → `{ "orders": [{ "order_id", "order_sn", "placed_at", "status", "item_count", "currency", "subtotal", "discount", "shipping", "tax", "total" }], "page", "per_page", "total" }`
- `status` normalized enum: `pending | processing | shipped | delivered | cancelled | refunded | unknown`

### 3. `GET /v1/temu/orders/{order_id}`
Full order detail. Query: `account_id` (required), `refresh` (optional bool — bypass cache for live status).
- → `{ "order_id", "order_sn", "placed_at", "status", "items": [{ "title", "goods_id", "sku", "variant", "qty", "unit_price", "line_total" }], "subtotal", "discount", "shipping", "tax", "total", "currency", "payment_masked", "tracking": { "carrier", "tracking_number", "shipped_at", "eta", "delivered_at" } }`

## Non-functional requirements
- **Read-only**: no mutation endpoints. Nothing here can buy, cancel, or change anything.
- **Caching**: order list cached 24h; detail cached 6h; `refresh=true` forces a live pull (for the late-delivery credit check use case).
- **Bot-wall**: Temu PerimeterX blocks VPS egress IPs. Route through the least-blocked session (persistent CDP/real browser); rate-limit to ordinary human use; never hammer.
- **Token economy**: compact JSON only, no HTML blobs. `since`/`until` enable delta pulls.
- **Both Temu accounts** must be covered.

## Acceptance
- `GET /v1/temu/orders?account_id=temu-1&per_page=5` returns Gustavo's real recent orders including PO-211-18926820629111842 (2026-10-09, $52.78).
- `GET /v1/temu/orders/{that_id}` returns its 3 line items (3x ESP32-C3 6-pack, RS485 module, 4x INMP441 mic pack).
- Report back the endpoint contract or flag blockers via the bridge.
