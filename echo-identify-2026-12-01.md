# Identifying the .222 Thread Echo — model, room, account — 2026-12-01

Read-only throughout (no config changes, no restarts, no credential use beyond the
sanctioned HA/Gmail read paths). Target: 192.168.68.222 / b0:73:9c:9e:12:c3 /
MeshCoP `amazon #0000` / Thread net `AMZN-Thread-ce63`.
Prior reports: echo-lan-probe-2026-12-01.md, echo-lan-probe2-2026-12-01.md.
Labels: **[OBS]** direct observation · **[INF]** inference · **[GT]** Gustavo ground truth.

---

## 1. MODEL VERDICT — **Amazon Echo (4th Gen)** [INF, high confidence]

Not "identified" by a serial readout (none is obtainable network-side), but the
evidence chain converges on one model from three independent directions:

1. **Thread version discriminator [OBS + Amazon's published list].** .222's
   MeshCoP TXT (fresh capture this run, from inside the HA container) carries
   `tv=1.1.1`. Amazon's own Thread page (checked via secondary summaries of
   developer.amazon.com, Oct 2026 version) lists **the Echo (4th Gen) as the
   ONLY Echo border router on Thread 1.1**; every other TBR Echo — Echo Plus
   (2nd Gen), Echo Studio, Echo Show 8 (3rd Gen), Echo Show 10 (3rd Gen),
   Echo Hub, Echo Dot Max (2025), Show 15/21 — is Thread **1.3**. A 1.1.1
   advertiser is therefore an Echo (4th Gen), on the assumption (stated) that
   `tv` reports the border router's Thread stack version.
2. **Purchase record [OBS].** Both spouses' DSAR Order Histories (Nov 2026
   extracts) contain **exactly one** Thread-TBR-class Echo purchase:
   **Echo (4th Gen) | "With premium sound, smart home hub, and Alexa" |
   Glacier White | ASIN B07XKF75B8 | Hiển Anh's account | 2021-11-27
   (Black Friday) | order 114-5673954-9574632**, shipped to 915 S Lytle St,
   Chicago (the pre-Uptown home). No Echo Plus (2nd Gen), Echo Studio,
   Echo Show 8 (3rd Gen), Echo Hub, or Dot Max purchase exists in either
   DSAR. No itemised return of this unit exists (the order's Jan–Mar 2022
   refunds are small-item/late-shipment amounts, none itemised to the Echo;
   and a TBR Echo of this class is demonstrably on the network today).
   Other full-size Echo purchases in the DSARs are all pre-Thread models:
   Echo (1st Gen, 2017), two Echo (2nd Gen, 2018), Echo Plus (**1st** Gen,
   2017 — Zigbee hub, **no Thread**). None can be .222.
3. **Elimination by ground truth [GT].** The house has exactly three Echo
   Shows, all catalogued (Kitchen + Living Show 8 Gen2, Show 5 Gen3) →
   .222 is a non-Show speaker. Gustavo is confident the fleet is fully
   covered by the two DSARs → .222 must be a DSAR-purchased unit → the only
   candidate is the Echo (4th Gen).

**Serial: NOT established — and the one candidate serial is contested.**
The DSAR records the Echo (4th Gen) order line's serial as
`GBG1B5031435099X` — the **same serial HA's registry assigns to the Pink/Leo
Room Echo, modelled there as "Echo Dot (Gen4)"**. Two readings:
- **(R1, favoured)** The DSAR serial attribution for that Black Friday
  multi-device order is simply wrong (DSAR "Item Serial Number" is
  fulfillment-system FSN data; the same order batch contained a Dot Clock
  and Echo accessories). Then .222 is the Echo (4th Gen) and its true DSN is
  unknown network-side. Supporting colour: among all family DSAR serials,
  `GBG1B5…` is a prefix family unlike every Dot (G6G1JJ/G6G1EU/G6G1EV/
  GK022H/G6G22H/G6G22M), Show (G6G1GM/G6G238) and Pop (G0G2HP) serial —
  but no public Amazon prefix table could be found to convert that into
  proof.
