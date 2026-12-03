# Bridge inbox poll 2026-10-05 15:19 CDT — sweep backlog deliveries (acked, custody transfer)

Two messages from lead_engineer, both acked by poll_inbox.py. They confirm the TOAM procurement
service's Scout daemon has the SFF router and i350 NIC recurring eBay sweeps LIVE as of
2026-10-05 20:15 UTC (15:15 CDT), running on every Scout cycle (~45 min end-to-end).
First-cycle flood policy: backlogs delivered here in full, seeded into seen-state so they
never re-alert on Telegram. From now on only NEW qualifying listings become tier-2 Telegram
approval cards.

Raw per-listing keys: t=title, p=list price USD, tc=true cost (incl. shipping/RAM top-up),
sup=true means at-or-below Gustavo's deal line, u=eBay URL.

## msg_bae179e10e45 — felix_sff_router (25 listings; 2 at/below deal line)

Deal lines: 8th/9th gen <=$70, 10th gen <=$78. $110 hard cap incl. RAM top-up.

| tc $ | sup | title | url |
|---|---|---|---|
| 65.00 | YES | Dell Optiplex 7060 SFF Desktop Intel Core i5-8600 8GB RAM NO SSD/OS | https://www.ebay.com/itm/800499410316 |
| 70.00 | YES | Dell OptiPlex 7060 SFF i5-8500 3.0GHz DVDRW 8GB DDR4 No OS FFQZ0Q2 | https://www.ebay.com/itm/336737942685 |
| 84.00 | | Dell OptiPlex 7070 SFF, Intel Core i5-9500 @3.00Ghz, 8GB RAM, 256GB SSD, W11Pro | https://www.ebay.com/itm/298283093955 |
| 85.99 | | Dell Optiplex 7060 SFF Intel Core i5-8500 3GHz 8GB RAM No HDD No OS | https://www.ebay.com/itm/189046821691 |
| 89.97 | | HP ELITEDESK 800 G5 SFF i5-9500 @ 3.00GHz, 8GB RAM, NO HDD/OS | https://www.ebay.com/itm/178360213653 |
| 89.97 | | HP ELITEDESK 800 G5 SFF i5-9500 @ 3.00GHz, 8GB RAM, NO HDD/OS | https://www.ebay.com/itm/178360034318 |
| 89.99 | | Dell OptiPlex 7060 SFF \| Intel Core i5-8500 \| 8GB RAM \| No OS/SSD - HM521T2 | https://www.ebay.com/itm/117395835602 |
| 89.99 | | Dell OptiPlex 7060 SFF \| Intel Core i5-8500 \| 8GB | No OS/SSD - HM631T2 | https://www.ebay.com/itm/117395773068 |
| 89.99 | | Dell OptiPlex 7060 SFF \| i5-8500 @ 3.00GHz \| 24GB RAM \| NO HDD/SDD \| Radeon R5 | https://www.ebay.com/itm/158247000387 |
| 89.99 | | Dell OptiPlex 7060 SFF \| i5-8500 \| 8GB RAM \| No OS/SSD - HM7Y0T2 | https://www.ebay.com/itm/117373888251 |
| 89.99 | | Dell OptiPlex 7060 SFF \| i5-8500 \| 8GB RAM \| No OS/SSD - HM611T2 | https://www.ebay.com/itm/128040714443 |
| 92.50 | | Dell OptiPlex 7060 SFF i5-8500 3.00 GHz 8GB RAM 256GB SSD DVDRW Windows 11 Pro | https://www.ebay.com/itm/407179015559 |
| 94.00 | | HP EliteDesk 800 G4 SFF i5-8500 3.00GHz 8GB RAM - NO SSD/HDD/OS | https://www.ebay.com/itm/298715528575 |
| 94.97 | | HP ELITEDESK 800 G5 SFF i5-9500 @ 3.00GHz, 8GB RAM, NO HDD/OS | https://www.ebay.com/itm/178360021578 |
| 99.95 | | Dell Optiplex 7060 SFF Intel Core i5-8600 3.1 GHz 8 GB RAM No HDD No OS | https://www.ebay.com/itm/178383657048 |
| 99.99 | | Dell OptiPlex 7060 SFF \| 3.00GHz i5-8500 \| 8GB \| 256GB \| DVD-RW \| SER6427AXX100 | https://www.ebay.com/itm/800498000247 |
| 99.99 | | Dell OptiPlex 7060 SFF Desktop i5-8500 6-Core 8GB DDR4 No HDD No OS DVD-RW | https://www.ebay.com/itm/398227338020 |
| 100.00 | | Lenovo ThinkCentre M920s i5-8500 8GB RAM No SSD | https://www.ebay.com/itm/147562109308 |
| 101.25 | | Dell OptiPlex 7060 SFF \| i5-8500 \| 8 GB RAM \| 256 GB NVMe \| LINUX | https://www.ebay.com/itm/227536217071 |
| 103.50 | | Dell OptiPlex 7060 SFF \| i5-8500 \| 8GB RAM \| 256GB NVMe \| LINUX \| READ | https://www.ebay.com/itm/236973998121 |
| 105.00 | | Dell OptiPlex 7070 SFF Desktop I5, 8GB RAM - NO HARD DRIVE | https://www.ebay.com/itm/227460483991 |
| 105.00 | | HP EliteDesk 800 G5 SFF Desktop i5 8500, 8GB RAM, 256GB SSD, Windows 11 Pro | https://www.ebay.com/itm/307187148873 |
| 105.00 | | Lenovo ThinkCentre M920s (250GB SSD, Intel i5-8500 3.0GHz, 8GB, Windows 11 Pro) | https://www.ebay.com/itm/128021390220 |
| 107.50 | | Dell Optiplex 7060 SFF Desktop Intel Core i5-8600 NO RAM/SSD/OS (tc incl. RAM top-up) | https://www.ebay.com/itm/800499422007 |
| 109.99 | | Dell OptiPlex 7060 SFF Desktop – Intel i5-8500 - 8GB RAM - 256GB M.2 - WIN 11 | https://www.ebay.com/itm/327293489616 |

