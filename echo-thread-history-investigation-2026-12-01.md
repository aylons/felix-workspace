# Echo / Thread history investigation — 2026-12-01

**Question:** Gustavo states the IKEA ALPSTUGA monitors worked via an Echo Thread
border router *before* the SONOFF MG21 OTBR dongle was added to Home Assistant.
This morning's check read only HA's *current* device registry and *current*
Thread dataset via the API — a source that structurally cannot show a prior
setup. This investigation dug the full history, actively looking for evidence
that matches Gustavo's account.

**Verdict up front: the records corroborate Gustavo.** An ALPSTUGA was a live
Home Assistant Matter device a full week before HA had any Thread
infrastructure of its own, and HA's Thread integration exists in the first
place because HA discovered an **Amazon** border router on the LAN in July.
The details, with proof separated from inference, are below.

All access was read-only: HA API/websocket list calls, plus reads of the Pi's
`/config/.storage` files and registry snapshots (via bruno-home → Pi SSH).
No HA config was changed, nothing was deleted.

---

## 1. Evidence of an Amazon/Echo Thread presence, and of the IKEA devices in HA before 2026-09-08

### 1a. HA's Thread integration was created by discovering an AMAZON border router (proof)

From `/config/.storage/core.config_entries` (Pi), the Thread config entry:

- Created **2026-07-23 15:08:37 CDT**, `source: "zeroconf"`
- `discovery_keys.zeroconf` = `_meshcop._udp.local.` /
  **`amazon #0000._meshcop._udp.local.`**

The Thread integration was set up because Home Assistant discovered a Thread
border router advertising the MeshCoP mDNS service — and the advertiser's
service name is **"amazon #0000"**, i.e. an Amazon Echo border router, on
2026-07-23. That is six weeks before the SONOFF MG21 / OTBR add-on existed
(OTBR config entry created 2026-09-08 00:36:37 CDT, source `hassio`).

So a non-HA Thread border router — an Amazon one — was present and
advertising on this LAN from at least July 23, 2026. This is stored,
timestamped proof, not inference.

### 1b. An ALPSTUGA lived in HA from 2026-09-01, as Matter node 2 (proof)

The current `/config/.storage/core.device_registry` still carries the
**deleted_devices** record that the API never shows:

- Device id `a6a336aea97e0a9721162e64c6a54fc8`
- Identifier: `matter / deviceid_0A2BF700F67DEA4D-0000000000000002-MatterNodeDevice`
  (Matter **node 2** on HA's fabric; the Leedarson bulb is node 1, the two
  current ALPSTUGAs are nodes 3 and 4)
- `name_by_user`: **"ALPSTUGA Blue"** — Gustavo had renamed it, i.e. it was in
  real use, in the Blue room
- **Created 2026-09-01 10:48:27 CDT**
- Deleted (modified) **2026-09-08 00:53:26 CDT**

The current `core.entity_registry` likewise keeps its **deleted_entities**:
a full ALPSTUGA entity set (~18 entities — temperature, humidity, CO₂, PM2.5,
air quality, display switch, identify button, firmware update, and the Thread
diagnostics sensors), every one created **2026-09-01 10:48:27 CDT** and
orphaned **2026-09-08 00:53:26 CDT**, under entity ids such as
`sensor.blue_alpstuga_blue_temperature`.

At 2026-09-01, Home Assistant had **no Thread dataset and no border router of
its own**: the only dataset HA has ever stored (`ha-thread-6451`, source
`otbr`) was created 2026-09-08 00:36:39 CDT, and the OTBR config entry two
seconds earlier. A Matter-over-Thread device commissioned onto HA's fabric on
Sept 1 could only exchange traffic with HA's Matter server through some other
border router on the LAN. The only border-router ecosystem HA has ever
detected on this network is the Amazon one from §1a (a sweep of every
registry snapshot found no DIRIGERA, HomePod, Apple TV, Nest Hub, or
SmartThings device — nothing else that could border-route Thread).

