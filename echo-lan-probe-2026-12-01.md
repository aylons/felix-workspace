# Echo / Amazon device LAN probe — 2026-12-01

Read-only probing only. No config changes, no restarts, no DHCP/DNS changes on any host.
Vantages: kecho (router, 192.168.68.1, enp4s0) and saopaulo (Proxmox host, 192.168.68.10, vmbr0), both over tailnet SSH.
Times: ~10:44–10:50 CST, 2026-12-01.

## Headline answers

**(a) Is any `_meshcop._udp` advertiser present NOW? NO.**
Two independent mDNS probes (saopaulo, 30 s listen; kecho, 18 s listen, direct PTR query for
`_meshcop._udp.local`) returned **zero** MeshCoP packets. No device on the home LAN is currently
advertising as a Thread border router. In July 2026 HA discovered `amazon #0000._meshcop._udp.local.`
on this LAN; whatever that device was, it is not advertising MeshCoP today — it is off, unplugged,
on a segment multicast doesn't cross, or its Thread service is off.

**(b) Echos on the LAN now: SIX Amazon-OUI devices, all online, all running Matter servers.**
See Amazon table below. Only one carries a name (the .118 Echo Show). The other five have
hash-only mDNS hostnames and `*` DHCP hostnames, so network evidence alone cannot assign
rooms/serials to them.

**(c) Most likely "amazon #0000" candidate: NONE of the six, as they currently behave.**
None advertises MeshCoP, so none is acting as a TBR now. The full-size Echo Gustavo confirms
exists does **not** appear as a seventh Amazon device in leases, ARP, ping sweep, or mDNS.
Either it is currently off/unplugged, or one of the six *is* it with its Thread service off
(model is not determinable from network evidence — see gaps). The single physical check that
settles it: **a bottom-label photo of the full-size Echo (model + DSN)** — and, if it is off,
plugging it in and re-running the MeshCoP browse: a TBR-capable Echo will advertise
`amazon #XXXX._meshcop._udp.local.`

## LAN inventory summary

- kecho dnsmasq leases: **full file, 49 leases** (`wc -l /var/lib/misc/dnsmasq.leases` = 49; the earlier dump that showed one Echo was the same file — the other Echos lease with hostname `*`, so a hostname grep misses them).
- Ping/ARP sweep from saopaulo (`nmap -sn 192.168.68.0/24`): 36 hosts answered ICMP/ARP directly; kecho's neighbour table is richer (~55 IPv4 entries REACHABLE/STALE + many IPv6 neighbours), because several Wi-Fi clients answer ARP to the router but not ICMP to saopaulo.
- Distinct IPv4 devices identified across leases + neigh + sweep: ~65.
- Vendor resolution: nmap-mac-prefixes (on saopaulo) + api.macvendors.com for the OUIs missing from nmap's DB. All global OUIs resolved except `00:A5:69` (kecho's own LAN MAC at .1 — board vendor not in either DB; it is the router itself, not a client).
- Amazon-subsidiary OUIs (eero / Ring / Blink): **none found** anywhere in leases/ARP/mDNS. The cameras (.50, .78, .88, .122, .132) are Smart Innovation (Anker/Eufy) and Gaoshengda, not Ring/Blink.

### Notable non-Amazon devices (for orientation)

