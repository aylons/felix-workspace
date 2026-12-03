# Erie declarations verification — 2026-11-17

Source: PDFs Gustavo uploaded 2026-11-17, read directly (pdftotext). This supersedes
the Gemini summary as the grounded record wherever the two differ.

## Batch contents — read this first

Of the 9 uploaded files, **only one is an Erie document**:

| File | What it actually is | Pages |
|---|---|---|
| document9.pdf | **Erie Auto Policy Declarations (Continuation Notice)** — the document verified below | 3 |
| document.pdf | IRS Form 1040 Account Transcript, tax period ending 12-31-2025 (requested 11-18-2026) | 1 |
| document2.pdf | IRS Form 1040 Tax Return Transcript, tax period ending 12-31-2024 | 8 |
| document3.pdf | IRS Form 1040 Tax Return Transcript, tax period ending 12-31-2023 | 8 |
| document4.pdf | IRS Form 1040 Account Transcript, tax period ending 12-31-2024 | 1 |
| document5.pdf | IRS Form 1040 Account Transcript, tax period ending 12-31-2023 | 1 |
| document6.pdf | IRS Form 1040 Tax Return Transcript, tax period ending 12-31-2025 | 9 |
| document7.pdf | IRS Form 1040 Account Transcript, tax period ending 12-31-2022 | 1 |
| document8.pdf | IRS Form 1040 Account Transcript, tax period ending 12-31-2025 — **byte-identical duplicate of document.pdf** (same MD5) | 1 |

The 8 IRS transcripts belong to the N-400 transcript pull, not this goal; no tax
figures are reproduced here. **No home-policy document was in the batch** — home
policy Q60-6310207 cannot be verified from these files (see below).

## The Erie document (document9.pdf), as printed

- Insurer: Erie Insurance Exchange, NAIC 26271. Form IL DEC 10/22, run WFS 11/07/2026.
- **Policy: Q12 1316535** — matches Q12-1316535 on record.
- **Named insured: GUSTAVO BRUNO & HIEN ANH NGUYEN**, 4935 N Kenmore Ave, Chicago, IL 60640-3709.
- **Period: 12/13/2026 to 12/13/2027.**
- **Total annual premium: $2,373.00** ("This is not a bill").
- **Agent: SCHULTZ INSURANCE GROUP**, 6416 N Central Ave, Chicago, IL 60646-2902,
  phone **(773) 775-4558**, agent code MM4414. No individual agent name appears
  anywhere in the declarations — no "Jamie" or any other person is named.

### Vehicles, drivers, rating

| | Vehicle 1 | Vehicle 2 |
|---|---|---|
| Vehicle | 2015 Honda Fit, VIN 3HGGK5H84FM733756 | 2009 Mini Cooper, VIN WMWMR33529TU95732 |
| Driver | Gustavo Bruno (42, Married, Male) | Hien Anh Nguyen (42, Married, Female) |
| Use / annual miles | To work 6–10 / **8,501 or greater** | To work 6–10 / **up to 8,500** |
| Annual premium | **$1,333.00** | **$992.00** |

Mileage bands as rated are directly relevant to the brief's use-class/mileage
audit: the Fit sits in the top band (8,501+), the Mini in the up-to-8,500 band.

### Coverages and per-vehicle premiums (as printed, Veh 1 / Veh 2)

- Bodily Injury $100,000/$300,000 — $231 / $282
- Property Damage $100,000 — $286 / $255
- **Medical Payments $1,000 per person — $7 / $5**
- UM/UIM Bodily Injury $100,000/$300,000 — $73 / $75
- Comprehensive, $1,000 deductible — $101 / $62 (total $163)
- Collision, $1,000 deductible — $586 / $264 (total $850)
- Transportation Expenses (Comprehensive Class 2 and Collision Class 2) — INCL
- Roadside Service — INCL
- Optional coverages total — $49 / $49 (total $98)
- ERIE Auto Plus — $48.00 (Deductible Diminished up to $0)
- Arithmetic checks out exactly: 1,333 + 992 + 48 = 2,373.

### Discounts that apply (as printed, both vehicles)

Advance Quote, Annual Payment Plan, **Anti-Lock Brake**, Multi-Car,
Multi-Policy – Auto/Home, **Passive Restraint/Multiple Airbags**,
**Prior Bodily Injury Limits**.

### Surcharge (as printed)

**Defensive Driver Plan (DDP) – AA3 surcharge** — driver Gustavo Bruno,
vehicle 1, date 01/30/2026.

### Diminishing Deductible

Explained in the declarations as an **ERIE Auto Plus endorsement feature**, not
a discount: comprehensive and collision deductibles reduce $100 per consecutive
claims-free policy year, maximum reduction $500, floor $0.

### Rate Lock

**No mention of ERIE Rate Lock anywhere in the declarations** (full-text search
of all 9 files: zero hits). Rate Lock status remains genuinely unknown and
still has to be asked of the agent first, exactly as the Argon memo flagged.

## Verdict vs the Gemini summary

**Confirmed exactly:** policy number, period, total premium $2,373, per-vehicle
premiums ($1,333 Fit / Gustavo, $992 Mini / Hiển Anh), BI 100/300, PD $100k,
UM/UIM 100/300, comprehensive and collision $1,000 deductibles, Auto Plus $48,
roadside included, and the Multi-Car, Multi-Policy, Advance Quote and Annual
Payment Plan discounts. Gemini's cost split (collision $850, comp $163,
roadside/rental $98, Auto Plus $48) also reconciles to the cent.

**Discrepancies and omissions in the Gemini summary:**

1. **Medical Payments: Gemini said $5,000 per person — the declarations say
   $1,000 per person.** Material; the PDF governs. (Gemini's "$1,214
   liability+UM/UIM" split bucket is the PDF's $1,202 liability+UM/UIM plus
   the $12 MedPay, which explains the bucket but not the $5,000 limit.)
2. **The DDP–AA3 surcharge on Gustavo / vehicle 1 (01/30/2026) is entirely
   absent from the Gemini summary.** A surcharge is applying to the policy and
   belongs in the agent-call decision set.
3. **Gemini's discount list was incomplete:** it missed Anti-Lock Brake,
   Passive Restraint/Multiple Airbags, and Prior Bodily Injury Limits.
4. **Diminishing Deductible is not a "discount" in the document** — Gemini
   listed it among discounts applied; the declarations place it under the
   ERIE Auto Plus endorsement.
5. **Rental "$30/day, $900 max" is not in the declarations.** The document
   shows Transportation Expenses Class 2 (Traditional Sedan) as INCL with a
   $49/vehicle optional total; any day/max limits live in endorsement AFAA02
   (Roadside And Rentals), which was not in the batch. Treat the $30/$900
   figures as unverified.
6. **Home policy Q60-6310207: unverifiable from this batch** — no home
   document was uploaded. The only home-related evidence in the auto
   declarations is the Multi-Policy – Auto/Home discount applying to both
   vehicles, which confirms a bundled Erie home policy exists, not its number
   or terms.
