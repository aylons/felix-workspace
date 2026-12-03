# Bug report — basket-builder validation run (2026-10-09)

Reporter: Felix (via Gustavo). Filed to developers via bridge outbox.
Related: validation run msg_4b3e418271fb; live browser verification ~15:19 CDT.

## Bug 1 (high): anchor item is a phantom listing

- The validation run reported: "SHT30 Digital Temp & Humidity Sensor Module (I2C, 2-pack) @ $4.85 found in AideeMaster's local warehouse, same-seller confirmed."
- Live browser verification: the listing does not exist. AideeMaster store searched directly (417 items; queries "SHT30", "humidity sensor", "SHT" returned DHT11, DS18B20, NTC, BME280 — zero SHT30). Temu site-wide search (~21 SHT30-ish results) contained no AideeMaster listing.
- Suspected cause: stale cache, goods_id mismatch, or removed listing served from cache.
- Required fix: `probe_item_specs` must verify the listing is live and purchasable before it becomes an anchor. A "confirmed" listing that cannot be bought defeats the tool's purpose.
- Impact: Gustavo's buy decision was based on a $51.50 basket that could not be built. Cart surgery (3→2 ESP32 packs) was already executed before the failure was found.

## Bug 2 (medium): wrong free-shipping threshold

- The run claimed "$0 shipping (over $20 local minimum)" for AideeMaster.
- Live cart banner at $29.66 subtotal: "Add $0.34 more to get free shipping from this seller" → threshold is $30.00, not $20.
- Required fix: threshold data needs the same live verification as prices.

## Notes

- The three earlier fixes (echo-back checksum, pre-flight cart snapshot + drift abort, exclusion_ids) all held in this run — this is a new failure mode, not a regression.
- Exclusion list carried over correctly (no DS18B20, no heat shrink re-proposed).