| IP | MAC | Vendor (source) | DHCP hostname / notes |
|---|---|---|---|
| 192.168.68.1 | 00:a5:69:88:37:c2 | unresolved (kecho itself) | router/DHCP |
| 192.168.68.10 | d8:bb:c1:d3:e6:2e | Micro-Star Intl (nmap) | saopaulo |
| 192.168.68.53 | e4:5f:01:c1:99:a4 | Raspberry Pi Trading | homeassistant |
| 192.168.68.81 | b4:8c:9d:fc:d0:0c | AzureWave | canon-printer (Canon MF650C via mDNS) |
| 192.168.68.87 | 00:16:78:15:a3:81 | Shenzhen Baoan Gaoke | pihole |
| 192.168.68.97 | f8:ce:72:12:e3:e7 | Wistron | uptown |
| 192.168.68.103 / .139 / .231 | 10:5a:95:3c:64:c6 / …64:ea / …31:a8 | **TP-Link Systems** (macvendors; not in nmap DB) | Deco BE63 mesh nodes (.139 lease name `deco-BE63`) |
| 192.168.68.105 / .170 | 40:ae:30:6c:51:11 / …51:52 | TP-Link | HS103 plugs |
| 192.168.68.109 | f8:51:28:d1:73:0b | SimpliSafe | SimpliSafe_Basestation |
| 192.168.68.110 / .216 | dc:06:75:c6:4e:40 / …30:04 | Espressif (macvendors) | Matter nodes (see below) |
| 192.168.68.114 | 18:b4:30:be:f0:10 | Nest Labs | lease name `09AB01AC09170D0D` |
| 192.168.68.115 | 98:fd:b4:9f:30:0f | Primax Electronics | Mac (mDNS `_device-info`: model=Mac14,9) |
| 192.168.68.122 / .78 / .88 / .132 | 10:2c:b1:… / 04:17:b6:… | Smart Innovation | Eufy cams (Indoorcam, cam-laundry, cam-kitchen) |
| 192.168.68.124 / .167 | 48:e1:e9:d9:42:65 / …4a:4d | Chengdu Meross | Meross garage etc. |
| 192.168.68.125 / .173 / .215 / .100 | 38:2c:e5:9a:… | **Tuya Smart** (macvendors) | lights (entrance/hall/pantry/kitchen-south) |
| 192.168.68.155 / .249 / .233 | 10:d5:61:… | Tuya Smart | Tuya Wi-Fi devices |
| 192.168.68.157 | 70:c9:32:d2:2e:05 | Dreame | dreame_vacuum_r2492b |
| 192.168.68.199 | fc:b9:7e:c6:b0:4b | GE Appliances | GEMODULEB04B |
| 192.168.68.203 | c0:f8:53:3b:6e:87 | **Tuya Smart** (macvendors) | * |
| 192.168.68.206 | 98:3d:ae:cf:0a:98 | Espressif (macvendors) | AiDot — Matter node, non-Amazon fabric |
| 192.168.68.222 | — (Amazon, below) | — | — |
| 192.168.68.228 | bc:24:11:28:5b:b5 | Proxmox | butanta (.20–.26 also Proxmox VMs/CTs) |
| 192.168.68.248 | 40:ca:63:b1:7d:c2 | Seongji Industry | refrigerator |
| 192.168.68.142 | b4:9d:fd:ca:a1:c1 | Shenzhen SDMC | stale neigh only, no ping reply — likely a TV/set-top box |
| 192.168.68.151 | 78:8a:86:cb:f5:45 | China Dragon Technology | stale neigh only, no ping reply |

Randomized (locally-administered) MACs, not vendor-resolvable by design: .250, .141, .74 (iphone),
.101, .113, .128, .165, .191 is Apple global (d4:68:aa), plus IPv6-only neighbours
(ca:a6:cf, ee:5b:54, 16:0d:43, c6:46:31, d6:9e:db, 06:dd:dd, c2:c7:0d, b6:2c:ee, 62:5d:ad — all
locally-administered) and dc:53:92 (Apple, global — an Apple device seen on IPv6 only).

## Amazon-device table (all evidence)

All six: OUI vendor **Amazon Technologies** (nmap-mac-prefixes), DHCP lease present on kecho,
ARP REACHABLE, **TCP 5541 open** (Matter operational server), and each advertises `_matter._tcp`
operational nodes on the **same Amazon fabric discriminator `5284C8DA5A293BB3`** (subtype
`_I5284C8DA5A293BB3`). SSDP M-SEARCH (`ssdp:all`): **zero responses from any of them** (UPnP 1900/udp
closed). No `_alexa._tcp` / `_amzn._tcp` advertisements exist on this LAN.

