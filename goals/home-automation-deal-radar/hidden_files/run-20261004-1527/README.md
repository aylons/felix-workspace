# ha-deal-radar sweep — 2026-10-04 15:27 CDT

## FB Marketplace (facebook-cli, Chicago 41.8781,-87.6298, 60mi) — set A + "heat recovery ventilator" ERV rotation
12/12 queries exit=0, no errors. Raw JSON per query in `fb/` (12_*.json). Zero-result: heat recovery ventilator (2 noise hits), Keen Home Smart Vent, Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee power monitoring plug 15A US, Zigbee DS18B20 probe, Tuya temp humidity Zigbee, Zooz ZEN17.
Hits, all rejected:
- HRV query: drum ventilator $100 Chicago (1394849172328793, not an HRV), sauna blanket $400 Wanatah IN (noise). No residential HRV/ERV.
- valve query: lot of plumbing materials $105 Joliet (1774084917133119), 3" manual ball valve $500 Elk Grove Village (2160366424510445, wrong size/manual). No 1/2" NPT auto-return NC motorized valve.
- ESP32-C3: 1057950963744796 3pc $10 DeKalb — already rejected (~retail, no MAX485, C3 has no Zigbee radio).
- door/window query: 1598024418459409 NEW ID — "Smart Door/Window Sensors" $15 ea, Tinley Park IL, 9 boxes unopened, listed today 2026-10-04. Brand/protocol not stated in description. REJECTED: Gustavo vetoed packaged Zigbee contact sensors on 2026-10-04 (DIY Hall-effect modules on Zigbee-capable ESP32 instead); unknown protocol anyway. Shelly DW2 $18 Milwaukee (1803540160821682, already rejected — WiFi) + 8 car listings (noise).
No Keen vents listed. One detail verification performed (1598024418459409); no other candidates near qualifying.

## AliExpress
Single probe (3256807569576186, Tuya Zigbee US plug) → HTTP 302, 0 bytes, 1.8s — bot wall. Per protocol: single probe, watch carried at last-verified values (plug $9.41, SP3485 $1.88, ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54). No further attempts.

## Mercari/OfferUp
SKIPPED: daily sweep already ran 00:27 CDT (once/calendar-day rule).

## eBay
Leg done (subagent, web-search index snapshots; item pages still 403-blocked): **ZERO qualifiers** — nothing surfaced under spec caps. Watch: MSV00010 (272602802091) 40th consecutive unverifiable run (no snapshot surfaced the listing) — carried $38.68/Best Offer, informational-only (Gustavo bought the USS-MBV00010 direct, $41.35 landed). Other watch items re-checked; no status changes reported. No passive steals.

## Verdict
**ZERO qualifiers on all legs.** Stayed silent per body.

## Next run
Query set B; ERV rotation "Broan ERV".
