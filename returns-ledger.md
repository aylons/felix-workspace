# Returns ledger — every return matched to money received
Built 2026-11-23 at Gustavo's direction ("tight = from a list of returns,
which ones were accounted for in return amount"). Matching method: Temu
refund-issued emails (amount + Refund ID) ↔ Plaid card postings (amount +
date). Postings match refunds 1:1 by amount. Update on every returns run.

## Temu refunds — ACCOUNTED (email amount = card posting)
| Refund / order | Issued | Amount | Posted |
|---|---|---|---|
| D04 return, PO-211-21675498670711842-D04 | Nov 16 | $4.57 | Savor ••7747, Nov 17 |
| No-return partial, PO-211-21675498670711842 | Nov 16 | $2.08 | Savor ••7747, Nov 17 |
| Partial refund, PO-211-09950367509111842 | Nov 3 | $16.52 | Quicksilver ••1792, Nov 3 |
| Partial refund, PO-211-02434054021751842 | Oct 19 | $7.12 | Savor ••7747, Oct 20 |
| Partial refund, PO-211-21675498670711842 | Oct 19 | $2.28 | Savor ••7747, Oct 20 |

## Temu credits received — NOT yet attributed
| Posted | Amount | Card | Suspected source |
|---|---|---|---|
| Nov 20 | $40.80 | Savor ••7747 | Return PO-211-15447825157751842 (warehouse received the package Nov 19, "refund will be issued") and/or PO-211-175524… (return requested Nov 15) |
| Nov 21 | $32.73 | Savor ••7747 | Same pair of returns — amounts sit in the refund emails (Gmail ids 1a1f45cf0e37a619, 1a1e09713df41429, 1a1e4923162e80ba); read paused by a Gmail connector rate limit 2026-11-23, finish when it recovers |
| | **$73.53 total unattributed** | | Shorts refund $3.94 has NOT posted yet — expected by Nov 25, consistent |

Note: Temu also posts small price-adjustment credits (Sep–Nov, $0.24–$17.95)
that are not returns; they are out of this ledger's scope.

## Other returns and their money
| Return | Filed | Expected | Received | Status |
|---|---|---|---|---|
| SONOFF pair (Amazon) | dropped Nov 16, Whole Foods | $78.89 | refunds issued Nov 16 | Accounted (issued); posting due by Nov 23 — verify |
| Temu running shorts | dropped Nov 16, UPS Store | $3.94 | Temu received Nov 19, in inspection | Pending; refund expected by Nov 25 |
| Temu Dorothy costume + butterfly wrench HRVS45C8 | filed; drop due Nov 30 | $20.41 → Google Pay | $0 | Not yet dropped |
| AliExpress soil sensors ×5 | filed; FedEx/Walgreens drop due Dec 5 | $31.11 | $0 | Not yet dropped |
| Amazon Hydro DUO + eye-hook screws | filed; UPS drop due Dec 16 | $62.42 | $0 | Not yet dropped |
| Temu scat mats D03 | on hold (testing cat stairs) | — | — | No refund while held |
