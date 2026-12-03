# bruno-lhc-exit is down — diagnosis: Headscale ACL now rejects exit-node traffic from `aylons-lhc`

**Date of tests:** 2026-11-09 23:00–23:06 CST (2026-11-10 05:00–05:06 UTC)
**Reporter:** Gustavo Bruno (tailnet user `aylons@gmail.com`), tests run from his VPS `bruno-home` / `bruno-vps`
**Request:** please check / restore, in the Headscale policy at `headscale.lhc.net.br`, whatever grant previously allowed node **`aylons-lhc`** to use node **`homeassistant` (node 19)** as its exit node (internet egress `0.0.0.0/0`, `::/0`).

---

## TL;DR

The tunnels are all up. The exit node is online and reachable. What fails is the **data plane for internet destinations**: the `tailscaled` daemon for `aylons-lhc` drops every such connection itself and logs, verbatim, **`rejected due to acl`**. That decision comes from the packet filter in the netmap served by Headscale — i.e. from the current ACL policy on the LHC side. This started being a problem after the recent ACL change on the hackerspace side; the same path previously carried production traffic (see §6).

No configuration on our side was changed: both stitching daemons have been running untouched since 2026-11-07 19:41 UTC, and every leg of the path that does not depend on the LHC ACL was re-verified working during the same test window (§4–§5).

---

## 1. How this exit node is built (so the test results make sense)

`bruno-lhc-exit` is **not** a physical machine at the hackerspace. It is a stitching point that lives in a dedicated network namespace (`lhc-room`) on Gustavo's VPS (Oracle Cloud, Chicago — host public egress `207.211.188.207`). Inside that namespace, **two** `tailscaled` daemons (both Tailscale 1.104.5) sit back to back:

| Daemon | Tailnet | Node name | Tailnet IP | Role |
|---|---|---|---|---|
| `tailscaled-ns-personal` (`ts-pers`, port 41644) | Gustavo's personal tailnet (Tailscale SaaS, `controlplane.tailscale.com`) | `bruno-lhc-exit` | `100.127.241.47` | Advertises `0.0.0.0/0`, `::/0` — the exit node Gustavo's devices select |
| `tailscaled-ns-lhc` (`ts-lhc`, port 41643) | **LHC tailnet (Headscale, `https://headscale.lhc.net.br`)** | `aylons-lhc` | `100.121.238.22` | Its own exit node is set to LHC node **19** (below) |

Traffic flow for a client that selects `bruno-lhc-exit`:

```
client ──WireGuard (personal tailnet)──▶ bruno-lhc-exit (ts-pers, 100.127.241.47)
        ──iptables FORWARD ts-pers→ts-lhc + MASQUERADE (src becomes 100.121.238.22)──▶
        aylons-lhc (ts-lhc, 100.121.238.22)
        ──WireGuard (LHC tailnet, exit-node route)──▶ homeassistant (100.122.172.160)
        ──▶ internet, egressing on its WAN 201.43.217.4 (Telefônica/Vivo DSL, Campinas, SP, BR)
```

LHC-side identities involved:

- Node under test: **`aylons-lhc`**, Headscale **node ID 92**, `100.121.238.22`, owner user `aylons` (user ID 15, `aylons@gmail.com`)
- Selected exit node: **`homeassistant`**, Headscale **node ID 19**, `100.122.172.160`, exit-node status in `aylons-lhc`'s netmap: `Online: true`, `AllowedIPs` include `0.0.0.0/0` and `::/0`
- `aylons-lhc` prefs (unchanged on our side): `ExitNodeID: "19"`, `ExitNodeAllowLANAccess: true`

## 2. Control tests — unrelated paths all work (same window, same client harness)

Test client: `felix-browser-exit` (`100.90.221.5`), a container-scoped Tailscale node on the same VPS whose only job is selecting exit nodes; the VPS host itself is never reconfigured.