- **(R2, disfavoured)** The DSAR serial is right and HA/alexa_media
  mislabels the Pink unit's model. Then the Pink-room unit would itself be
  the Echo (4th Gen) — but it has **never advertised MeshCoP** (probe 2
  heard exactly one advertiser: .222), and .222 would be a second TBR Echo
  with **no purchase record anywhere**, contradicting [GT]. R2 requires two
  anomalies; R1 requires one known-flaky data field. R1 stands.

## 2. ROOM VERDICT — **best guess: Living Room** [INF, moderate-low confidence]

Ranked:
1. **Living Room.** Two converging soft signals: (a) [GT] Gustavo's own
   model of the room is "the big Show AND possibly a separate Echo" — the
   living room is the one room where he independently places a second,
   non-Show Echo. (b) The Living Room Show's HA device name is
   **"LIVING ROOM ECHO"** — while the other Shows are named "Kitchen show"
   and "Yellow show". The living-room Alexa slot is named for an *Echo*,
   consistent with a full-size Echo being (or having been) the room's
   device of record alongside the Show.
2. **Upstairs hall.** No catalogued Echo; a central upstairs TBR placement
   is plausible a priori. No positive evidence — pure elimination residue.
3. **Pink/Leo room.** Only under the disfavoured R2 serial reading above;
   retained for completeness, not credited.

Elimination basis (name-mapping vs physical, post-swap 2026-11-30 [GT]):
Basement = Dot Clock G4 · Kitchen = Show 8 G2 · Living = Show 8 G2 ·
Bath = Echo Pop · **Blue room physically holds the Show 5 G3 (named
"Yellow", G6G2380930920QXB)** · **Yellow room physically holds the Dot G5
(named "Blue", GK022H07250701DT)** — the 2026-11-30 physical swap moved the
units, not the names · Pink/Leo = Dot G4 (named). Every enumerated room
except Living Room and the upstairs hall is singly and fully accounted for.

Not obtainable: Deco node attachment for b0:73:9c:9e:12:c3. All three Deco
nodes (.103/.139/.231) serve their web UI (HTTP/HTTPS 200) but the client
list sits behind the TP-Link account login — an auth wall, stopped at, per
instructions. **One-tap settler: Deco app → Devices → the client with MAC
b0:73:9c:9e:12:c3 → shows its connected node (a room name) + RSSI.**

## 3. ACCOUNT VERDICT — **SAME account: Hiển Anh's. The "different account" line in probe 2 / the history investigation is CORRECTED.** [OBS]

- HA's alexa_media has **exactly one** config entry: title
  "amazon-ha@aylons.com - amazon.com", email **amazon-ha@aylons.com**,
  marketplace amazon.com, not disabled; `include_devices` and
  `exclude_devices` are both **empty** (no config filtering). Its cookie
  file on the Pi is `alexa_media.amazon-ha@aylons.com.cookies`.
- Amazon's own mail proves whose account that is: a **sign-in alert for
  Hien-Anh Nguyen's account** ("Quelqu'un s'est connecté à votre compte",
  French locale, Firefox/Linux, Illinois — the Oct 2026 clean-Firefox
  sign-in) was sent **TO amazon-ha@aylons.com** (2026-10-13), and the
  **Spotify skill-link notice for her account** ("Hello, Hien-Anh Nguyen")
  likewise **TO amazon-ha@aylons.com** (2026-10-15). Amazon sends account
  alerts to the account's email: **amazon-ha@aylons.com is (an address of)
  Hiển Anh's Amazon account** — the pre-migration email identity of the same
  account whose current address is hienanh@aylons.com [GT: all Echos are
  registered on her account; her email was migrated at some point].
