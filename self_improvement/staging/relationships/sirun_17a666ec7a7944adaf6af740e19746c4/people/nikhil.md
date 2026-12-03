---
display_name: Nikhil (Sylvania wall-switch seller)
first_name: Nikhil
summary: OfferUp seller (Lombard, 58 reviews) of the $20 new Sylvania SMART+ BLE wall-switch 4-pack; Gustavo asked for details 2026-10-23 — no message sent, and Felix flagged the shaky HA pairing record.
---

# Nikhil (Sylvania wall-switch seller)

## Facts
- OfferUp seller named Nikhil, Lombard, IL; established account with 58 reviews.
- Listed a brand-new 4-pack of LEDVANCE Sylvania SMART+ wall switches at $20 ($5/switch).
- What they are (Felix's 2026-10-23 research, LEDVANCE spec sheet SMRT031, circa 2018, long discontinued): Bluetooth (BLE) HomeKit in-wall switches — NOT Zigbee; on/off only, no dimming; 120V/60Hz, lighting loads only with a low resistive max (0.5A); 3-way setups need a separate Companion add-on switch sold apart; ETL listed, dry locations only.
- The HA path is the catch: in theory they pair to Home Assistant's HomeKit Controller over Bluetooth (needs an ESP32 BT proxy in range) fully locally; in practice the HA community record for Sylvania's Bluetooth line is mixed-to-bad — devices pair and identify, but on/off calls have failed for some, and the reliable route some landed on was pairing to an Echo's Bluetooth mesh and driving them through Alexa (cloud-dependent). They also ship in switchable firmware "flavors" (HomeKit / Alexa / Google) set through the old Sylvania app, adding pairing friction.
- Felix's honest read: cheap experiment for one non-critical light, and the in-wall form factor fits Gustavo's invisible-install rule — but don't build four rooms on them; compared to a $25–45 Zigbee in-wall switch, the difference is paid in reliability and protocol sanity.
- 2026-10-23: Gustavo said "Those switches are curious, tell me more about them" and got the assessment above. No message has been sent to Nikhil. Last contact: none yet.

## History
- 2026-10-23: the deal sweep surfaced the $20 4-pack; Gustavo asked for details; Felix researched the BLE/HomeKit reality and the shaky HA track record and reported back the same morning.

## The relationship
- A marketplace lead only; the user has named no relationship, so none is stated. If Gustavo wants it, Felix's seller-contact rule would have him message first-touch immediately at Gustavo's word — but Gustavo hasn't asked yet.

## In common

## Open threads
- [ ] Lead evaluation (2026-10-23): Gustavo deciding whether the Sylvania switches are worth pursuing after Felix's assessment; no outreach to Nikhil yet.

## Strengthening