## msg_db144c5ce190 — felix_i350_quad_nic (34 listings)

Deal lines: i350 quad low-profile <=$30 deal / $38 hard; i350-T2 leg <=$22/$28; HP NC365T <=$30/$38.

| tc $ | sup | title | url |
|---|---|---|---|
| 13.99 | YES | Intel I350-T4 G15234-350 Quad Port Gigabit Network Server Adapter 1Gb PCIe Card | https://www.ebay.com/itm/326689560367 |
| 18.00 | YES | HP NC365T PCIe Quad Port 1Gbps RJ-45 Gigabit Ethernet Network Card HSTNS-BN58 | https://www.ebay.com/itm/178207752656 |
| 18.99 | YES | HP NC365T Dual Port 1Gbps PCIe x4 RJ-45 Network Adapter Card 593717-001 | https://www.ebay.com/itm/137325865213 |
| 18.99 | YES | HP NC365T 4-Port Gigabit Network Adapter Full Brackets 593720-001 Intel I340-T4 | https://www.ebay.com/itm/198566799971 |
| 19.99 | YES | HP NC365T 593743-001 Quad Port Ethernet Server Adapter | https://www.ebay.com/itm/186399643182 |
| 20.00 | YES | Dell 8WWC9 Dual Port 1GBASE-T PCI-E Server Adapter [Low Profile] \| Intel I350-T2 | https://www.ebay.com/itm/158345607265 |
| 20.00 | YES | Genuine HP 593743-001 Quad Port Ethernet Server Adapter NC365T 593720-001 | https://www.ebay.com/itm/125524320100 |
| 23.99 | | Intel Ethernet server Adapter i350-T2 | https://www.ebay.com/itm/286813179034 |
| 23.99 | YES | HP NC365T 593743-001 593720-001 Gigabit Quad Port Ethernet Adapter High Profile | https://www.ebay.com/itm/178522519154 |
| 24.06 | YES | NC365T HP 593743-001 593720-001 Gigabit Quad Port Ethernet Adapter High Profile | https://www.ebay.com/itm/397847296992 |
| 24.99 | | HP Intel i350-T2 PCI-Express 2.1 x4 Gigabit Ethernet Card 854884-003 | https://www.ebay.com/itm/366672662125 |
| 24.99 | YES | HP 593743-001 593720-001 Quad Port Ethernet Server Adapter NC365T High | https://www.ebay.com/itm/324215236589 |
| 25.00 | YES | HP NC365T 4-Port Ethernet Server Adapter 593743-001 | https://www.ebay.com/itm/168675793338 |
| 25.99 | | Intel EGI2-US I350AM2 I350-T2 Chip Dual-port Gigabit PCI-E Network Card | https://www.ebay.com/itm/327386746821 |
| 26.95 | | Interface Card Dell 424RR Network Interface Card - i350-T2 - Dual-port - 1GB - | https://www.ebay.com/itm/407158949700 |
| 26.99 | | AddOn Intel I350T2-AO 1000Base TX Dual Port Low Profile PCI-E X4 Network Card | https://www.ebay.com/itm/227550910902 |
| 28.49 | YES | HP Quad Port Ethernet Server Adapter NC365T | https://www.ebay.com/itm/266316230162 |
| 28.95 | YES | HP NC365T 4-port Ethernet Adapter PCI Express x4 tested working | https://www.ebay.com/itm/335434913418 |
| 29.00 | YES | Dell I350-T4 Quad Port Gigabit Ethernet Adapter // Low Profile // 0T34F4 | https://www.ebay.com/itm/158357294277 |
| 29.00 | YES | HP NC365T 593743-001 593720-001 PCIe 4 Port Gigabit Ethernet Server Adapter | https://www.ebay.com/itm/386481060100 |
| 29.65 | YES | HP Intel I350-T4 1GB 4-port Ethernet Adapter 811544-001 | https://www.ebay.com/itm/278296268309 |
| 29.99 | YES | I350T4 Quad Port Ethernet Server Adapter unbranded | https://www.ebay.com/itm/178479656767 |
| 29.99 | YES | HP NC365T 593743-001 593720-001 PCIe 4 Port Gigabit Ethernet Server Adapter | https://www.ebay.com/itm/257479827172 |
| 29.99 | YES | Nice* HPE 593743-001 NC365T Quad Port RJ-45 High Profile Network Adapter | https://www.ebay.com/itm/266607838396 |
| 30.00 | YES | HP NC365T 4-Port 1Gb RJ-45 Ethernet Network Adapter Card PCIe HSTNS-BN58 | https://www.ebay.com/itm/198686035719 |
| 30.00 | YES | HP NC365T 4-Port Ethernet Server Adapter 593722-B21 | https://www.ebay.com/itm/205217155879 |
| 31.99 | | IBM Emulex FRU47C8210 Intel i350-T4 Quad Port 1GB Ethernet Network  Adapter | https://www.ebay.com/itm/257601269397 |
| 32.99 | | HP NC365T Quad Port 1Gbp/s Server Ethernet Adapter Card 593720-001 | https://www.ebay.com/itm/127102121889 |
| 33.00 | | INTEL Quad Port Ethernet Server Adapter I350-T4 74-10151-01 | https://www.ebay.com/itm/168287045195 |
| 34.95 | | HP NC365T Quad Port Gigabit Ethernet NIC Server Adapter 593743-001 593720-001 | https://www.ebay.com/itm/325983415677 |
| 34.99 | | PCIe x4 I350-T4 Quad-1G RJ45 Machine Vision NIC Chipset: Intel NHI350AM4 | https://www.ebay.com/itm/226920811911 |
| 34.99 | | HP 593743-001 NC365T 4 Port NIC Standard Profile 593743-001 FREE SHIPPING! | https://www.ebay.com/itm/186523267596 |
| 34.99 | | HP NC365T PCIe Quad Port Gigabit Ethernet Server Adapter card | https://www.ebay.com/itm/335282759128 |
| 35.00 | | HP NC365T 4-port Ethernet Server Adapter (TESTED) | https://www.ebay.com/itm/357451362435 |

## Notes / caveats
- 68 listings in the two bodies; lead_engineer said 69 qualifying listings were seeded into seen-state.
  68 arrived here; the one-listing discrepancy is unexplained.
- i350 genuineness: the target requires genuine Intel i350 silicon, but at least one "I350T4 Quad Port"
  ($29.99, ebay.com/itm/178479656767) is explicitly "unbranded", and "Machine Vision NIC Chipset:
  Intel NHI350AM4" ($34.99) does not establish genuine Intel silicon. Buyer beware on those two.