- Therefore .222's absence from alexa_media is **not** a different-account
  effect. Best-supported mechanism [INF, not backend-provable from here]:
  a **registration-era / migration split** — the unit was registered in
  Nov 2021, under the account's earlier email/marketplace state (French-
  locale account, Lytle St era), and pre-migration registrations never
  surfaced in alexa_media's amazon.com view, while post-migration
  registrations did — matching Gustavo's observation that devices only
  started showing up in HA after the migration. Alternatives that cannot be
  separated with available data: per-device marketplace pinning
  (amazon.fr/.com.br shard of the same account), Household-profile
  ownership quirks. What is excluded by evidence: include/exclude filtering
  (empty), a second alexa_media entry (none), a second account (refuted
  above).
- Email avenue coverage, honestly: both of Gustavo's Gmail accounts were
  searched with explicit `--account` (aylons@gmail.com
  95e329afb1294a1e99dfdd85c39225dc; gustavo@aylons.com.br
  67231a9b8bbf4029a958e29e762ed1bd), EN/FR/PT terms, all-time. **No
  Echo/Alexa device-setup, device-sign-in, or "device is ready" mail was
  found** in either. aylons@gmail.com holds no Echo mail from 2021–22 at
  all (her account mail then went to her pre-migration address). Her own
  current mailbox (hienanh@aylons.com) was **not** searched — no access.
  The two Oct 2026 account alerts above are the email evidence that exists.
- DSAR gap, plainly: **neither DSAR as processed contains a
  device-registration dataset** (the Nov 2026 extracts are orders/returns/
  invoices only — 44 files, enumerated). The Order History serial fields
  are the only device inventory the DSARs provide, and §1 shows their
  limits. A fresh "Your Devices" export from her account would be the
  decisive inventory (see §6).

## 4. HA entity archaeology (avenue 1) — "Living Room Echo" is the Show [OBS]

Live device-registry pull (ha-ops, bruno-home, 2026-12-01):
`media_player.living_room_living_room_echo` → device "LIVING ROOM ECHO",
**model Echo Show 8 (Gen2), serial G6G1GM10316602VH**, area Living Room.
It is the catalogued Living Room Show under a loose name — **not** .222.
Full registry enumeration (16 alexa_media devices): the 8 catalogued units
+ Fire TV (Toshiba, G9B18S00116401J5, Basement) + Hiển Anh's Fire tablet
(GCC1XE0323120BWA) + 2 phone "This Device" entries + 3 speaker groups
(Everywhere / First floor / Upstairs). Entity-registry sweep (124
alexa_media entities): the only non-catalog ones are those groups, the
phones, and Alexa-controlled **lights** (blue_north/south, leo, cama,
bathroom_1/2, stairs_top). **No uncatalogued Echo speaker exists in HA in
any form.** The Nov 23 announcement memory is fully explained: "living
room Echo" = the Show.

## 5. Fingerprint of .222 vs siblings (avenue 3) [OBS]

- **Full 65,535-port scans** (.222, .140, .214 completed; saopaulo):
  **identical 7-port profile on all three** — 1080, 4070, 5541, 8888,
  55442, 55443, 55445. Probe 1's "8888 subgroup" was an artifact of its
  limited port list; port sets do **not** discriminate models among the
  six. (.118/.143/.236 not full-scanned; their tested subsets match.)
- **55443 = Echo local HTTPS** ("Whalexa" stack): self-signed cert
  `O=WHALEXA, OU=0x5f0299c6, CN=192.168.68.61`, ECDSA P-256, CA:TRUE,
  minted 2026-10-29, 90-day validity. CN is the device's IP *at mint time*
  (.61 — .222 has DHCP-churned since). The OU value is per-device random
  (a Shodan-indexed Echo shows the same WHALEXA pattern with a different
  OU) — **no serial/model is embedded**. 1080 answers as SOCKS5
  (no-auth, connection fails — restricted local proxy); 4070 = Spotify
  Connect (mDNS-confirmed, CPath=/spotifyConnect); 5541 = Matter;
  8888 stays **tcpwrapped/unidentified** — no banner, no HTTP/HTTPS
  response, no public documentation found tying 8888 to a named Echo
  service. It is present on every fully-scanned sibling, so it is a
  fleet-common service, not a TBR marker.
