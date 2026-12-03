# Kecho presence plan (P1–P6)

Origin: read-only investigation reported 2026-11-16 in the "Notification tiers design" thread.
Status as of 2026-11-16 22:55 CST. Nothing in P1–P3 has been built; network hard rule applies —
exact change + Gustavo's go before anything state-changing touches kecho or HA.

Context: Composite Tracker v4.2.0 already installed in HA. `aylons_composite` works
(Pixel GPS + Wi-Fi sensor). `hien_anh_composite` stale since 2026-11-15 08:22 — its only
input is her stale iPhone tracker, and `binary_sensor.hien_anh_iphone_wi_fi` was never added to it.
Key finding: a DHCP lease is NOT presence (Pixel held a lease all day while out);
`ip neigh` freshness is the signal. Her iPhone sits STALE even when home (iOS Wi-Fi sleep),
on a per-SSID private MAC that is stable in practice.

Layering decision (Gustavo, 2026-11-16 22:50): Apple TV HomeKit hub is the fastest/most
reliable path for Hiển Anh's iPhone home/away; kecho remains wanted as the generic,
device-wide LAN presence service with other uses. Both, not either/or.

## P1 — kecho exporter [NOT BUILT — awaiting Gustavo's go]
One new read-only exporter on kecho: Python stdlib script + systemd timer, every 60 s.
Reads the neighbor table, holds "home" for 5 min after last seen, publishes
home/not_home to HA's Mosquitto broker. Touches nothing about routing/DHCP/DNS,
installs no packages, restarts nothing. Alarms if a known phone appears under a new MAC.

## P2 — HA router trackers [NOT BUILT — depends on P1]
Two new MQTT device trackers in HA from the P1 feed, one per phone.

## P3 — Composite merge [NOT DONE — awaiting Gustavo's go]
Add the kecho trackers to both composites with `all_states: true` (without it a router
tracker can only vote "home", never "away"), AND add Hiển Anh's existing Wi-Fi binary
sensor to her composite (fixes her person entity even before kecho data flows).
Her MacBook is NEVER a composite input (machine activity ≠ her presence); diagnostic only.

## P4 — felix-notify gate [PARTIAL]
Done 2026-11-16: HOME_SSIDS set from observed strings (Leo_Den_MLO, Leo_Den,
Leo_Den_2.4GHz); gate evaluated home_wifi:true live.
Pending P1–P3: add kecho trackers + composite freshness as Alexa-gate clues.

## P5 — Deco integration cleanup [DONE 2026-11-16]
Deleted at Gustavo's approval after full inventory: all registry entities dead,
trackers 49→9, composites/persons intact, felix-notify healthy.

## P6 — Canonical reference [NOT DONE]
Write kecho into /home/aylons/projects/toam/reference/ on bruno-home —
it had zero kecho coverage as of the 2026-11-16 investigation.
