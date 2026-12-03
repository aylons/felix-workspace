# Adversarial Review & Pre-Mailing Remediation Plan — *In re: Amazon Return Policy Litigation*

**Postmark Deadline:** Today, Tuesday, December 1, 2026 (~15:40 CST target mailing)  
**Filings Audited:**
1. **Gustavo Bruno (`AMZC106992716`)** — Paper Claim Form + Schedule of Returns ([packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt)), 8 items, **$171.16** claimed.
2. **Hien Anh Nguyen Bruno (`AMZC101027094`)** — Portal Amendment (**$279.88**, 8 items, submitted Nov 30) + Paper Claim Form & Schedule ([packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt), **$1,034.62**, 18 items) + Untouched Oct 3 Automatic Rows (**$376.74**) = **$1,691.24** combined.

---

## Hypothesis Scorecard (H1–H10)

| # | Hypothesis | Verdict | Summary of DSAR Ground Truth |
|---|---|---|---|
| **H1** | Gustavo Echo Show 5 (`112-6420317-1494618`, $48.59) net money | **CONFIRMED HOLE (Critical)** | DSAR shows **3** `$48.59` `Customer return` refunds (`+$145.77`: two on Jul 27, 2023 87s apart + a 3rd unlinked receipt refund on Aug 15, 2023) minus **1** Sep 3/5 retrocharge (`-$48.59`) = **`+$97.18` net kept**, matching **100% of the 2 returned units** (`$0.00` loss). Plus `"968781963198"` in the schedule is the `Gift Card` ID, not the RMA (`DBFNKQr9RRMA` / `DQFTK9r9RRMA`). |
| **H2** | Hien Anh blank Section I / empty Section II / unmarked Section III | **CONFIRMED HOLE (Critical)** | Violates Page 1 instruction (*"Complete each section"*). Mailroom page-separation or OCR keying off pages 2–3 risks rejection as an unidentifiable blank form (or misrouting Zelle, whose enrolled email/phone isn't named on Page 6 either). **$1,034.62** exposed; 100% fixable today. |
| **H3** | Dual-channel orders (`114-7097845-7029023` & `114-8697013-4761068`) | **CONFIRMED + WORSE ON #1 (Critical / Medium)** | `114-8697013-4761068` (Towels + Pet Fountain) has **2 clean `No Refund` contracts**, needing only a cross-reference note + tracking IDs. **On `114-7097845-7029023`, DSAR refutes the design file:** the Jan 18, 2022 `$27.97` `'Item shipped late'` row is an **item return refund** (`$31.96` Baffect − `$3.99` UPS dropoff fee = `$27.97`), NOT a late-delivery credit! Baffect (`$31.96`, Paper Item 8) was already refunded `$27.97`. |
| **H4** | Proof-of-tender omissions (`G5`, `G7`, and Hien Anh's 18) | **CONFIRMED HOLE (High)** | Every rejection reason requires `Documentation: proof of tender`. Gustavo's `G5` (`$16.86`) and `G7` (`$26.55`) cite zero tracking/RMA; neither packet encloses printouts. Crucially, Hien Anh's DSAR **already contains UPS tracking + RMAs for 16 of her 18 items** (14 direct + 2 via shared consolidated contract), yet her schedule omitted all 16! |
| **H5** | Maternity belts (`114-6689526-3042612` excluded; basis for `111-3773409-1049825`) | **EXCLUDED CONFIRMED; WRONG BELT CLAIMED (High)** | `114-6689526-3042612` (`$24.51`) appears in **neither** packet. Both identical Feb 9, 2023 belts share `Contract ID 46000c5c...`, **but Kohl's tracking `KOH1397558059` & RMA `DpllgLJhRRMA` sit on the EXCLUDED `$24.51` order**, while claimed `111-3773409-1049825` (`$26.55`) shows `Not Applicable` across RMA/tracking/ship option! |
| **H6** | Arithmetic totals + `$376.74` automatic-row overlap | **MATH EXACT; OVERLAP UNEXCLUDED UP TO $376.74 (High)** | All sums (`$171.16`, `$279.88`, `$1,034.62`, `$1,314.50`, `$1,691.24`, `$17.94 − $14.69 = $3.25`) and all 34 per-unit prices are exact to the penny. `S1` Baritone (`$414.36 > $376.74`) and the 8 portal-contested items are excluded from full-item automatic overlap, **but any subset of Paper Items 2–18 (`$620.26`) could already sit in the `$376.74` automatic rows**, contradicting Schedule line 241. |
| **H7** | Top-5 paper item DSAR spot-checks (`$414.36`, `$143.21`, `$86.00`, `$56.14`, `$49.99`) | **CLEAN ON REFUNDS (Low/High tender note)** | Zero item refunds, adjustments, or May 2025 remedial credits on all 5 (`Amazfit` order's `$10.82` and `$5.28` refunds strictly match the two Pilot pen siblings). Minor date error on `Amazfit` (Jul 23, not Jul 15); `TANGKULA` (`$49.99`) lacks DSAR tracking/RMA. |
| **H8** | Nov 30 email says `"mailed Nov 30"`, mails Dec 1 | **IMMATERIAL IF HAND-POSTMARKED DEC 1 (Low)** | Timely under the Dec 1 postmark deadline — **unless** dropped in a collection box and machine-postmarked Dec 2 at a USPS plant. Walk into a USPS retail counter for a Dec 1 hand-stamped postmark / Certified Mail receipt. |
| **H9** | Swim caps (`111-5860530-7100251`, `$13.29` + `$5.82`) | **MEDIUM RISK** | DSAR *does* record the exact date (`2019-08-11`), RMA (`DKhRhjqzRRMA`), and UPS (`1Z6E55999012343495`) — contradicting Schedule line 271. Splitting 2 items across lines 13 & 18 over 1 RMA without multi-item attestation risks line 18 denial (`$5.82`) or exposure if only 1 cap was authorized on `DKhRhjqzRRMA`. |
| **H10** | Full sweep (window, spouse accounts, prices, hidden refunds, attestations) | **2 MORE MAJOR HOLES FOUND IN GUSTAVO'S PACKET** | All 34 items are inside `Sep 5, 2017 – Feb 12, 2026`, sold on `Amazon.com`, U.S.-shipped, on the right spouse's account, with zero cross-spouse overlap. **Sweep uncovered:** (1) **G-1 Redi Shade (`$49.60`)** had a **Jul 15, 2023 `$49.60` refund** 5 days after the Jul 10 retrocharge (**Critical C3**); (2) **G-8 Windshield Sunshades (`$3.25`)** was dropped off **Sep 20, 2023** (26 days late, 20% fee valid), contradicting his sworn Jul 30 timely drop-off (**High H-B**); (3) **G-3 Fisher-Price (`$8.69`)** omits the required `"did not return a different item"` attestation (**Medium M1**); and (4) Page 3 `Printed Name` misaligned above Section IV (**Medium M1**). |

---

## Ranked Adversarial Findings

### CRITICAL

#### C1. Hien Anh Paper Filing (`AMZC101027094`) — Blank Section I, Empty Section II, and Unmarked Section III on Official Claim Form
- **Filing:** Hien Anh Nguyen Bruno — Paper packet ([packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L61-L138)), Items 1–18.
- **Hole:** Page 1 General Instructions ([packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L32-L34)) require completing *each section* of the Claim Form. On her printed form, **Section I** (First/Last Name, Address, Email, Phone, Notice ID, lines 61–76) is completely blank, **Section II** (lines 91–96) has zero entries and no *"See attached Schedule"* pointer, and **Section III** (lines 116–124) leaves all payment checkboxes unmarked and the payment email/phone line blank. Even on the attached Schedule ([packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L235-L239)), two emails (`gustavo@aylons.com` and `Amazon-ha@aylons.com`) and Gustavo's phone `(872) 529-5667` appear without identifying which handle is registered for Zelle. High-speed mailroom slitting/OCR intake keys off Page 2 Section I and Page 3 Section III; if pages 1–5 separate from pages 6–7 or hit automated intake completeness rules, a bare-signature blank form will be flagged deficient or unidentifiable. Conversely, if matched to `AMZC101027094` without a clear *"SUPPLEMENTAL ADDENDUM"* notice on Page 2, a later-dated paper Claim Form risks confusing the record on her Nov 30 online submission.
- **Evidence:** [packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L32-L34), [packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L61-L138), [packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L234-L240).
- **Dollar Exposure:** **$1,034.62** (`$1,002.66` after removing C4), plus superseding-confusion risk to **$279.88** portal items.
- **Fixable Before Mailing:** **YES.** Either reprint pages 2–3 filled, or neatly handwrite in black ink before she signs:
  1. **Section I (Page 2):** `Hien Anh` / `Nguyen Bruno`, `4935 N Kenmore Ave`, `Chicago`, `IL`, `60640`, `Amazon-ha@aylons.com`, her phone number, and Notice ID `AMZC101027094`.
  2. **Section II (Page 2):** Write clearly across the chart: *"SUPPLEMENTAL TO 11/30/2026 PORTAL AMENDMENT (DO NOT REPLACE ONLINE CLAIM) — SEE ATTACHED SCHEDULE OF RETURNS."*
  3. **Section III (Page 3):** Check **`Zelle`** and write the exact Zelle-enrolled email or phone number used on her Oct 3, 2026 submission.
  4. **Header on all 7 pages:** Write `Notice ID: AMZC101027094` in the top margin of pages 2–7 and staple securely.

---

#### C2. Gustavo Paper Filing (`AMZC106992716`) — Item 2 Echo Show 5 ($48.59) Net DSAR Ledger Shows Zero Loss (3 Refunds = $145.77 Minus 1 Retrocharge = $97.18 Kept on 2 Returned Units)
- **Filing:** Gustavo Bruno — Paper packet, Item 2 ([packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L91), [packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L252-L256)), Order `112-6420317-1494618`.
- **Hole:** Because the internal design script deduplicated `Refund Amount` to distinct values per order ([claim-design-and-evidence.md](file:///tmp/claim-review/claim-design-and-evidence.md#L17-L19), [claim-design-and-evidence.md](file:///tmp/claim-review/claim-design-and-evidence.md#L48-L49)), it collapsed **two separate Jul 27, 2023 advance refunds** into one. On `112-6420317-1494618` (purchased Jul 6, 2023: **Qty 3** Echo Show 5 Charcoal, `$269.97 − $135.00 promo + $10.80 tax = $145.77`, i.e. `$48.59`/unit):
  - **Returns initiated (`Returns Status`):** Contract `f8a5c987-8930-416a-80ac-b4590db56f40` (`2023-07-09T20:38:28Z`) authorized **2 units** (`DBFNKQr9RRMA` at `20:39:21Z` and `DQFTK9r9RRMA` at `20:39:22Z`), generating 2 `AdvancedRefund` receivables on Jul 27: `26317072631` (`19:13:37Z`, **`Closed`**) and `26317112441` (`19:15:05Z`, **`Expired` + `ChargeSuccess`**).
  - **All 4 monetary legs (`Refund Details`, 16 raw rows = 4×4 Cartesian grid):**
    1. `2023-07-27T19:08:36.319Z` → `19:14:45.820Z` (`Customer return`, **`+$48.59`**) — Unit 1 advance refund.
    2. `2023-07-27T19:10:03.814Z` → `19:16:13.635Z` (`Customer return`, **`+$48.59`**) — Unit 2 advance refund (87s later).
    3. `2023-08-15T08:54:16.145Z` → `09:00:25.916Z` (`Customer return`, **`+$48.59`**) — **3rd refund**, triggered 4 seconds after unlinked warehouse receipt `8b8df6c4-fcf5-366c-8202-5dba58ce7cc6` (UUIDv3, `Date of Return = 2023-08-15T08:54:12Z`) processed Unit 2 upon arrival instead of closing Receivable `26317112441`.
    4. `2023-09-05T02:08:35.639Z` → `05:24:00.923Z` (`Account adjustment`, **`-$48.59`**) — the Sep 3/5 retrocharge (`ChargeSuccess`) clawing back expired Receivable `26317112441`.
  - **Net result:** `+$48.59 + $48.59 + $48.59 − $48.59 = +$97.18` net refunded = **full value of both returned units (`$0.00` loss)**. (Even if only 1 unit had been returned and only 2 refunds paid, `+$48.59 + $48.59 − $48.59 = +$48.59` is still `$0.00` loss.) Additionally, Schedule line 254 mislabels `Gift Card = 968781963198` as `"return authorization 968781963198"` and cites `July 9, 2023` (return creation) instead of `July 27, 2023` (campus scan).
- **Evidence:** [dsar-gustavo-order-history.csv](file:///tmp/claim-review/dsar-gustavo-order-history.csv), [dsar-gustavo-refund-details.csv](file:///tmp/claim-review/dsar-gustavo-refund-details.csv), [dsar-gustavo-returns-status.csv](file:///tmp/claim-review/dsar-gustavo-returns-status.csv) (`112-6420317-1494618`); [packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L252-L256).
- **Dollar Exposure:** **$48.59** (plus credibility spillover). *What could rescue it:* Only if `Visa - 7908` + Amazon Gift Card statements (`968781963198`) for Jul–Sep 2023 show only **one** `$48.59` credit on Jul 27 despite **two** units being returned (or if **all 3** units were returned).
- **Fixable Before Mailing:** **YES.** Check `Visa - 7908` / Gift Card ledger (`Jul–Sep 2023`) and count kept Echo Show 5s; unless 2 units went back with only 2 total credits (or 3 went back with 3 credits), **remove Item 2 (`$48.59`)** by reprinting (or lining through + initialing on Page 2 & Page 6 if unable to reprint).

---

#### C3. Gustavo Paper Filing (`AMZC106992716`) — Item 1 Redi Shade ($49.60) Received a Second $49.60 Refund on July 15, 2023 (Five Days After the July 10 Retrocharge)
- **Filing:** Gustavo Bruno — Paper packet, Item 1 ([packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L90), [packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L246-L250)), Order `112-0974136-3846667` (and replacement Order `113-9738094-7692231`).
- **Hole:** Same `set(Refund Amount)` deduplication blind spot in the design script. Order `112-0974136-3846667` (Jun 1, 2023) purchased **2** Redi Shade 6-packs (`$49.60` Blackout + `$49.60` Gray = **`$99.20` paid**). On Jun 6, 2023:
  - Contract `46f1a834-ed23-4aab-8a23-c91f00854d7f` (`Return Resolution = Exchange`, `No Refund`, `"Damaged due to inappropriate packaging"`) issued **`$0.00` replacement order `113-9738094-7692231`** (1 Blackout 6-pack) and **`Closed`** exchange receivable `25203464831` when the damaged shade arrived back.
  - Contract `60d82a9e-d4d7-4b18-8176-e0cc6db9eec1` (`Return Resolution = Refund`, `$49.60`, `"No longer needed/wanted"`) opened advance-refund receivable `25252984081` (`Expired` + `ChargeSuccess`).
  - **`dsar-gustavo-refund-details.csv` (9 raw rows = 3×3 Cartesian grid) shows THREE `$49.60` legs on `112-0974136-3846667`:**
    1. `2023-06-09T00:02:22.463Z` → `00:08:32.284Z` (`Customer return`, **`+$49.60`**) — advance refund.
    2. `2023-07-10T07:02:04.720Z` → `09:46:43.492Z` (`Account adjustment`, **`-$49.60`**) — Jul 10 retrocharge.
    3. **`2023-07-15T17:40:42.625Z` → `18:42:28.280Z` (`Customer return`, `+$49.60`)** — **issued 5 days AFTER the Jul 10 retrocharge**, 4 seconds after a `Returns Status` entry on replacement order `113-9738094-7692231` (`Contract ID 34407252-23f1-3419-b4da-654609b62f3f`, `Date of Return = 2023-07-15T17:40:38Z`, `Return Amount = 49.60`, `Return Creation Date = Not Applicable`).
  - **Net result:** `+$49.60 − $49.60 + $49.60 = +$49.60` net refunded against `$99.20` paid! If Gustavo kept the replacement Blackout 6-pack (`113-9738094-7692231`), he paid `$49.60` net for 1 kept 6-pack (`$0.00` loss — the Jul 15 refund already cured the Jul 10 retrocharge). Item 1 is valid **only** if Gustavo returned **all three** physical 6-packs (both originals *plus* the replacement, keeping zero shades).
- **Evidence:** [dsar-gustavo-order-history.csv](file:///tmp/claim-review/dsar-gustavo-order-history.csv), [dsar-gustavo-refund-details.csv](file:///tmp/claim-review/dsar-gustavo-refund-details.csv), [dsar-gustavo-returns-status.csv](file:///tmp/claim-review/dsar-gustavo-returns-status.csv) (`112-0974136-3846667` and `113-9738094-7692231`); [claim-design-and-evidence.md](file:///tmp/claim-review/claim-design-and-evidence.md#L38-L43).
- **Dollar Exposure:** **$49.60**.
- **Fixable Before Mailing:** **YES.** Check Gmail around **Jul 15, 2023** + whether 1 Blackout Redi Shade 6-pack was kept. If kept, **remove Item 1 (`$49.60`)**; if all 3 shades went back, keep `$49.60` and update Item 1's narrative to disclose all 3 returned units (`1Z6V51959010457494`, `1Z24757W9033339922`, and `113-9738094-7692231`) and the Jul 15 partial offset.

---

#### C4. Hien Anh Paper Filing (`AMZC101027094`) — Item 8 Baffect Trash Can & Brush Set ($31.96) Was Already Refunded $27.97 ($31.96 − $3.99 UPS Fee) on Jan 18, 2022
- **Filing:** Hien Anh Nguyen Bruno — Paper packet, Item 8 ([packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L261-L262)), Order `114-7097845-7029023` (same order as Portal Item 2, `Acacia cutting board`, `$46.28`).
- **Hole:** The design file ([claim-design-and-evidence.md](file:///tmp/claim-review/claim-design-and-evidence.md#L158), [claim-design-and-evidence.md](file:///tmp/claim-review/claim-design-and-evidence.md#L221-L224)) treated the `$27.97` refund on `114-7097845-7029023` (`2022-01-18T14:24:08.172Z`, `Reversal Reason = Item shipped late`) as a *"late-shipment credit, NOT an item refund."* DSAR proves the opposite:
  1. Across `dsar-hienanh-refund-details.csv`, late delivery by Amazon is coded `'Item arrived late'`, whereas **`'Item shipped late'` is always a customer-return item refund** (verified on 12 orders, e.g., `112-2137809-9125063`, `113-8037556-3303404`, `114-9998158-6609826`).
  2. Return authorization `DvzGWcR5RRMA` (`UPSDropOff`, `1ZRW18219000981669`, `"Different from website description"`) was created `2022-01-16T15:46:00Z`; **47 hours later** (`2022-01-18T14:24:00Z`), warehouse receipt contract `62725e10-736b-36f5-be5a-3750f6f3b12a` recorded `Return Amount = 27.97` and paid `$27.97`.
  3. **`$31.96` (Baffect item total: `$28.99 + $2.97` tax) − `$3.99` (Amazon's UPS Drop-Off return-shipping fee) = `$27.97` exactly!** *(Note: a second Baffect set ordered Dec 5, 2021 on `112-2189090-1687441` for `$34.14` was also returned Jan 8, 2022 and refunded `$34.14` in full on May 22, 2025.)*
  Swearing on Schedule line 244 that *"no refund was ever received for any of them"* for `$31.96` on an order already under manual review (because Portal Item 2 claims `$46.28` on the same order) will immediately collide with Amazon's `$27.97` refund record.
- **Evidence:** [dsar-hienanh-order-history.csv](file:///tmp/claim-review/dsar-hienanh-order-history.csv), [dsar-hienanh-refund-details.csv](file:///tmp/claim-review/dsar-hienanh-refund-details.csv), [dsar-hienanh-returns-status.csv](file:///tmp/claim-review/dsar-hienanh-returns-status.csv) (`114-7097845-7029023` & `112-2189090-1687441`); [packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L242-L246), [packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L261-L262).
- **Dollar Exposure:** **$31.96** (`$27.97` already refunded + `$3.99` UPS label deduction; plus duplicate-order scrutiny risk onto Portal Item 2 `$46.28`).
- **Fixable Before Mailing:** **YES.** Remove Item 8 (`$31.96`) from Hien Anh's reprinted Schedule, revising her paper claim to **17 items, `$1,002.66`** (contested total **`$1,282.54`**), which also eliminates the dual-channel collision on `114-7097845-7029023`!

---

### HIGH

#### H-A. Hien Anh Paper Filing (`AMZC101027094`) — Zero Proof of Tender Cited or Enclosed for All 18 Paper Items Despite 16 Having UPS Tracking & RMAs in Her DSAR
- **Filing:** Hien Anh Nguyen Bruno — Paper packet ([packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L241-L283)), Items 1–18.
- **Hole:** Pages 4–5 of the Claim Form ([packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L150-L227)) require **`Documentation: proof of tender`** for every applicable rejection category, and Section II ([packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L79-L85)) directs claimants to enclose order/return copies. Her schedule encloses zero printouts and lists **zero** tracking numbers or RMAs — yet `dsar-hienanh-returns-status.csv` holds UPS tracking + RMAs for **16 of the 18 items** (15 of 17 ex-Baffect):
  - **Direct UPS + RMA in DSAR (13 items ex-Baffect):**
    - `S1` Baritone (`$414.36`): UPS `1Z30033A9040908540`, RMA `D5cXgbq6RRMA` (`2019-06-13`)
    - `S2` Chair (`$143.21`): UPS `1Z2A05729013873306`, RMA `Djq7PXRlRRMA` (`2021-12-09`)
    - `S4` Amazfit (`$56.14`): UPS `1ZR7Y0129000416578`, RMA `DqfZNBR1RRMA` (`2021-07-23`; shared `Contract ID bcd93bc8...` whose sibling orders `113-9816394-1838622` & `114-6510017-1829043` were refunded `2021-08-27`, proving delivery!)
    - `S6` Kettle (`$47.79`): UPS `1Z8Y5R629088022455`, RMA `DBXRfkn1RRMA` (`2020-09-24`)
    - `S7` Upgarded Charger (`$46.85`): UPS `1Z030R5F9059345974`, RMA `DKvSW1L5RRMA` (`2025-01-12`)
    - `S9` Car Cover (`$29.98`): UPS `1ZR7Y0039086829872`, RMA `Dqd8PSxzRRMA` (`2022-07-11`)
    - `S10` Food Gloves (`$28.68`): UPS `1Z6E55409026896508`, RMA `DTwvvnpSRRMA` (`2021-01-04`)
    - `S11` Scar Gel (`$26.23`): UPS `1ZR7Y0039053986102`, RMA `DHLfjrRwRRMA` (`2022-02-24`)
    - `S12` Pet Fountain (`$20.09`): UPS `1ZR9Y1909078069183` (`DhGHnfRkRRMA`, `2021-12-02`) / `1ZW995X29092865183` (`D5TqmPRjRRMA`, `2022-01-08`)
    - `S13` + `S18` Swim Caps (`$13.29 + $5.82`): UPS `1Z6E55999012343495`, RMA `DKhRhjqzRRMA` (`2019-08-11`)
    - `S14` Book (`$9.94`): UPS `1Z9E791X9035693013`, RMA `DZb6Ndr2RRMA` (`2023-03-10`)
    - `S15` Cocokind (`$9.91`): UPS `1ZR7Y0039053986344`, RMA `DYLGjRRwRRMA` (`2022-02-24`)
  - **Consolidated-Contract UPS + RMA in DSAR (2 items):**
    - `S3` Sony WH-CH710N (`$86.00`) & `S17` Spatulas (`$6.16`) share `Contract ID 248320a0-09cb-43a6-abb5-e66285973266` (`2021-12-27T06:56:33Z`) with `113-0391985-3361834` (UPS `1ZR7Y0129001942766` / `DL7w6RRSRRMA` and `1ZR7X9659021889735` / `D7zsW4RtRRMA`, `Return Receivable State = Closed`, refunded `$17.63`) and `111-8658441-9980221` (`1ZR7X9659021890723` / `DqzyW5RlRRMA`).
  - **Truly lacking DSAR carrier IDs (2 items, `$58.21`):** `S5` TANGKULA (`$49.99`, `112-9807502-7441813`, `2018-10-05`) and `S16` Songbook (`$8.22`, `113-1320461-0319451`, `2019-11-09`) — check `Amazon-ha@aylons.com` for 2018/2019 return emails.
- **Evidence:** [packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L150-L227), [packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L241-L283); [dsar-hienanh-returns-status.csv](file:///tmp/claim-review/dsar-hienanh-returns-status.csv).
- **Dollar Exposure:** **$1,002.66** avoidable tender-deficiency exposure (`$58.21` residual on `S5` + `S16` if no Gmail records exist).
- **Fixable Before Mailing:** **YES.** Reprint Hien Anh's Schedule with every UPS tracking number, RMA, and consolidated `Contract ID` inline, include a 1–2 page printed DSAR Evidence Appendix (`Order History` + `Returns Status` rows for each order), and include verbatim attestations covering `"Item not returned"`, `"Any other stated reason, or none"`, `"Missing item in multi-quantity return"`, `"Different item in order history"`, and `"Item not returned to seller"`.

---

#### H-B. Gustavo Paper Filing (`AMZC106992716`) — Item 8 Windshield Sunshades ($3.25) Swears a Timely July 30 Drop-Off Contradicted by DSAR's September 20 Kiosk Scan (26 Days Past Window)
- **Filing:** Gustavo Bruno — Paper packet, Item 8 ([packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L97), [packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L292-L299)), Order `112-5989874-6859424`.
- **Hole:** Although `$17.94 − $14.69 = $3.25` is exact, Schedule line 296 states *"dropped off at Whole Foods on July 30, 2023"* and attests under penalty of perjury: *“I returned the item(s) within the time allowed for the return, and in the same condition I received them.”* In DSAR, `2023-07-30T05:48:51Z` was only `Return Creation Date` (on a Jul 26, 2023 purchase). Actual Whole Foods tender occurred **September 20, 2023 (`19:42:04Z` / `19:43:05Z`) — 56 days after purchase (~26 days late)**, proven because its Whole Foods consolidated carton tracking `1Z755WF69006904089` is **shared with Hien Anh's order `111-1328898-9330660`**, which was created `2023-09-20T17:47:09Z` and scanned `2023-09-20T19:42:03Z` (1 minute earlier at the same counter). And `$3.25` is **exactly 20%** of net pre-tax item price (`$16.77 − $0.50 = $16.27`), i.e., a valid late-return fee. Attesting a false drop-off date for `$3.25` undermines the credibility of the entire filing.
- **Evidence:** [dsar-gustavo-order-history.csv](file:///tmp/claim-review/dsar-gustavo-order-history.csv), [dsar-gustavo-refund-details.csv](file:///tmp/claim-review/dsar-gustavo-refund-details.csv), [dsar-gustavo-returns-status.csv](file:///tmp/claim-review/dsar-gustavo-returns-status.csv) (`112-5989874-6859424`); [dsar-hienanh-returns-status.csv](file:///tmp/claim-review/dsar-hienanh-returns-status.csv) (`111-1328898-9330660`, `1Z755WF69006904089`); [packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L292-L299).
- **Dollar Exposure:** **$3.25** direct + packet-wide credibility risk.
- **Fixable Before Mailing:** **YES** — drop Item 8 (`$3.25`).

---

#### H-C. Gustavo Paper Filing (`AMZC106992716`) — Wrong Maternity Belt Order Selected ($26.55 Undocumented vs. $24.51 With Kohl's Tracking `KOH1397558059`) & Missing Proof of Tender on Item 5 ($16.86) and Enclosures
- **Filing:** Gustavo Bruno — Paper packet, Item 7 (`111-3773409-1049825`, `$26.55`), Item 5 (`112-7447141-5461863`, `$16.86`), and Items 4 & 6 (`$9.91`, `$7.71`) ([packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L264-L290)).
- **Hole:**
  1. **Maternity Belts (H5 + H4):** Excluded order `114-6689526-3042612` (`$24.51`) is confirmed absent from both filings. Both identical Size-M Black belts (`B01GO2M7DU`, bought Feb 9, 2023) share `Contract ID 46000c5c-a2fc-498a-b3f0-ef6526a734da` (`2023-02-10T14:57:59Z`). Gustavo could only confirm *at least one* belt went back ([claim-design-and-evidence.md](file:///tmp/claim-review/claim-design-and-evidence.md#L332-L336)), yet the packet claims the **more expensive `$26.55` order (`111-3773409-1049825`)**, which has **`Not Applicable`** across `Return Creation Date`, `RMA`, `Carrier Tracking ID`, and `Return Ship Option` — while the **excluded `$24.51` order (`114-6689526-3042612`)** holds **`Carrier Tracking ID = KOH1397558059`**, **`RMA = DpllgLJhRRMA`**, and **`Label_LabelLess_KohlsUSDropOff`**!
  2. **Car Sun Shade (`Item 5`, `112-7447141-5461863`, `$16.86`, H4):** Cites zero tracking, RMA, or carrier; DSAR `Returns Status` shows `Not Applicable` for `Return Creation Date`, `RMA`, `Carrier Tracking ID`, and `Return Ship Option` (unshared `Contract ID 2c7ec72a...`), failing `proof of tender` unless an Aug 2023 Gmail return/drop-off receipt exists.
  3. **No physical tender printouts enclosed:** Items 4 (`$9.91`, `DQGrWsr5RRMA`) and 6 (`$7.71`, `DxJ7x8GyRRMA`) cite Whole Foods RMAs (which prove QR creation, not drop-off) without attaching Gmail drop-off receipts or DSAR rows.
- **Evidence:** [dsar-gustavo-returns-status.csv](file:///tmp/claim-review/dsar-gustavo-returns-status.csv) (`111-3773409-1049825`, `114-6689526-3042612`, `112-7447141-5461863`, `111-6404703-0759461`, `112-8554984-5686642`); [packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L264-L290).
- **Dollar Exposure:** **$43.41** primary (`$26.55` Item 7 + `$16.86` Item 5), plus **$17.62** tender-documentation exposure on Items 4 & 6 without Gmail/DSAR attachments.
- **Fixable Before Mailing:** **YES (mostly).** Check the Feb 10, 2023 Gmail Kohl's email (`DpllgLJhRRMA`): if only 1 belt was on that QR code (or if unsure which belt went back), **substitute `114-6689526-3042612` (`$24.51`) citing `KOH1397558059` + `DpllgLJhRRMA`** (conservative `-$2.04` adjustment with bulletproof Kohl's tracking!). Attach Gmail drop-off confirmation printouts + DSAR rows for all remaining items; if no email exists for Item 5 (`$16.86`), recognize it may be denied for lack of tender or drop it if Gustavo isn't 100% certain how it went back.

---

#### H-D. Hien Anh Portal + Paper (`AMZC101027094`) — Unverified Overlap Between Paper Items 2–18 ($620.26) and the $376.74 Automatic-Payment Rows
- **Filing:** Hien Anh Nguyen Bruno — Paper packet ([packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L241), [packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L283-L285)).
- **Hole:** While `S1` Baritone (`$414.36 > $376.74`) cannot be a full-item automatic row and the 8 portal-contested items (`$279.88`) were separated by the portal's own UI, **nothing in `/tmp/claim-review/` excludes overlap between Paper Items 2–18 (`$620.26`, or `$588.30` ex-Baffect) and the `$376.74` automatic-payment rows** on her Oct 3 submission. Indeed, an unrefunded DSAR return is omitted from the portal's *"Returns You May Contest"* chart *precisely* when either (a) Amazon shows no carrier receipt or (b) **Amazon already conceded it in the Automatic Payment table** (note e.g. `S3` Sony `$86.00` + `S17` Spatulas `$6.16` sit on a `Closed` consolidated contract, and 13 others have UPS tracking). Schedule line 241's flat statement under perjury certification — *"These 18 returns do not appear in the online claim chart"* — is inaccurate if any sit in the online automatic-payment chart.
- **Evidence:** [packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L241), [packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L283-L285); [claim-design-and-evidence.md](file:///tmp/claim-review/claim-design-and-evidence.md#L400-L403).
- **Dollar Exposure:** Up to **$376.74** in deduplicated disallowance (plus avoidable inaccuracy in line 241).
- **Fixable Before Mailing:** **YES.** Check the read-only portal view / Oct 3 saved confirmation for `AMZC101027094` to see if the `$376.74` automatic rows list order numbers; remove any match. Regardless, qualify Schedule line 241: *"do not appear in the online 'Returns You May Contest' chart; to the extent any item below is already included in the $376.74 automatic-payment calculation on AMZC101027094, Claimant requests no duplicate recovery."*

---

### MEDIUM

#### M1. Gustavo Paper Filing (`AMZC106992716`) — Misaligned `Printed Name` Above Section IV, Missing `"Different Item"` Attestation on Item 3 ($8.69), and Return-Creation Dates Stated as Physical Drop-Off Dates
- **Filing:** Gustavo Bruno — Paper packet ([packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L126-L137), [packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L210-L212), [packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L246-L283)).
- **Holes:**
  1. **Page 3 PDF y-offset:** `"Gustavo Bruno"` printed at line 127 (*above* `IV. CERTIFICATION`), leaving `Printed Name` at line 137 blank unless handwritten.
  2. **Item 3 (`113-3322923-3571426`, Fisher-Price Blocks, `$8.69`) wrong attestation:** Per [claim-design-and-evidence.md](file:///tmp/claim-review/claim-design-and-evidence.md#L56), Amazon's Oct 15, 2024 retrocharge email claimed **`"different item sent"`**. Under Claim Form line 210 (`"Retrocharge — return of different item in order history"`), Gustavo must attest: *“The item(s) I returned were the item(s) I received in this order,” AND “I did not return a different item.”* Schedule Item 3 ([packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L261-L262)) instead gave only the carrier-nonreceipt retrocharge attestation!
  3. **Creation vs. drop-off dates:** Items 1, 2, 3, 4, and 6 label `Return Creation Date` as *"dropped off at [carrier] on [date]"* (e.g. Item 3 created Sep 7 / scanned Sep 18; Item 4 *purchased* Jun 29 / return created Jul 10, mislabeled *"Return requested June 29"*; Item 6 created `2024-08-01T04:33:00Z` = Jul 31, 11:33 PM CDT after Whole Foods closed).
- **Evidence:** [packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L126-L137), [packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L210-L212), [packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L258-L283); [dsar-gustavo-returns-status.csv](file:///tmp/claim-review/dsar-gustavo-returns-status.csv).
- **Dollar Exposure:** **$8.69** on Item 3 attestation mismatch + procedural friction.
- **Fixable Before Mailing:** **YES** — fix all three cleanly if reprinting his packet (or handwrite `Gustavo Bruno` + `12/01/2026` on line 136 and handwrite/initial the `"did not return a different item"` sentence under Item 3).

---

#### M2. Hien Anh Paper Filing (`AMZC101027094`) — Undisclosed Dual-Channel Split on Order `114-8697013-4761068` (Portal JML Towels $26.45 + Paper Item 12 Pet Fountain $20.09)
- **Filing:** Hien Anh Nguyen Bruno — Paper packet, Item 12 ([packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L269-L270)), Order `114-8697013-4761068`.
- **Hole:** DSAR confirms two genuinely distinct `No Refund` return contracts on this 8-item order (`14bfd329...` on `2021-12-02`, RMA `DhGHnfRkRRMA`, UPS `1ZR9Y1909078069183`; and `1c6126ab...` on `2022-01-08`, RMA `D5TqmPRjRRMA`, UPS `1ZW995X29092865183`, `"Missing parts or accessories"`). Because Paper Item 12 omits both tracking IDs and never notes that the first return shipment on `114-8697013-4761068` was claimed on the portal (`JML Towels, $26.45`) while the second is claimed here (`Bonve Pet Fountain, $20.09`), an adjudicator deduplicating by Order ID may reject Item 12 as a duplicate.
- **Evidence:** [dsar-hienanh-returns-status.csv](file:///tmp/claim-review/dsar-hienanh-returns-status.csv) (`114-8697013-4761068`); [packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L269-L270).
- **Dollar Exposure:** **$20.09**.
- **Fixable Before Mailing:** **YES** — add both Contract IDs / UPS numbers and an explicit note on Item 12 explaining the two-return split across portal and paper.

---

#### M3. Hien Anh Paper Filing (`AMZC101027094`) — Swim Caps (`111-5860530-7100251`, Items 13 & 18, $13.29 + $5.82) Split Across Non-Adjacent Lines Over One RMA With False Date Note & Missing Multi-Item Attestation
- **Filing:** Hien Anh Nguyen Bruno — Paper packet, Items 13 & 18 ([packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L271-L272), [packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L281-L282)), Order `111-5860530-7100251`.
- **Hole:** (1) Item 13 inaccurately says *"exact date not separately recorded in DSAR summary"* — DSAR records `2019-08-11T23:14:42Z`, RMA `DKhRhjqzRRMA`, and UPS `1Z6E55999012343495` (`Defective/Does not work properly`). (2) Listing two items from a single RMA at lines 13 and 18 risks a 1-RMA-per-line duplicate rejection of line 18 (`$5.82`), or substantive denial if `DKhRhjqzRRMA` only authorized one cap in Amazon's return portal. (3) Lacks the `"Missing item in multi-quantity return"` / `"Incorrect, ineligible, or missing item"` attestation ([packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L175-L182)).
- **Evidence:** [dsar-hienanh-returns-status.csv](file:///tmp/claim-review/dsar-hienanh-returns-status.csv) (`111-5860530-7100251`); [packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L271-L282).
- **Dollar Exposure:** **$5.82 to $19.11**.
- **Fixable Before Mailing:** **YES** — check `Amazon-ha@aylons.com` for the Aug 11, 2019 `DKhRhjqzRRMA` email to verify both caps were on the RMA; group them adjacently citing `Aug 11, 2019`, `DKhRhjqzRRMA`, `1Z6E55999012343495`, and the multi-item return attestation.

---

### LOW

#### L1. Hien Anh Paper Filing (`AMZC101027094`) — Minor Return-Date Typos on Items 4 & 14, and Personal Confirmation Needed on Spousal-Handled Item 7 ($46.85)
- **Filing:** Hien Anh Nguyen Bruno — Paper packet, Items 4, 7, 14 ([packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L253-L260), [packet-hienanh.txt](file:///tmp/claim-review/packet-hienanh.txt#L273-L274)).
- **Hole:** Item 4 (`Amazfit`, `$56.14`) lists return date `Jul 15, 2021` (the sibling Pilot pens' return date) instead of **`Jul 23, 2021`**; Item 14 (`Boy, the Mole...`, `$9.94`) lists `Feb 2023` instead of **`Mar 10, 2023`**. On Item 7 (`'Upgarded' Charger`, `$46.85`, `114-2267597-8358633`), the order is properly on Hien Anh's account, but Gustavo handled the Jan 12, 2025 UPS drop-off ([claim-design-and-evidence.md](file:///tmp/claim-review/claim-design-and-evidence.md#L147)) — Hien Anh should personally review and confirm it with Gustavo before signing Section IV *"to the best of my knowledge."*
- **Dollar Exposure:** **$0** once corrected on reprint and reviewed before signing.
- **Fixable Before Mailing:** **YES.**

---

#### L2. Both Paper Filings — Nov 30 `"Mailed Nov 30"` Email Discrepancy Is Immaterial, PROVIDED Both Envelopes Receive a Dec 1 Retail Counter Hand-Postmark
- **Filing:** Gustavo Bruno (`AMZC106992716`, request `#3179932`) and Hien Anh Nguyen Bruno (`AMZC101027094`).
- **Hole:** Saying `"mailed Nov 30"` in yesterday's email while mailing Dec 1 has zero substantive impact under a **December 1, 2026 postmark deadline** ([packet-gustavo.txt](file:///tmp/claim-review/packet-gustavo.txt#L40-L41)). However, dropping envelopes into a street collection box today risks a **December 2** regional plant machine postmark — which *is* fatal to a paper Claim Form and will not be cured by a Nov 30 email.
- **Dollar Exposure:** **$0** if hand-postmarked Dec 1 at a USPS counter; **100% of both paper packets** if machine-postmarked Dec 2.
- **Fixable Before Mailing:** **YES** — hand both envelopes across a USPS retail counter before ~15:40 CST today for a **Dec 1, 2026 round-date hand stamp / Certified Mail receipt**.

---

## (1) One-Paragraph Bottom Line Per Filing

**Gustavo Bruno (`AMZC106992716` — currently $171.16 across 8 items):** Do **not** mail this packet as-is without checking your car packet against three hard DSAR contradictions created by the design script's `set(Refund Amount)` deduplication bug and `Return Creation Date` mislabeling. On **Item 2 (Echo Show 5, `$48.59`)**, DSAR shows three `$48.59` refunds (`+$145.77`) minus one `$48.59` retrocharge = `$97.18` net kept for 2 returned units (`$0` loss unless card/gift-card statements prove one Jul 27 refund never posted, or all 3 units went back); on **Item 1 (Redi Shade, `$49.60`)**, DSAR shows an undisclosed **Jul 15, 2023 `$49.60` refund** 5 days after the Jul 10 retrocharge (`$0` loss unless all 3 shades, including the `$0` replacement, were returned); and on **Item 8 (Windshield Sunshades, `$3.25`)**, DSAR proves the Whole Foods drop-off happened **Sep 20, 2023** (26 days past the return window, making the 20% fee valid and your sworn Jul 30 timely drop-off demonstrably false). Dropping Items 1, 2, and 8 (unless rescued by Jul 2023 card statements / 3-shade return), switching **Item 7 (Maternity Belt)** from undocumented `111-3773409-1049825` (`$26.55`) to `114-6689526-3042612` (`$24.51`, which carries Kohl's tracking `KOH1397558059` + RMA `DpllgLJhRRMA`), adding the `"did not return a different item"` attestation to **Item 3 (`$8.69`)**, fixing the misaligned `Printed Name` on Page 3, and enclosing DSAR/Gmail tender printouts trims the claim to a rock-solid **$67.68** (or **$50.82** if undocumented Item 5 `$16.86` has no Gmail receipt) with zero perjury or credibility exposure.

**Hien Anh Nguyen Bruno (`AMZC101027094` — $279.88 portal + $1,034.62 paper + $376.74 automatic):** Her **$279.88** portal amendment is clean and confirmed, and 17 of her 18 paper items (`$1,002.66`), including all five largest items (`$414.36` baritone, `$143.21` chair, `$86.00` Sony headphones, `$56.14` Amazfit, `$49.99` TANGKULA), pass DSAR refund verification — **but** her printed paper packet has three fixable landmines that urgently call for reprinting pages 2–3 and 6–7 before she signs today: (1) **Pages 2–3 leave Section I, Section II, and Section III completely blank**, risking mailroom/OCR rejection of all `$1,034.62`; (2) **Paper Item 8 (Baffect set, `$31.96`, `114-7097845-7029023`) was already refunded `$27.97`** (`$31.96 − $3.99` UPS fee) on Jan 18, 2022 under `'Item shipped late'`, making the *"no refund was ever received"* attestation false on an order already under dual-channel review; and (3) **her schedule cites zero tender proof even though her DSAR holds UPS tracking + RMAs for 15 of the remaining 17 items (`$944.45`)**. Filling Sections I–III on Pages 2–3, dropping Item 8 (revising paper to **17 items, `$1,002.66`**, contested total **`$1,282.54`**), printing all 15 UPS tracking/RMA numbers + DSAR row excerpts + omnibus attestations + a dual-channel note on Item 12 (`114-8697013-4761068`) + a non-duplication qualifier for the `$376.74` automatic rows turns a vulnerable packet into an audit-proof filing.

---

## (2) Pre-Mailing Physical Checklist (Before Sealing Both Envelopes Today)

- [ ] **1. Quick Pre-Print Verification Checks (15 min at computer before reprinting):**
  - [ ] **Gustavo `Visa - 7908` / Gift Card `968781963198` (`Jun–Sep 2023`):** Confirm whether Redi Shade (`$49.60`) posted a Jul 15, 2023 credit (and whether 1 Blackout shade was kept) and whether Echo Show 5 (`$48.59`) posted three credits vs. one charge. Unless disproven, drop Items 1 & 2 (and definitely drop Item 8 `$3.25`).
  - [ ] **Gustavo Gmail (`Feb 10, 2023` & `Aug 13, 2023`):** Check Kohl's QR email (`DpllgLJhRRMA`) for belt count and check for any return email on Item 5 (`112-7447141-5461863`, `$16.86`), plus print Whole Foods drop-off confirmation emails for Items 4 (`DQGrWsr5RRMA`) & 6 (`DxJ7x8GyRRMA`).
  - [ ] **Hien Anh Portal Confirmation (`AMZC101027094`) & Gmail (`Aug 11, 2019`, `Oct 2018`, `Nov 2019`):** Check if order numbers for the `$376.74` automatic rows are visible on the portal; check `DKhRhjqzRRMA` email for 1 vs. 2 swim caps; check for any return emails on `S5` TANGKULA (`112-9807502-7441813`) and `S16` Songbook (`113-1320461-0319451`).
- [ ] **2. Hien Anh's Packet (`AMZC101027094`) — Physical Form & Enclosures:**
  - [ ] **Page 2, Section I:** Filled with `Hien Anh` / `Nguyen Bruno`, `4935 N Kenmore Ave, Chicago, IL 60640`, `Amazon-ha@aylons.com`, her phone number, and Notice ID **`AMZC101027094`**.
  - [ ] **Page 2, Section II:** Marked *"SUPPLEMENTAL TO 11/30/2026 ONLINE SUBMISSION (DO NOT SUPERSEDE) — SEE ATTACHED SCHEDULE OF RETURNS."*
  - [ ] **Page 3, Section III:** **`Zelle`** checked, with the **exact** Zelle email or phone number from her Oct 3 submission written on line 123.
  - [ ] **Page 3, Section IV:** Signed **personally in wet ink by Hien Anh Nguyen Bruno** (after she reviews the final item list including Item 7), with `Hien Anh Nguyen Bruno` printed on `Printed Name` and **`12/01/2026`** on `Date`.
  - [ ] **Pages 6–7 (Schedule) + Enclosures:** Baffect (`$31.96`) removed (`17 items, $1,002.66`); all 15 UPS tracking + RMA numbers, corrected dates (`Jul 23, 2021` on Item 4; `Aug 11, 2019` on Swim Caps; `Mar 10, 2023` on Book), Item 12 dual-channel note, `$376.74` non-duplication clause, and omnibus attestations included; DSAR `Order History` + `Returns Status` excerpt sheet attached; `Notice ID: AMZC101027094 — Page X of Y` on every page.
- [ ] **3. Gustavo's Packet (`AMZC106992716`) — Physical Form & Enclosures:**
  - [ ] **Page 2 Section II & Pages 6–7 Schedule:** Reprinted cleanly (preferred) reflecting removed/updated items (`$67.68` or verified figure), `114-6689526-3042612` (`$24.51`, `KOH1397558059`, `DpllgLJhRRMA`) on the Maternity Belt, corrected creation vs. drop-off dates, and the `"did not return a different item"` attestation on Fisher-Price (`$8.69`). *(If unable to reprint from the car, line through removed items on Page 2 & Schedule, handwrite the Fisher-Price attestation + corrected total, and initial/date `"GB 12/01/2026"` next to every edit.)*
  - [ ] **Page 3, Section III:** `Check` marked `X` (matches Schedule).
  - [ ] **Page 3, Section IV:** Wet-ink **Signature** by Gustavo Bruno, **`Gustavo Bruno` handwritten on the `Printed Name` line** (fixing the PDF y-offset that printed his name above Section IV), and **`12/01/2026`** on `Date`.
  - [ ] **Enclosures & Headers:** Attach printed DSAR rows + Gmail return/drop-off confirmations; write `Notice ID: AMZC106992716 — Page X of Y` on every page.
- [ ] **4. Copies, Separate Envelopes, & USPS Counter Postmark (Before ~15:40 CST):**
  - [ ] Photograph/scan **every signed page and enclosure** of both packets before sealing (per Page 1 instruction: materials will not be returned).
  - [ ] Mail in **two separate envelopes** (one per Notice ID) addressed to: `Amazon Return Policy Litigation, Attn: Claim Forms, PO Box 10, East Brunswick, NJ 08816-9998`, with matching return addresses.
  - [ ] Hand both envelopes to a **USPS retail counter clerk** (do *not* drop in an outdoor blue box) and obtain a **December 1, 2026 hand-stamped postmark / Certified Mail receipt**.

---

## Optional Execution Plan (If You Want Reprint-Ready Files Generated Now)

If you want me to generate corrected, print-ready text/PDF replacements before your ~15:40 CST post-office run (into `/tmp/claim-review/revised/`, leaving original files untouched), confirm your factual answers on the items above and approve these steps:

1. **Generate Hien Anh's Revised Schedule + DSAR Tender Appendix** (`/tmp/claim-review/revised/hienanh-schedule-revised.txt` / `.pdf` + `hienanh-dsar-evidence.pdf`): 17 items (`$1,002.66`, dropping Baffect `$31.96`), embedding all 15 DSAR UPS tracking numbers, RMAs, consolidated Contract IDs, corrected dates, dual-channel disclosure on `114-8697013-4761068`, `$376.74` automatic-row non-duplication clause, omnibus Claim Form attestations, and formatted DSAR excerpt tables, plus filled Section I–III overlay on pages 2–3.
2. **Generate Gustavo's Revised Form/Schedule + DSAR Tender Appendix** (`/tmp/claim-review/revised/gustavo-schedule-revised.txt` / `.pdf` + `gustavo-dsar-evidence.pdf`): removing Items 1, 2, and 8 (unless your card/house check rescues Item 1 or 2), switching Item 7 to `114-6689526-3042612` (`$24.51`, `KOH1397558059`, `DpllgLJhRRMA`), adding the `"different item"` attestation on Item 3 (`$8.69`), fixing creation vs. drop-off dates and Page 3 `Printed Name` placement, and attaching a DSAR tender table.