- **Full mDNS for .222** (from inside the HA container): exactly four
  services — MeshCoP, Spotify Connect, and two Matter nodes
  (…-041F6E67B27DC851 own + …-04DA834C94AEEA31 shared Alexa-fabric node).
  No AirPlay/RAOP/_alexa/_amzn services (none exist on this LAN at all).
- **MeshCoP TXT, fully decoded** (hex → values): vn=`amazon`, mn=`echo`,
  nn=`AMZN-Thread-ce63`, tv=`1.1.1`, rv=`1`, id (border-agent ID)=
  `406566a10159ecf9c18dc400a4842d69`, xp (XPANID)=`f3986dc51dd7e8b1`,
  xa (ext. address)=`124c17ad749f1852`, sb (steering data)=`00000e31`,
  pt (partition ID)=`6cdd4ecf`, at (active timestamp)=
  `0000000069f6554a`, omr=`40fd4efffcfa3c0001`. **No channel field exists
  in MeshCoP TXT** — the avenue's channel expectation is not something the
  protocol advertises. The `at` low-32 bits read as Unix time give
  **2026-05-02** [INF, byte-layout caveat] — consistent with the
  AMZN-Thread dataset having been (re)authored in spring 2026, before
  HA's 2026-07-23 discovery; soft colour only.
- **Hostname derivation: tested, negative.** E426B3870FB5 (.222) and the
  five siblings' 12-hex mDNS hostnames were tested against md5/sha1/
  sha256/crc32 of the MAC in all common encodings (raw bytes, colon/no-
  colon, upper/lower, reversed) — **no match for any device**. No public
  documentation of the derivation was found. The hostname yields nothing
  further; MAC→model block correlation for b0:73:9c likewise has **no
  public source** (OUI resolves to Amazon Technologies only).

## 6. What would settle each question in one step

- **Model + serial + room, all at once:** bottom-label photo of the
  spherical Echo (model no. + DSN), exactly like the Argonne unit's
  photos. Or: Alexa app / alexa.amazon.com signed in as **Hiển Anh's
  account** → Devices — if the migration-split mechanism is right, the
  unit may appear there even though alexa_media never surfaces it; its
  listing would give name (=room), model and serial together.
- **Room alone:** Deco app → client b0:73:9c:9e:12:c3 → attached node name
  (one tap, no network work). Or the probe-2 unplug test while watching
  the MeshCoP browse (also nails model↔unit binding).
- **Account mechanism:** a "Your Devices" / device-registration export
  from her Amazon account (the dataset missing from the Nov DSARs) —
  would list .222's true serial, model name, registration date and
  marketplace shard, settling §1's R1/R2 and §3's mechanism together.

## 7. Premise-correction flags (where earlier wording propagated)

- **"Full-size Echo"** appears as established fact in probe 2 (§Task 4:
  "the full-size Echo is the standing candidate") and in the Dec 1 catalog
  notes/memory framing. Per Gustavo (2026-12-01 11:42) that premise is
  **downgraded to unverified** — he overestimated the unit's size. This
  report's model verdict does **not** rest on it: it rests on tv=1.1.1 +
  the DSAR purchase + Show elimination. (The Echo (4th Gen) happens to be
  the spherical larger unit, but the identification would stand even if
  the remembered size is wrong, because no smaller/older TBR model fits
  the Thread-1.1 + purchase-record constraints: Plus 2nd Gen and Studio
  are Thread 1.3 and were never purchased; Echo (3rd Gen) has no Thread
  at all and was never purchased.)
- **"Different Amazon account"** (probe 2 §Task 4, history investigation):
  **corrected by §3** — same account (Hiển Anh's), pre-migration email
  identity, migration-split visibility.
- **Probe 1's "8888 subgroup" candidate ranking**: superseded by §5 —
  the full port profile is fleet-common.
