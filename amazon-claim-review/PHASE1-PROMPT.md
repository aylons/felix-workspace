# Consultation: build two class-action settlement claims from the source data

You are advising on a live filing with a hard deadline **today**. Nothing
has been prepared for you: no claim content, no candidate lists, no
drafts. Develop the process and the strategy from the original materials
and the data described below, and write your full report out — it will be
preserved verbatim as the record of this consultation. Work only from
the files in `/tmp/blind-review/`.

## 1. The lawyers' original information (as received)

Two documents in the dossier are the originals, exactly as the claimants
received them:

- `settlement-notice.txt` — the court-authorized legal notice emailed by
  the Settlement Administrator (In re: Amazon Return Policy Litigation,
  Case No. 2:23-cv-01372-JNW, W.D. Wash.). Each claimant received a
  materially identical notice under their own name and Notice ID:
  - **Gustavo Bruno** — Notice ID AMZC106992716
  - **Hien Anh Nguyen Bruno** — Notice ID AMZC101027094
  Per the notices, each claimant is in **Subclass A** (certain returns
  Amazon's records already qualify for an automatic payment — no form
  needed for those) and **Subclass B** (all other qualifying returns
  require a Claim Form). The item-level list of each claimant's
  Subclass A automatic rows is **not** available to us; treat that as an
  unknown your process and strategy must explicitly handle.
- `claim-form-blank.txt` — the official Claim Form: its instructions,
  the class definition (products purchased and received in the U.S.
  through Amazon.com from **September 5, 2017 to February 12, 2026**,
  where the class member incorrectly did not receive a refund, received
  an untimely or incorrect refund, or received a refund and was later
  incorrectly charged again for the returned product), and the form's
  table of rejection reasons with the documentation and attestation each
  reason requires. Claim forms must be **postmarked by today,
  December 1, 2026**.

## 2. The data: Amazon account exports (DSAR), and their nature

Each claimant obtained the data export Amazon provides for their own
account. Six CSVs, three per claimant, all in `/tmp/blind-review/`
(`dsar-gustavo-*.csv`, `dsar-hienanh-*.csv`):

- **Order History** — one row per purchased item: ASIN, Order ID, Order
  Date, Order Status, Product Name, Unit Price, Unit Price Tax, Shipment
  Item Subtotal (+ Tax), Total Discounts, Total Amount, Shipping Charge,
  Payment Method Type, Ship Date, Shipment Status, Carrier Name &
  Tracking Number, Item Serial Number, Website. (Hien Anh's export
  lacks the Shipping Option column; otherwise identical.)
- **Refund Details** — refund/reversal events: Creation Date, Order ID,
  Disbursement Type, Payment Status, Quantity, Refund Amount, Refund
  Date, Reversal Reason, Reversal Amount State, Reversal Status,
  Currency, Website.
- **Returns Status** — return contracts and receivables: Contract ID,
  Contract Unit ID, Contract Creation Date, Order ID, Return
  Authorization ID (RMA), Return Creation Date, Date of Return, Return
  Reason, Return Amount, Carrier Tracking ID, Carrier Package ID,
  Return Ship Option, Return Resolution, Replacement Order, Charge
  Status, Retrocharge Resolution, Return Receivable State, Return
  Receivable Initiation Date, Return Receivable Creation Reason, Return
  Receivable Tracking ID, Gift Card, Payment Method Service Type.

Nature of this data — design your process around it:
- The exports are the authoritative record of orders, returns, and money
  movements on each account, but they are raw system extracts: the same
  underlying event can appear as multiple rows (grids of date/state
  permutations), so any counting or summing must first resolve rows to
  distinct events.
- The exports record what Amazon's systems did. They do not, by
  themselves, record what physically happened at a drop-off counter
  beyond the tracking/receivable fields above.
- Each export covers only its own account. The two accounts' histories
  are separate.

## 3. Situational context (the overall shape only)

- The claimants are spouses in one household, each with their own Amazon
  account and their own claim. Over the years, household purchases and
  returns were sometimes made on whichever spouse's account was at hand.
- There are emails in the record: the household mailbox holds Amazon's
  return and refund correspondence — refund issuances, charge notices,
  return reminders, drop-off and receipt confirmations — spanning much
  of the class period, but unevenly: one account's correspondence is
  well covered, the other's only in the later years. The emails are not
  in your dossier; treat them as a source that exists and can be pulled.
- Several of Hien Anh's purchases predate Gustavo knowing her — they
  were made before the two met and before the marriage. Knowledge of
  those returns sits with her alone, and she is **not available to
  answer questions before the deadline**.
- The deadline is today. Whatever strategy you recommend must be
  executable today, with the evidence that exists or can be pulled
  today.

## 4. What we need from you

1. **The process.** Design, step by step, how each claimant's Subclass B
   claim should be built from this data: how to screen every return in
   the exports for class eligibility; how to derive the correct
   claimable amount for an item from the order, refund, and return
   records (including how to treat partial refunds, re-charges, and any
   later money movements on the same order); what evidence standard each
   rejection category in the Claim Form's table demands, and which
   fields in these exports satisfy it; how to handle the exports' row
   duplication; how Subclass A vs Subclass B should be separated when
   the automatic rows are unknown; and how the two accounts should be
   kept apart. Then apply your process: give each claimant's claim,
   item by item, with amounts and totals, flagging every item whose
   inclusion rests on something weaker than the records themselves.
2. **The strategy.** Given the deadline, the unavailable claimant, and
   the gaps in the data: what should actually be filed today, in what
   form, for each claimant — and what should deliberately be left out,
   hedged, or documented rather than claimed.
3. **Closing the gaps.** Identify what other sources of information
   could still be sought to settle what this data leaves open — ranked
   by how much each source would change the outcome versus the effort
   and time it takes, and noting which of them are still obtainable
   today.