| Test | Result |
|---|---|
| No exit node (direct) | Egress `207.211.188.207` (Oracle, Chicago) ✅ |
| Exit via personal-tailnet `homeassistant` (`100.90.175.98`, Chicago home) | Egress `207.181.230.37` (that home's WAN) ✅ — proves the client, the personal tailnet, and the whole "select an exit node and egress" mechanism work |
| VPS host baseline `https://ipinfo.io` | `207.211.188.207`, Chicago, AS31898 Oracle ✅ |

## 3. What still works on the LHC leg

| Test | Result |
|---|---|
| `aylons-lhc` ↔ Headscale control plane | Connected, netmap current, health `[]` (no warnings) ✅ |
| `tailscale ping` from `aylons-lhc` to exit node `homeassistant` (100.122.172.160) | `pong … via 201.43.217.4:46084 in 152 ms` — **direct** WireGuard path (not DERP relay) ✅ |
| Raw ICMP ping from `lhc-room` to `100.122.172.160` | 3/3 replies, ~152 ms ✅ |
| `tailscale ping` to another LHC peer (`dns`, 100.64.232.30) | `pong … in 151 ms` ✅ |
| HTTP from `lhc-room` to the exit node's own service `http://100.122.172.160:8123/` | **HTTP 200** ✅ (peer-IP traffic to that node, on that port, is allowed) |
| Personal side: client → `bruno-lhc-exit` | Raw ping 0.6 ms, `tailscale ping` 1 ms ✅ |
| Personal tailnet approval of `bruno-lhc-exit` | Still an approved exit-node option, `AllowedIPs` = `100.127.241.47/32, 0.0.0.0/0, ::/0` ✅ |

## 4. What fails — exit (internet) traffic, 100%

All from inside `lhc-room` (i.e. from `aylons-lhc` itself, using its selected exit node), 2026-11-10 ~05:00 UTC:

| Test | Result |
|---|---|
| `ping 1.1.1.1` / `ping 8.8.8.8` | 3 sent, **0 received, 100% loss** ❌ |
| `curl https://1.1.1.1/` (no DNS involved) | **Connection timed out** after 12 s ❌ |
| DNS `@1.1.1.1`, `@100.64.232.30` (LHC `dns` node) | Timed out, no servers reached ❌ |
| `traceroute -n 1.1.1.1` | All hops `* * *` ❌ |
| Any DNS-dependent request (ipinfo.io, icanhazip.com, ifconfig.me) | Could not resolve — expected knock-on effect of the above ❌ |

End-to-end, from a real client selecting `bruno-lhc-exit` (2026-11-10 05:03–05:05 UTC):

| Test | Result |
|---|---|
| `ping 100.127.241.47` (the exit node itself) | 3/3, 0.6 ms ✅ |
| `ping 1.1.1.1` via `bruno-lhc-exit` | **100% loss** ❌ |
| `https://ifconfig.me/ip` via `bruno-lhc-exit` | **Timed out** (12 s) — never returns any IP, Brazilian or otherwise ❌ |

## 5. The smoking gun — the local daemon logs the ACL rejection, and the packet trace matches

`tailscaled-ns-lhc` journal during the tests above (times UTC):

```
Nov 10 05:00:12 bruno-home tailscaled[ns-lhc]: open-conn-track: flow TCP 100.121.238.22:43018 > 1.1.1.1:443 rejected due to acl
Nov 10 05:00:39 bruno-home tailscaled[ns-lhc]: open-conn-track: flow TCP 100.121.238.22:48440 > 8.8.8.8:53 rejected due to acl
Nov 10 05:01:19 bruno-home tailscaled[ns-lhc]: open-conn-track: flow TCP 100.121.238.22:52586 > 100.64.232.30:53 rejected due to acl
```

During the end-to-end client test, the destination was `ifconfig.me` = `34.160.111.145`:

```
Nov 10 05:03:21 bruno-home tailscaled[ns-lhc]: open-conn-track: flow TCP 100.121.238.22:49356 > 34.160.111.145:443 rejected due to acl
Nov 10 05:04:14 bruno-home tailscaled[ns-lhc]: open-conn-track: flow TCP 100.121.238.22:44724 > 34.160.111.145:443 rejected due to acl
```

And the stitching layer in between demonstrably did its job during that same test:

- `ts-pers → ts-lhc` FORWARD counter rose **312,295 → 312,314 packets** (client's packets entered the LHC daemon's interface)
- MASQUERADE counter rose **14,378 → 14,418** (they were NAT'd to source `100.121.238.22`, exactly as in the log lines above)
- Return counter `ts-lhc → ts-pers` **did not move** (577,294) — no reply packet ever came back
- The personal-side daemon (`ts-pers`) logged **zero** rejections — nothing is being dropped on the personal tailnet

In other words: the client's packets travel the entire path correctly and are killed at the last step, inside `aylons-lhc`'s own `tailscaled`, because the packet filter in the netmap it received from Headscale does not authorize flows from `100.121.238.22` to internet destinations via the exit node. (Consistent with that: in the netmap served to `aylons-lhc`, the single packet-filter rule's source list does **not** include `aylons-lhc` itself — `100.121.238.22` is absent — and does not include the exit node `100.122.172.160` either.)

Note also the third log line in the first block: even a plain peer-to-peer TCP flow to the LHC `dns` node (`100.64.232.30:53`) is now `rejected due to acl`, while peer traffic to `homeassistant:8123` is allowed (§3). That pattern — some peer services allowed, exit/internet and other services denied — is what a narrowed ACL policy looks like from the receiving end, and matches Gustavo's understanding that the hackerspace ACL was recently changed.

## 6. This worked before

The stitching counters are cumulative and show the path carried real production traffic, not just setup pings: **312,295 packets / ~136 MB forwarded in, 577,294 packets / ~861 MB returned** before tonight's tests. `bruno-lhc-exit` has been in regular use (it is one of three exits in Gustavo's exit catalogue: VPS-direct, Chicago home, LHC). No change was made on our side around the failure: the two namespace daemons were last (re)started 2026-11-07 19:41 UTC as part of unrelated VPS work and have run clean since (no crash loops, health empty).

## 7. What we believe is needed on the Headscale side

A policy grant that lets **`aylons-lhc` (node 92 / user `aylons`) use `homeassistant` (node 19) as an exit node** — in Tailscale ACL terms, a rule whose destination is the internet via the exit node, e.g. conceptually:

- `src`: `aylons-lhc` (or its owner user)
- `dst`: `0.0.0.0/0:*` and `::/0:*` (the `autogroup:internet` equivalent in Headscale policy syntax), with node 19 remaining an approved exit node for it

Restoring whatever the pre-change policy had for this node would be ideal. If the new policy intentionally narrows peer-to-peer access, that's fine for us — the only thing we actually need back is the **exit-node/internet grant for `aylons-lhc`** (the `dns`-node rejection in §5 is reported as a symptom/data point, not as a separate request).

We are happy to re-run the exact tests in §2–§5 live after any policy change and report back within the hour; a working result looks like: client via `bruno-lhc-exit` → `https://ifconfig.me/ip` returns a `201.43.217.x`-range / Telefônica Brasil address in Campinas.

## 8. Method / reproducibility notes

- All tests read-only except: the dedicated test client `felix-browser-exit` had its exit node switched off → `homeassistant` (personal) → `bruno-lhc-exit` → back to **off**, and its original state was verified restored afterwards (egress back to `207.211.188.207`). The VPS host's own routing/Tailscale prefs were never touched (`ExitNodeID` empty, `RouteAll` false throughout).
- Separate known local caveat, **not** part of this report's ask: IPv6 forwarding is disabled inside `lhc-room` on our side, so IPv6 exit would need a local fix regardless. All failures above are IPv4 and are fully explained by the ACL rejections in §5.
- Tooling: `tailscale status / debug prefs / debug netmap / ping / netcheck` (v1.104.5) against all three daemons, `ip netns exec lhc-room` for namespace-local tests, `journalctl` for the daemon logs quoted verbatim, nftables counters for the stitching layer.