| IP | MAC | DHCP hostname | Open TCP | mDNS Matter node(s) (own) | mDNS host | Extra evidence |
|---|---|---|---|---|---|---|
| 192.168.68.118 | e8:4c:4a:9e:f9:6d | **echoshow-ac6db2bd449ca4a7** (DUID-style client-id) | 5541 | …-041F6E67CAD8FCA1 | 2B412073B89F.local | The only named Echo lease. DHCP hostname says Echo Show. |
| 192.168.68.140 | 08:91:a3:43:ce:ec | * | 5541, **8888** (tcpwrapped, no HTTP/HTTPS banner) | …-041F6E67A63BF001 | AF97C8F04272.local | |
| 192.168.68.143 | 28:73:f6:61:15:f9 | * | 5541 | …-041F6E67766D6A71 | 6FCFD313EECE.local | |
| 192.168.68.214 | 08:91:a3:f7:73:5a | * | 5541, **8888** (tcpwrapped) | …-041F6E675D4FED91 | 64EBBE8DF29B.local | Same OUI (08:91:a3) as .140 |
| 192.168.68.222 | b0:73:9c:9e:12:c3 | * | 5541, **8888** (tcpwrapped) | …-041F6E67B27DC851 | E426B3870FB5.local | |
| 192.168.68.236 | 90:f8:2e:ac:10:73 | * | 5541 | …-041F6E6775F22231 | BA4AD23BA936.local | Also advertises `SpotifyConnect (3)._spotify-connect._tcp` (port 4070, target `Android.local`) — Fire OS device; Echo speakers and Fire TV both fit, cannot separate on this evidence |

Additionally, five of the six (.140/.143/.214/.222/.236) also advertise a **shared** Matter
operational node `5284C8DA5A293BB3-04DA834C94AEEA31` (the .118 Show advertises the fabric subtype
but its own-node packet was the one captured) — consistent with a common Alexa-fabric node
(e.g. a shared/bridged Matter device or controller node), not a per-device discriminator.

Port detail: scans covered 80,443,554,5540,5541,7000,8008,8009,8080,8443,8888,9100,40387,
49152–49154. Apart from 5541 (all six) and 8888 (.140/.214/.222), everything else was
closed/filtered. `curl` to 8888 (http and https) returned nothing — it is not a web UI.

## MeshCoP results

- saopaulo probe (custom python mDNS, queries for `_meshcop._udp`, `_matter._tcp`, `_alexa._tcp`,
  `_amzn._tcp`, `_hap._tcp`, `_googlecast._tcp`, `_airplay._tcp`, `_hue._tcp`, `_sonos._tcp`,
  `_spotify-connect._tcp`, `_androidtvremote2._tcp`, `_companion-link._tcp`, `_ipp._tcp`,
  `_printer._tcp`, `_esphomelib._tcp`, `_home-assistant._tcp`, and `_services._dns-sd._udp`
  enumeration, 30 s listen): **no MeshCoP response of any kind.** Responders were the six Amazon
  Matter nodes above, plus .206 (AiDot, own fabric), .110 (Espressif, incl. an Amazon-fabric node
  `5284C8DA5A293BB3-06225B25CE62CA70` — a non-Echo device commissioned onto the Alexa fabric),
  Canon printer, Eufy IndoorCam (HomeKit `_hap`), a Mac (AirPlay/companion-link), butanta (KDE Connect).
- kecho confirmation probe (direct `_meshcop._udp.local` PTR query, 18 s): **0 MeshCoP packets.**
- Contrast: the HA Pi's own OTBR (SONOFF MG21) also did **not** show up as a MeshCoP advertiser in
  these multicast probes from saopaulo/kecho — yet HA's Thread entry exists. (The OTBR add-on
  advertises on the Pi's interfaces; the Amazon result is therefore "none heard from two wired
  vantages on the main LAN", which matches how HA discovered `amazon #0000` in July — same
  method, same LAN — but a device behind the Deco mesh in a mode that blocks multicast to the
  wired LAN would also be missed. See gaps.)

## Cross-match against the alexa_media catalog