**Mechanism (how this works, and why this morning's check couldn't see it):**
in Matter, *fabric* membership and *Thread network* membership are separate
layers. The HA Companion app can commission a device onto HA's **fabric**
while handing it a Thread dataset held in the phone's credential store — the
Echo network's dataset — so the device joins the **Echo's Thread network**
and its packets are routed to the LAN by the Echo border router. HA's Thread
integration never stores that dataset (confirmed: `.storage/thread.datasets`
today contains exactly one dataset, the OTBR one), and when the device was
later re-commissioned onto HA's own network it received a **new node id and a
new device entry**, orphaning the old one into `deleted_devices` /
`deleted_entities` — which the standard API list calls used this morning do
not return. The current registry's silence about Sept 1–8 was a coverage
artifact, exactly as Gustavo described.

### 1c. Is there an Amazon-sourced dataset stored in HA?

No — and under the mechanism above, none is expected. Current
`.storage/thread.datasets` holds exactly one dataset:

- `ha-thread-6451`, source `otbr`, created 2026-09-08 00:36:39 CDT,
  preferred border agent = the OTBR add-on.

No archived/removed dataset is kept in that file (HA does not retain deleted
datasets there), and the full HA backups that might hold an older copy
(2026-07-30, 2026-08-14, 2026-08-16) are **SecureTar-encrypted** — their inner
archives cannot be read without the backup encryption key. So: no Amazon
dataset in HA's storage (fact), which is consistent with — not evidence
against — the Echo-network commissioning path (interpretation).

---

## 2. Are the current ALPSTUGA entries fresh creations of 2026-09-08?

**Yes — both of them (proof from `core.device_registry` created_at):**

| Entry | Node | Created (CDT) | Notes |
|---|---|---|---|
| Leedarson Smart RGBTW Bulb | 1 | 2026-07-31 14:23 | first Matter device |
| **"ALPSTUGA Blue" (DELETED)** | **2** | **2026-09-01 10:48** | deleted 2026-09-08 00:53 |
| ALPSTUGA (Blue room today) | 3 | 2026-09-08 01:00 | created 7 min after node 2 was deleted |
| ALPSTUGA (Kitchen today) | 4 | 2026-09-08 09:26 | |

The current Blue-room unit (node 3) was created at 01:00 CDT on Sept 8 —
17 minutes after the OTBR dataset appeared (00:36) and 7 minutes after the
node-2 entry was deleted (00:53). That sequence is precisely a
re-commissioning: old fabric/network identity removed, device re-added onto
HA's own Thread network with a fresh node id. (That node 3 is the *same
physical unit* as node 2 is an inference — ALPSTUGA registry entries carry no
serial number — but the Blue-room name/area continuity and the 7-minute gap
make it the natural reading. The Kitchen unit, node 4, first appears Sept 8
09:26 and has no earlier incarnation in any record.)

Registry snapshots preserved on the Pi (`core.device_registry` backups of
2026-07-31, 2026-08-03, 2026-08-15) contain **no IKEA device at all** — the
ALPSTUGA story in HA begins Sept 1, on the Echo-routed setup, not before.

---

## 3. What the registry history shows about the Echo fleet over time

Snapshots read: 2026-07-31, 2026-08-03, 2026-08-15 (Pi registry backups) and
current (registry file dated 2026-11-27), each including `deleted_devices`.

- The alexa_media fleet is **essentially frozen** across all four snapshots:
  the same 15 entries, all created 2026-07-25 02:03 CDT when the account
  (amazon-ha@aylons.com) was linked. Speakers: Echo Dot Gen4 (Leo room),
  Echo Dot Gen5 (Blue room), Echo Dot Clock Gen4 ×2 (Basement, Argonne),
  Echo Pop (Bathroom), Echo Show 5 Gen3 (Yellow room), Echo Show 8 Gen2 ×2
  (Kitchen, Living room) — plus Fire TV, a Fire tablet, 3 speaker groups,
  and 2 phone-app entries.
