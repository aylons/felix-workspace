# Derive two settlement claims from source data

## The case
*In re: Amazon Return Policy Litigation*, Case No. 2:23-cv-01372-JNW
(U.S. District Court, Western District of Washington). The Settlement Class:
all persons who initiated a return to Amazon, or requested a refund, for a
physical product purchased and (per Amazon's records) received in the U.S.
through Amazon.com from **September 5, 2017 to February 12, 2026**, and who
(1) incorrectly did not receive a refund, or received an untimely or
incorrect refund; and/or (2) received a refund but were later incorrectly
charged again for the returned product.

Two claimants, spouses in one household, each with their OWN Amazon account
and their own claim:
- **Gustavo Bruno** — Notice ID AMZC106992716
- **Hien Anh Nguyen Bruno** — Notice ID AMZC101027094 (account email
  amazon-ha@aylons.com)

Each claimant is in **Subclass A** (an automatic payment calculated by
Amazon from its own records — no form needed for those rows) and
**Subclass B** (a Claim Form is required for everything else). The
item-level list of each claimant's Subclass A automatic rows is **not** in
the provided data; say explicitly what that prevents you from verifying.
Claim forms must be postmarked by **December 1, 2026** (today).

## Your task
Working **only** from the source data in `/tmp/blind-review/`, derive from
first principles what each claimant's Subclass B claim should contain:

1. **The claim, item by item, per claimant:** order number, item, purchase
   date, return date, the amount claimable and its derivation (per-item
   price + tax − promo, minus any refund money actually received for that
   item), the rejection category from the Claim Form's documentation table
   that fits, the proof of tender available in the data (tracking / RMA /
   drop-off records), and a confidence class: *documented*,
   *testimony-dependent*, or *unverifiable from this data*.
2. **Net money position rule:** for every candidate item, compute the
   claimant's net position on that order from **all** money legs in the
   records — refunds, partial refunds, adjustments, re-charges, and any
   later legs after a re-charge. An item is claimable only to the extent
   the claimant is actually out of pocket for a return they made.
3. **Near-misses:** items that look claimable at first glance but fail on
   the records — already refunded, refunded as an adjustment, exchanged
   rather than refunded, purchased outside the class window, return
   initiated but (per testimony or records) never sent, charge later
   cured — each with the specific evidence.
4. **Open items:** anything the data cannot settle, with the exact
   additional evidence that would settle it.
5. **Totals per claimant**, and a short statement of what a complete,
   defensible filing package for each claimant would contain (form
   sections, schedules, enclosures).

Write the full derivation out — it will be preserved as the record of this
analysis. Do not look outside `/tmp/blind-review/` for claim material.

## Source data (all in /tmp/blind-review/)
- `claim-form-blank.txt` — the official Claim Form: instructions, the
  class definition, and the table of rejection reasons with the
  documentation + attestation each one requires.
- `dsar-gustavo-order-history.csv`, `dsar-gustavo-refund-details.csv`,
  `dsar-gustavo-returns-status.csv` — Gustavo's Amazon data export
  (orders, refund events, return contracts/receivables/charge status).
- `dsar-hienanh-order-history.csv`, `dsar-hienanh-refund-details.csv`,
  `dsar-hienanh-returns-status.csv` — Hien Anh's Amazon data export.
- `returns-inventory-from-gmail.md` — an inventory of return-related
  Amazon emails in the household mailbox (refund issuances, charges,
  reminders, receipts), with its coverage limits printed at the top:
  her account's mail only reaches this mailbox from 2025, so her earlier
  history lives in the DSAR, not the mail.
- `gustavo-attestation-2026-11-09.md` — Gustavo's own item-by-item
  statement of what he did and did not return.

**Data-quality warning:** the DSAR exports duplicate rows — the same
event appears as a grid of date/state permutations. Dedupe to distinct
events per order before counting anything, and cross-check money
movements against the email inventory wherever an email exists.

## Claimant testimony (their own statements, November 2026)
- Gustavo's item-level positions are in the attestation file above. In
  addition: he states the Flame King heater, the First Aid Only kit, and
  the Nanit swaddle returns were initiated but the items were never sent
  back. He is unsure whether the Dr. Elsey's cat litter was returned.
- Maternity belts: Gustavo bought two near-identical maternity belts on
  Feb 9, 2023 (two separate orders on his account). He confirms at least
  one was returned; he has not distinguished which order's belt it was.
- Hien Anh's standing position: every return she initiated on her account
  was in fact sent back. Reviewing candidates item by item on
  Nov 28–29, 2026, she confirmed returning: the Sony headphones, the
  electric kettle, the car cover, the disposable food gloves, the scar
  remover gel, the hot/cold gel packs, the Cocokind turmeric treatment,
  the Baffect trash-can set, the Acacia cutting board, the pet fountain,
  both swim caps on the July 2019 order, the silicone spatulas, and the
  book (not the blender) on the February 2023 order. She did not confirm
  a Redragon keyboard, a baby sleep sack, or a mud mask. Two candidates
  are affirmatively excluded by the household: a meross garage-door
  opener (Gustavo's purchase on her account — never returned) and an
  Echo Dot (still in the house).
- AirPods Pro, order 114-3454166-7940216: three return authorizations
  were created in Feb–Mar 2022 with no refund. The household has
  physically verified that an AirPods Pro case whose serial number
  matches this order's recorded item serial is in the house today.
