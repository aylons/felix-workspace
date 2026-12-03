# Label printer decision — handoff brief
Prepared 2026-10-19 by Felix, for discussion with Meta.ai

## The question
For Gustavo's desk: buy a **narrow** printer (~$10) and borrow Leo's wider one when needed, or have **two wide** printers in the house?

## Background
- Spec since 2026-10-13: "wide thermal, BT or WiFi, QR-capable" portable printer — explicitly NOT desktop Brother-class ("too serious").
- Felix recommended the Phomemo D30 (15mm max / 12mm effective print width) against that spec. Gustavo caught the miss. The Mercari D30 order ($18.48 total) was cancelled 2026-10-19; refund pending.
- Lesson recorded: every pick must be verified against the spec before recommending.

## Printer inventory (current + planned)
1. **Gustavo's existing narrow label printer** (model unknown) — reserved for hacking/fun projects. Not in contention for desk duty.
2. **Leo's printer**: $3.99 Temu cat-style mini (item 606934627403222) — lives on the first floor, occasional kid use. Gustavo adds it to his own Temu cart (purchase not yet confirmed). Cat-mini paper is typically ~57mm wide — unconfirmed for this listing.
3. **Desk printer**: UNDECIDED — this is the decision at hand.

## Candidates (all verified live 2026-10-19)
- **Wide — Phomemo M102 2-inch**: 20–50mm print width, thermal, portable, app-controlled ("wireless" on the page; Bluetooth implied but the word isn't printed). **$21.59** on Temu (flash pricing, was $85.62), free 2-business-day shipping from US warehouse. Gustavo's preferred pick so far.
- **Wide — NIIMBOT B1 2-inch**: 20–50mm, explicit Bluetooth + USB-C, 203dpi. **$33.69** on AliExpress (NiiMbot official store, 99.4% positive, 5000+ sold). Free shipping, delivery ~Oct 26–30.
- **Narrow — Phomemo D30**: 15mm max / 12mm effective. **$9.78** on Amazon with promo code FB688S3S (verified real by Gustavo; currently sitting in his Amazon cart). No Prime → free shipping threshold $35, otherwise ~$6 shipping → **~$15–16 delivered**, which shrinks the gap to the M102 to ~$6.

## Desk-printer use cases
- Management/organization labels from his desk.
- QR codes rendered as bitmaps — e.g. voice-printed sous-vide labels (date + QR).
- Planned pipeline: Alexa routine → Home Assistant renders label → ESP32 Bluetooth proxy → printer.
- ESP32 fleet context: 19x ESP32-C3 boards (WiFi/BLE) assigned; one is designated the BT proxy for the label printer. Zigbee reserved for sensor/actuator nodes.

## Constraints and preferences
- Budget-conscious; ruthless returns doctrine (cancel/return without hesitation if a better deal appears).
- Clean-install aesthetic: nothing visibly ugly. Low-visibility fortnight until ~Oct 28 (wife upset about housework backlog) — new gadgets should stay low-profile.
- Gustavo is a communications/HW+firmware engineer (14 yrs); peer-level technical discussion is welcome, no basic explanations needed.

## The tradeoff as it stands
- **Narrow desk + borrow Leo's**: cheapest path. Downsides: borrowing means a trip to the first floor; Leo's printer may be in use, out of paper, or kid-configured; 15mm caps QR size and general label utility; contradicts the original "wide" spec he wrote for himself.
- **Two wide (M102 on desk + Leo's cat mini)**: ~$22 for the desk unit. Desk printer always ready at full width; matches the spec; mild redundancy with Leo's.
- Key unknowns: Leo's cat mini actual paper width (borrow-worthy?); how often wide-format printing is really needed at the desk; whether the $21.59 M102 flash price holds.

## Open questions for the discussion
1. Confirm the cat mini's paper width — is it a credible "wide" backup?
2. Realistic frequency of wide-format labels at the desk vs 15mm-sufficient labels?
3. Does the convenience of a dedicated wide desk printer justify ~$22 over borrowing?