Catalogued **home** speakers (7): Basement Dot Clock Gen4 `G6G1JJ13152604H4`, Blue Dot Gen5
`GK022H07250701DT`, Kitchen Show 8 Gen2 `G6G1GM10301501FP`, Living Room Show 8 Gen2
`G6G1GM10316602VH`, Yellow Show 5 Gen3 `G6G2380930920QXB`, Pink Dot Gen4 `GBG1B5031435099X`,
Bath Echo Pop `G0G2HP0330770NM1`. (Argonne Dot Clock Gen4 `G6G1JJ1114330BPM` is at Argonne — excluded.)

- **Matched (1, partial):** .118 — DHCP hostname `echoshow-…` proves it is *an* Echo Show; the
  catalog has two Show 8 Gen2 (Kitchen, Living Room). Network evidence cannot say which one,
  and its serial cannot be derived from the lease/mDNS data. The other Show is presumably one
  of the five unnamed devices.
- **Unmatched (5):** .140, .143, .214, .222, .236 — no serial, no room name obtainable from
  DHCP/ARP/mDNS/SSDP/ports. SSDP gave nothing; Echo local APIs require auth; mDNS names are hashes.
- **Arithmetic gap:** 7 catalogued home speakers vs 6 Amazon responders. At least one catalogued
  speaker is off/unplugged/not on this segment — **or** one of the six responders is a non-speaker
  Amazon device (the registry also lists a Toshiba Fire TV and a Fire tablet; .236's
  `Android.local`/Spotify Connect evidence is the best Fire-OS candidate, but Echo speakers run
  Fire OS too — labelled speculation, not a match).

## Candidate ranking for "amazon #0000" (the July 2026 Thread border router)

1. **A device not currently on the LAN at all** (off/unplugged/removed) — best fit for the total
   absence of MeshCoP + absence of a seventh Amazon MAC. This includes the possibility that the
   full-size Echo is simply off right now.
2. **One of .140 / .214 / .222** (the 8888-open subgroup) — only as a weak, labelled guess: this
   subgroup behaves slightly differently from the identified Show (.118) and from .143/.236.
   There is **no** evidence linking 8888 to Thread capability; do not treat this as identification.
3. **.118 / .143 / .236** — least likely within the six: .118 is a Show (catalog Shows are Gen2,
   no Thread); .143/.236 match the plain Dot/Pop profile (5541 only).

**Settling check (one photo):** bottom label of the full-size Echo — model number + DSN.
Full-size Echo Gen4 = Thread TBR; anything else, read the model against the TBR list
(Echo Gen4 full-size, Show 8 Gen3, Echo Hub, Echo Studio, Echo Plus Gen2, Dot Max 2025 / Dot 2026).
Second check if it is found off: plug it in, wait 2 minutes, re-run the MeshCoP browse — a live
TBR advertises `amazon #XXXX._meshcop._udp.local.`

## Honest gaps

- **No model/serial from the network for 5 of 6 Amazon devices.** Echo SSDP is closed, mDNS gives
  fabric/node hashes only, and the Alexa local API needs account auth. OUI → "Amazon" is the
  ceiling; every model statement above is labelled inference, not evidence.
- **avahi-browse / python-zeroconf not installed on saopaulo or kecho** — used a hand-rolled
  python mDNS querier instead (full record dump captured; it parsed PTR/SRV/TXT/A/AAAA).
  It cannot rule out a responder that only answers unicast or sits behind the Deco mesh with
  multicast filtering toward the wired LAN.
- **HA's own OTBR didn't appear in my MeshCoP probes either**, which caps how strongly "no
  MeshCoP heard" can be read for devices on other segments (e.g. behind Deco in router mode).
  On the main wired LAN segment, where HA made the July discovery, the negative is solid.
- Two stale neigh entries (.142 SDMC, .151 China Dragon) never answered ping — likely TV/set-top
  boxes seen via IPv6; not Amazon OUIs, not probed further.
- The shared Matter node `…-04DA834C94AEEA31` on five devices is unexplained beyond
  "common Alexa-fabric node"; it does not discriminate models.
- Devices that are powered off leave no trace in any of these tables — the probe is a snapshot
  of 2026-12-01 ~10:45 CST, not an inventory of what Gustavo owns.
