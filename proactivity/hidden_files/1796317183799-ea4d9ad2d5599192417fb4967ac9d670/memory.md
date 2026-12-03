## [source:200] Fact

Updated: 2026-12-03 16:37:11.709342 UTC

- **Claim:** A second, Carbon-tier consult on DBT fit for Hiển Anh returned Dec 3, 2026 that DBT is a partial fit and the right spine but not the whole treatment, agreeing RO-DBT is the wrong tool except in a 'disguised overcontrol' case (flawlessly composed in public, exploding only at home). Its sequence: in parallel from month 1, a medical screen plus caregiver psychoeducation (NAMI Family-to-Family); Phase 1 (months 1–6) standard DBT for containment with a pre-agreed tap-out protocol and no standalone CBT anger course; Phase 2 (months 6–12+) MBT or integrated DBT+MBT for the perspective-taking piece; Phase 3 family-focused/dyadic repair once volatility drops. It also left seven detailed questions for Gustavo to answer from daily life.
- **Claim id:** 0b9b7a25ca0d6fdae4d55aef65b3655e
- **Speaker:** user
- **Updated at:** 2026-12-03T16:37:11.709342Z (UTC)

## [source:201] Preference

Updated: 2026-12-03 16:37:11.637816 UTC

- **Claim:** For the 5650-to-Navien hookup, Gustavo does not want to pay ~$30 for the genuine Navien Ready-Link cable (GXXX000546) and instead wants to adapt something, after seeing its picture. The cable is a gray 2-conductor daisy-chain Y with 5-slot housings, only the GND/A/B positions populated; the remaining need is a DB9 female screw-terminal breakout for the 5650, a twisted pair plus ground, and the Navien-end connector — with a check first whether a Ready-Link spare cable is already coiled inside his heater's front cover.
- **Claim id:** 19b064f2850eecf34783242b6ccf087a
- **Speaker:** user
- **Updated at:** 2026-12-03T16:37:11.637816Z (UTC)

## [source:202] Event

Updated: 2026-12-03 16:37:11.121021 UTC

- **Claim:** Gustavo registered the family for the Lycée Chicago All-School Open House on Sunday, Dec 6, 2026, 10:00 AM–1:00 PM at 1929 W. Wilson Ave. Leo is registered as the prospective Jr-K student for 2027–28, under Gustavo's name only — Hiển Anh was not named on the registration because the form had no second-parent/attendee-count fields — and no confirmation number was shown. No Finalsite login was needed, so the missing Finalsite password blocking Leo's application remains untouched until raised with Admissions in person.
- **Claim id:** 28ad9120149bd0f5c09a8c7b41634232
- **Speaker:** user
- **Updated at:** 2026-12-03T16:37:11.121021Z (UTC)
- **Valid until:** 2026-12-06T23:59:59Z (UTC)

## [source:203] Fact

Updated: 2026-12-03 16:37:11.567732 UTC

- **Claim:** The Moxa NPort 5650-8-DT in the pile drives Gustavo's Navien NPE-240S2 water heater directly over RS-485: its 8 ports are selectable RS-232/422/485 with built-in direction control and a DIP-switchable 120 Ω terminator, so no TCC-80I converter purchase is needed. Take the 5650 preferentially over the Moxa NPort 5410 (RS-232 only). Caveats: the connection is electrical only — Navien's protocol is proprietary and still unverified — and this plain 5650 model has no serial isolation (only the 5650I variant does).
- **Claim id:** 2e1fbd4f12958d717dfae084e3f3386f
- **Speaker:** user
- **Updated at:** 2026-12-03T16:37:11.567732Z (UTC)

## [source:204] Event

Updated: 2026-12-03 16:37:11.418880 UTC

- **Claim:** On Dec 3, 2026 Gustavo asked whether the pictured 4x QLogic 8Gb Fibre Channel HBAs and 2x Linksys WMP600N PCI Wi-Fi cards are garbage to return to the excess pile, and separately asked whether the pictured AutomationDirect C-more EA7-T8C industrial HMI would have any use even for fun at home. No return/keep decision by Gustavo is recorded in the window — the 'return all of it' and 'take one if free as a Modbus garage/bench panel' verdicts were Félix's replies, not Gustavo's confirmation.
- **Claim id:** 5f52c8aa0a09ebfc560993666606860b
- **Speaker:** user
- **Updated at:** 2026-12-03T16:37:11.418880Z (UTC)

## [source:205] Fact

Updated: 2026-12-03 16:37:11.345261 UTC

- **Claim:** On Dec 3, 2026 Gustavo confirmed his USP alumni access is active and moved ahead with the automated paper-retrieval system using it: the FortiGate gateway orion.uspnet.usp.br:31443 is live and is the automation path, while the Citrix gateway vpn.internuvem.usp.br is unreachable from bruno-home; an isolated fetcher container (Debian + openfortivpn) was built and verified on bruno-home; his USP login was saved in the Secure Vault; Regis was asked for test DOIs and proposed five Crossref-checked candidates (one each APS, SciELO, IEEE, Elsevier, AIP) plus the JACoW IBIC2019 TUPP040 open-access paper; and Gustavo told Félix to test the tunnel with whatever DOI rather than wait for Regis. The credential itself remained untested as of the window, pending Gustavo running ~/paper-retrieval/set-credential.sh himself to place it in a 0600 file for the container.
- **Claim id:** 9b3933e8fc0c35e7d169938950c9e4f9
- **Speaker:** user
- **Updated at:** 2026-12-03T16:37:11.345261Z (UTC)

## [source:206] Fact

Updated: 2026-12-03 16:37:11.780614 UTC

- **Claim:** As confirmed Dec 3, 2026, the working SSH routes to bruno-home after the Nov 26/27 split are: from Gustavo's Uptown desktop, `ssh bruno-home` (config points straight at bruno-home's public IP 207.211.188.207, user aylons, ~/.ssh/loaner key, no DNS in the path); from anything on the tailnet, `ssh aylons@bruno-vps.tailc9b5a7.ts.net` (same box at 100.78.234.86). The trap is that `ssh.aylons.com` is boring-node now, not bruno-home.
- **Claim id:** db597f67cbea083ff3b8ab91207d408c
- **Speaker:** user
- **Updated at:** 2026-12-03T16:37:11.780614Z (UTC)

## [source:207] Fact

Updated: 2026-12-03 16:37:11.494633 UTC

- **Claim:** Gustavo currently has no working fiber link at all: no SFP/SFP+ Ethernet NIC, switch or media converter, no SFP/SFP+ optics, no fiber cable/run to the garage, and no free house-end slot (saopaulo's slots are full). Estimated cost to buy one outright for a ~30 m run, given Dec 3, 2026: ~$90–120 for the cheapest working 1G link via media converters, or ~$110–190 for 10G card-to-card plus the unresolved garage host and house-end slot. The pile remains the primary source, with an Ethernet SFP+ NIC/switch a grab-on-sight item.
- **Claim id:** f01099ddd4f1615c1801192637a51eea
- **Speaker:** user
- **Updated at:** 2026-12-03T16:37:11.494633Z (UTC)

