# Echo LAN probe #2 — follow-up investigation, 2026-12-01 (~10:52–11:05 CST)

Read-only throughout. No config changes, no restarts, no service starts on any host
(kecho, HA Pi, Deco, saopaulo — inspection only).

**Trigger:** Gustavo states he did NOT remove anything from the home network.
Probe 1 (echo-lan-probe-2026-12-01.md) concluded "no Thread Echo on the network;
full-size Echo probably off/removed". Per Gustavo's standing evidence rule, that
conclusion was re-tested actively, looking for evidence that MATCHES his account.

## VERDICT ON PROBE 1's HEADLINE: **RETRACTED**

"No Thread Echo is on the home network" is **false**. The Amazon Thread border
router **`amazon #0000` is live on the home LAN right now**, at
**192.168.68.222 (MAC b0:73:9c:9e:12:c3)** — one of the six Amazon devices probe 1
found and dismissed. Probe 1's MeshCoP negative was a **method artifact**,
demonstrated contemporaneously in this run (Task 1). The corollary "the full-size
Echo is probably off/unplugged/removed" is likewise retracted: Gustavo removed
nothing, and the device is on.

---

## Task 1 — Method validation: what HA itself can see NOW

### 1a. The decisive test — fresh zeroconf browse from inside HA core

Access path: bruno-home → (sudo -u aylons) SSH to the HA Pi's SSH add-on
(root@100.90.175.98, host shell) → `docker exec -i homeassistant python3 -`
(HA core container, host networking on the Pi's wired `end0`, 192.168.68.53).
A **fresh** `zeroconf.Zeroconf()` + `ServiceBrowser` (HA's own library, the same
stack that made the July discovery) browsed `_meshcop._udp`, `_matter._tcp`,
`_matterc._udp`, `_home-assistant._tcp` for 15 s. Result (repeated with a
MeshCoP-only browse, 10 s, identical — COUNT 1):

```
SVC _meshcop._udp.local. | amazon #0000._meshcop._udp.local. |
  server: linux.local., port: 49154
  addrs: ["192.168.68.222", "fdf3:986d:c51d:e8b1:b273:9cff:fe9e:12c3"]
  props: vn="amazon", mn="echo", nn="AMZN-Thread-ce63", tv="1.1.1", rv="1",
         id/xp/xa/sb/pt/at/omr = binary Thread TLVs (border-agent id, XPANID,
         channel/mesh-local data — present, not decoded here)
```

**Direct observation:** exactly ONE MeshCoP advertiser exists on the LAN now,
it is Amazon's (`vn=amazon`, `mn=echo`), its Thread network is named
**`AMZN-Thread-ce63`**, and it lives at **192.168.68.222** — MAC
b0:73:9c:9e:12:c3, the unnamed "+8888" Amazon device from probe 1. Its ULA
`fdf3:…:b273:9cff:fe9e:12c3` is the modified EUI-64 of that same MAC.
Corroboration from kecho's IPv6 neighbour table: `fe80::b273:9cff:fe9e:12c3
lladdr b0:73:9c:9e:12:c3` is flagged **`router`** — the device acts as a router
for its Thread network, as a border router should.

This is the same service name HA discovered on 2026-07-23
(`amazon #0000._meshcop._udp.local.` in the Thread entry's discovery keys).
Whether it is literally the same physical unit as in July cannot be proven from
the name alone (Amazon uses "#0000" generically), but it is the same advertiser
identity on the same LAN, on a device that is not in the alexa_media catalog —
exactly the profile of the July border router.

### 1b. Contemporaneous control: probe 1's method is blind to this advertiser

Within minutes of 1a, a hand-rolled one-shot PTR querier (probe 1's method) was
re-run from saopaulo (wired, 192.168.68.10), both address families, both query
classes (multicast-response and QU/unicast), 14 s listen each:

- IPv4: 8 mDNS packets received, **including a `_matter` packet from
  192.168.68.222 itself** — the segment, the device, and the querier all work.
  MeshCoP hits: **0**.
- IPv6 (ff02::fb via vmbr0): 9 packets, `_matter` from .222's link-local again.
  MeshCoP hits: **0**.

So the wired hand-rolled querier hears .222's Matter service but **never** its
MeshCoP service, while HA's zeroconf stack on the Pi hears MeshCoP reliably
(twice). The exact mechanism is **not established** (hypotheses, labelled:
the Echo's embedded responder may only answer the full query sequence /
repeated browsing a real zeroconf stack performs, may answer MeshCoP only
unsolicited/announced rather than to one-shot PTR queries, or may rate-limit
MeshCoP responses). What is established empirically: **probe 1's negative
MeshCoP result carried no evidential weight for this device class.** Its
"solid for the wired segment" framing is withdrawn.

### 1c. Does HA see its OWN OTBR advertising? No — because the OTBR add-on is DOWN

This resolves probe 1's internal contradiction differently than suspected:
HA's OTBR silence is genuine, not method blindness.

- `docker ps` on the Pi: **no OTBR container exists** among the 13 running
  containers (homeassistant, matter_server, mosquitto, zigbee2mqtt, …).
- `ha addons`: **OpenThread Border Router, slug `core_openthread_border_router`,
  state: `error`**, version 3.4.0, boot: auto, **watchdog: false**.
- HA API config entries (via ha-ops, bruno-home): Thread entry state `loaded`
  (source zeroconf); **OTBR entry state `setup_retry`, reason "Unable to
  connect to the OTBR"** — same side-flag the history investigation noted.
- OTBR add-on logs: otbr-agent ran ~14 days, then on **2026-11-24** evening
  logged repeated radio `ChannelAccessFailure` / `NoAck` transmit failures, and
  at **22:09:10 CST** `s6-svlisten: fatal: … unable to start service
  otbr-agent: command exited 1` → container stopped, and with the watchdog off
  it has stayed down since (2026-11-24 22:09 CST).
- `thread/list_datasets` (HA websocket) still returns exactly one dataset:
  `ha-thread-6451` (source otbr, channel 15, created 2026-09-08) — HA has
  never stored an Amazon dataset, as expected under the fabric≠network
  mechanism from the history investigation.

**Answers to Task 1's crisp questions:** HA's vantage sees (a) its own OTBR
advertising: **NO — the add-on is down (error since Nov 24)**; (b) an amazon
MeshCoP advertiser: **YES — `amazon #0000` at 192.168.68.222, Thread network
`AMZN-Thread-ce63`, captured in full above.**

(Side finding, not acted on — read-only mandate: HA currently has NO working
Thread border router of its own. Its Thread devices' current path is worth a
separate look; the Amazon TBR is on a different Thread network/dataset and is
not a drop-in replacement.)

---

## Task 2 — Deco BE63 topology: **AP / bridge mode** (strong inference from direct evidence)

Direct observations:

- kecho interfaces: `enp4s0` = LAN 192.168.68.1/24 (originates the ULA prefix
  fdf3:986d:c51d:e8b1::/64); `enp3s0` = **WAN, 192.168.68… no — 192.168.0.11/24,
  default via 192.168.0.1**. So the `192.168.0.1` seen earlier is kecho's
  **upstream ISP-side gateway**, not a Deco LAN. No Deco-side secondary subnet
  exists on kecho.
- All three Deco nodes hold kecho DHCP leases as ordinary clients
  (.103 / .139 / .231, TP-Link OUI 10:5A:95).
- **Every Wi-Fi client holds its own kecho lease under its own MAC** — all six
  Amazon devices (incl. .222), phones, lights, etc. — and appears individually
  in kecho's ARP and IPv6 neighbour tables.

Inference (labelled, but strong): if the Deco system were in router/NAT mode,
Wi-Fi clients would sit on a Deco-private subnet behind a Deco NAT address and
could not hold kecho leases or appear individually in kecho's neighbour
tables. They do, so **the Deco mesh bridges (AP mode)** and kecho is the sole
DHCP/DNS authority for Wi-Fi and wired alike. There is no hidden Deco NAT
subnet for missing speakers to hide behind.

- HA Pi attachment: **wired** — `end0` UP at 192.168.68.53/24, `wlan0` DOWN,
  gateway 192.168.68.1 via DHCP. (So the HA vantage in Task 1 is a wired
  host that nevertheless hears the Wi-Fi Echo's MeshCoP via the real zeroconf
  stack — further evidence the probe-1 blindness was the querier, not the
  segment.)

---

## Task 3 — The missing speakers: count reconciled as far as the network allows

Census from all vantages in this run (HA-core mDNS enumeration of **all**
Matter fabrics/nodes, kecho leases/ARP v4+v6, saopaulo ARP, probe 1's sweep):

Matter operational nodes on the LAN exist only on: .53 (HA's own server node),
.110 (Espressif — Amazon-fabric node + own fabric), .206 (AiDot — own fabrics),
and the six known Amazon IPs. **No Amazon-fabric node sits on any unknown IP.**
IPv6 neighbours with Amazon EUI-64s map exactly to .118 / .140 / .143 / .214 /
.222. No seventh Amazon MAC/IPv4/IPv6 presence exists by any method tried.

Revised accounting of the six responders:

| IP | MAC | Identity after probe 2 |
|---|---|---|
| .118 | e8:4c:4a:9e:f9:6d | Echo Show (DHCP name) — one of Kitchen/Living Show 8 Gen2 (catalogued) |
| .140 | 08:91:a3:43:ce:ec | Amazon, Matter + 8888; also hosts the shared Alexa-fabric node …04DA834C94AEEA31 |
| .143 | 28:73:f6:61:15:f9 | Amazon, Matter only |
| .214 | 08:91:a3:f7:73:5a | Amazon, Matter + 8888 |
| **.222** | **b0:73:9c:9e:12:c3** | **The Thread border router Echo (`amazon #0000`, AMZN-Thread-ce63) — NOT in the alexa_media catalog** |
| .236 | 90:f8:2e:ac:10:73 | Fire OS (Spotify Connect) — Echo speaker or Toshiba Fire TV (registry non-speaker); inseparable |

So: expected speakers = 7 catalogued + ≥2 uncatalogued (full-size Echo +
additional Show(s)) = ≥9. Found = 6 Amazon responders, of which .222 is one of
the uncatalogued units and .236 may be a TV. That leaves **2–3 catalogued
speakers with no network presence at probe time**, and the additional
uncatalogued Show(s) likewise unseen.

Where they are **not**: not behind Deco NAT (Task 2 — no such subnet), not on
IPv6 only (v6 tables checked, EUI-64s all accounted), not holding leases under
another OUI in the 49-line lease file (probe 1 resolved every OUI), not
advertising Matter on any other IP (this run's full enumeration).

What the network **cannot** distinguish (stated plainly, per instructions):
a speaker that is powered off at the wall, unplugged from power, or has its
Wi-Fi off leaves exactly the same trace as one that is absent — none. Gustavo
states he removed nothing; nothing in this run contradicts that, and "off"
would itself need evidence the network cannot supply. The honest status of the
2–3 unseen catalogued speakers is **unaccounted-for by network evidence**, not
"removed" and not proven "off". (One mundane possibility, labelled speculation:
units in rooms currently unused may simply be unplugged from power by anyone
in the household at any point — the network cannot date or attribute that.)

---

## Task 4 — Candidate answer

**The Thread-capable Echo is identified network-side:**

- **IP / MAC:** 192.168.68.222 / b0:73:9c:9e:12:c3 (Amazon OUI)
- **MeshCoP identity:** `amazon #0000._meshcop._udp.local.`, server
  `linux.local`, port 49154, Thread network **`AMZN-Thread-ce63`**, Thread
  version 1.1.1, vendor amazon / model echo (TXT `vn`/`mn`)
- **Also:** Matter operational node `5284C8DA5A293BB3-041F6E67B27DC851` on the
  Amazon fabric, TCP 5541 + 8888 open, mDNS host `E426B3870FB5.local`,
  flagged `router` in kecho's IPv6 neighbour table
- **Catalog status:** absent from alexa_media (all snapshots, per the history
  investigation) — consistent with it living on a different Amazon account,
  which is why the registry-based catalog never contained it

**Model (inference, labelled):** it is a Thread-border-router Echo model
(full-size Echo Gen4 / Show 8 Gen3 / Echo Hub / Echo Studio / Echo Plus Gen2 /
Dot Max 2025 / Dot 2026 class). Of the uncatalogued units Gustavo confirms are
in the house, the **full-size Echo** is the standing candidate; if that unit is
the spherical Gen4, it is this device. Network evidence cannot yield its
serial or room.

**The one remaining physical confirmation** (no longer the primary
identification — that is done): while someone watches the MeshCoP browse,
unplug the full-size Echo for ~30 s; if `amazon #0000` disappears and returns
on replug, the unit is settled beyond argument. Equivalent desk check: the
Alexa app on the *other* Amazon account (not amazon-ha@aylons.com) should list
this device with model + serial + IP.

**What is still missing and why:** only the room/serial binding above. Every
network route has now been tried (leases, ARP v4/v6, ping sweep, SSDP, port
scans, hand-rolled mDNS from two wired hosts, full zeroconf from the HA host,
HA API/storage). Echo local interfaces expose no serial/room data without
account auth — that last binding is inherently a physical/account-side check,
not a network one.

---

## Evidence index (raw excerpts in session logs)

- HA-core zeroconf browse #1 (15 s, 29 services): MeshCoP record as quoted in
  1a; Matter nodes enumerated for Task 3 (fabrics 0A2BF700… on .53/.110/.206,
  5284C8DA… Amazon fabric on the six IPs only, 54D67F…/BDACC6… on .110/.206).
- HA-core MeshCoP-only browse #2 (10 s): identical record, COUNT 1.
- Saopaulo hand-rolled re-tests: v4 TOTAL 8 packets / matter-from-.222 1 /
  MeshCoP 0; v6 TOTAL 9 / matter-from-.222 1 / MeshCoP 0.
- Pi host: `docker ps` (13 containers, no OTBR), `ha addons` (OTBR slug
  core_openthread_border_router, state error, watchdog false), OTBR logs
  (2026-11-24 22:09:10 CST fatal otbr-agent start failure; preceding radio
  ChannelAccessFailure/NoAck warnings), `ip -br addr` (end0 wired .53,
  wlan0 DOWN).
- HA API via ha-ops (bruno-home): config entries — thread loaded (zeroconf),
  otbr setup_retry "Unable to connect to the OTBR"; thread/list_datasets —
  single dataset ha-thread-6451.
- kecho: `ip -br addr` / `ip route` (enp3s0 WAN 192.168.0.11 via 192.168.0.1;
  enp4s0 LAN .1), `ip -6 neigh` (fe80::b273:9cff:fe9e:12c3 lladdr
  b0:73:9c:9e:12:c3, flag `router`).