- The **only** fleet change in four months: the iOS Alexa-app entry was
  deleted 2026-08-24 07:43 CDT and a second Android app entry appeared the
  same minute (a phone/app change, not a speaker).
- **No full-size Echo (Echo Gen4, Echo Plus, Echo Studio, Echo Show 8 Gen3,
  etc.) appears in any snapshot — present or deleted.** So the registry
  history does *not* show a Thread-capable Echo being removed from HA;
  it shows that alexa_media **never saw one at all**. The border router
  behind the "amazon #0000" MeshCoP advertisement has never been in this
  integration's view — consistent with it living on a different Amazon
  account than the one linked to HA (the integration only enumerates its
  own account's devices). Which physical Echo is the border router remains
  unidentified by HA's records; Gustavo's statement that a full-size Echo
  exists in the house is not contradicted by anything here — this
  integration simply has never been able to see it.

---

## 4. What the records can and cannot see (honest limits)

**The records CAN see (and proved):**
- Everything ever commissioned to HA's own Matter fabric or registered by an
  HA integration — including removed items, because `.storage` registries
  retain `deleted_devices` / `deleted_entities` with full timestamps. The
  standard API list endpoints hide those; the storage files do not.
- That an Amazon border router advertised on this LAN on 2026-07-23
  (Thread entry discovery keys).
- Exact creation/deletion timestamps for every device and entity above.

**The records CANNOT see:**
- Devices that lived only on the Alexa side (Echo fabric / Alexa app) and
  were never commissioned to HA — they leave no trace in HA at all.
- The Echo Thread network's own parameters (name, channel, leader). The
  node-2 ALPSTUGA had a `thread_network_name` diagnostic entity, but the
  recorder no longer holds Sept 1–8 states (history queries for that window
  return empty — purged by retention).
- The contents of the full HA backups from Jul 30 / Aug 14 / Aug 16: all are
  SecureTar-encrypted and unreadable without the backup encryption key.
  (The Pi's registry `.bak` snapshots covered the same ground for devices.)
- The Matter server add-on's internal node store (inside its own container
  data / encrypted backup tar) was not read; the registries already answer
  the questions without it.
- Which specific Echo model is "amazon #0000". Amazon's generic service
  name doesn't carry a model, and that device is outside alexa_media's
  account view.

**Bottom line:** Gustavo's account is corroborated by HA's own stored
history. The IKEA monitor was in HA from 2026-09-01 on a fabric whose only
possible Thread path was the Amazon border router HA had discovered in
July; on 2026-09-08 it was deleted and re-created on HA's own OTBR network,
which is why a current-state check this morning showed a clean Sept-8-only
story. The earlier conclusion in the canonical reference ("no Echo Gustavo
owns has a Thread radio; the setup is unexplained") should be revised: the
fleet catalog is an alexa_media-account view, not a house inventory, and it
has never contained the border-routing Echo.

*Side observation (not investigated): the OTBR config entry currently
reports state `setup_retry` — "Unable to connect to the OTBR" — in the API.
Worth a separate look if Thread devices misbehave.*

---

### Sources used
- Pi `/config/.storage/core.device_registry` (current + .bak-20260731-150502,
  .premeross 2026-08-03, .20260815 migration backup), `core.entity_registry`
  (current + 2026-07-31 / 2026-08-03 backups), `core.config_entries`
  (current + 2026-07-31 backup), `thread.datasets` (current) — read via
  bruno-home as aylons, Pi root SSH, read-only.
- HA API (from bruno-home, ha-ops venv): config entries, device/entity
  registry lists, `thread/list_datasets`, recorder history probes for
  2026-09-01…09 (empty — retention).
- Canonical reference `/home/aylons/projects/toam/reference/home/alexa.org`
  (this morning's catalog + correction note).
- Working copies and dump scripts: bruno-home `/tmp/ha-deep-dump/`,
  `~/workspace/ha-deep-history.py`, `~/workspace/ha-analyze.py`,
  `~/workspace/ha-analyze2.py`, `~/workspace/ha-recorder-probe.py`.
