# ha-deal-radar sweep — 2026-10-07 00:27 CDT

## FB Marketplace (facebook-cli, Chicago 41.8781,-87.6298, 60mi) — keyword set C + ERV rotation "RenewAire"
13/13 queries exit=0, no leg errors. Raw JSON in `~/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261007-0027/`.
Genuine zero-result legs (11/13): erv, probes, esp32, puck, snzb06p, zen17, plugs, keen, mmwave, xfmr, lux.
Near-miss / rejected without detail verification:
- Shelly Door/Window 2 x2 $18 Milwaukee (1803540160821682) — WiFi, not Zigbee; packaged sensors vetoed 2026-10-05.
- 1.5" manual bronze ball valve $95 Des Plaines (1993700634670903) — wrong size/type.
- VEVOR 10x4 register booster fan $25 Beach Park (971152038667809) — no Zigbee, not a smart vent.
- "door" query car-listing noise (2163677581699432, 1710442193383347, 1398017489186352, 28219114684446577).
- Le Creuset Zen kettle $80 Arlington Heights (4389579254688359) — zen17 keyword noise.
**ZERO qualifiers.** New IDs added to seen list as `appended_20261007_0027_fb`.

## eBay (subagent, site-scoped web-search snapshots; no item-page fetches — 403 bot-wall rule)
16 queries. **ZERO qualifiers.**
Watch carried: T6 Pro 127509625229 still OOS-stale; Akamatis 397268541121 (Metra v1) now indexed, ESPHome HA path valid, price still unverifiable; SKOPOS 397219654094 indexed, no price; coolo 204869049610 $15.99–18.04 BIN lead only; MSV00010 272602802091 carried at $38.68/Best Offer; ThirdReality 4-pack 318875310648 $56.99 ($14.25/unit, over $10 cap). Added to seen list as `appended_20261007_0027_ebay`.

## AliExpress
Single probe (item 3256807569576186) → 50-redirect loop to login.aliexpress.com cookie gate. Bot wall confirmed; per protocol single probe, no further attempts. Watch carried at last-verified values (plug $9.41, SP3485 $1.88, ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54).

## Mercari / OfferUp (browser task, his signed-in sessions)
Mercari BLOCKED: Cloudflare "Verify you are human" challenge on every page (search pages included); stored CAPTCHA preference is "ask" for mercari.com with no standing solve authorization, so the leg was skipped for today per the once-per-day rule. Re-try next run.
OfferUp completed (14 searches):
- Broan ONE ERV BLP150E75NS-PC $250 new Lombard (5b70fcf2-...) — KNOWN lead, already reported 2026-10-03, first touch sent, reply pending. NOT re-reported.
- "Zigbee Smart Plug" $10 Chicago open-box (531f2ee9-...) — monitoring unverified, not reportable; carry as watch.
- Motorized ball valve $10 South Holland (7ab19f72-...) — 3/4" AC110V per photo, wrong size. REJECTED.
- 2x ecobee "ecb601" $50/ea Palatine (2fe1df39-...) — cloud-polling default HA path, model unconfirmed, 0-review seller; below Gustavo's thermostat control-authority bar. REJECTED as passive steal.
- Keen SmartVent faceplates $25 South Elgin — "faceplate only", excluded.
**ZERO new qualifiers.** Added to seen list as `appended_20261007_0027_offerup` / `_mercari`.

## Verdict
**ZERO qualifiers on all legs.** Stayed silent per body rules. No deal-log entries (nothing newly reported). Seen-list updated (fb/ebay/offerup/mercari).

## Next run
Keyword set A; ERV rotation "Fantech ERV" (cycle so far: heat recovery ventilator → Broan ERV → Panasonic ERV → energy recovery ventilator → RenewAire).
Mercari/OfferUp: re-attempt (once-per-day clock resets 2026-10-08); Mercari blocked pending CAPTCHA decision — if it recurs, may need Gustavo's choice on solving vs. skipping the Mercari half.
