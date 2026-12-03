---
display_name: LHC hackerspace
summary: Hackerspace in Campinas Gustavo is a member of; its Headscale exit node gives him Brazilian egress — broken by the Nov 9 ACL change he is reporting back on.
---

# LHC hackerspace

## Purpose
- A hackerspace Gustavo is a member of — in his own words on 2026-11-09: "I am a member of the hackerspace" (message:edff041c-9b28-46a4-ba3b-5b0d987fa013).
- LHC runs its own Headscale control server (headscale.lhc.net.br) instead of Tailscale's, and Gustavo joins that network as `aylons-lhc`; its `homeassistant` exit node (node 19, Campinas, SP, BR) gives his devices a Brazilian residential exit, which he re-offers on his personal tailnet as `bruno-lhc-exit` (memory/2026-11-09.md#L1344; MEMORY.md#L25).
- Gustavo noted the people there do it for fun (message:652c226c-88a9-4476-995c-7f7c59b15ced).

## Members
- Gustavo: member; his node `aylons-lhc` uses the group's `homeassistant` node as its exit node (memory/2026-11-09.md#L1344).
- LHC network manager: unnamed in the evidence; came to Gustavo and asked him to test after the group changed its ACL (message:edff041c-9b28-46a4-ba3b-5b0d987fa013).
- LHC admins: unnamed in the evidence; the fix for the broken exit grant sits on their side (MEMORY.md#L25).

## Dynamics
- Gustavo participates as a fellow member, not an outside petitioner: on 2026-11-09 he corrected a draft message to the group to drop "vocês" and reframed it as reporting back the test the network manager had asked him to run (message:edff041c-9b28-46a4-ba3b-5b0d987fa013).
- His report to the group is kept simple and colloquial in Portuguese, without talking down to them — he described them as pros who can figure things out from a plain explanation (message:652c226c-88a9-4476-995c-7f7c59b15ced).

## Themes
- The Headscale/Tailscale network the group operates: ACLs, the `homeassistant` exit node, and Brazilian residential egress for Gustavo's tailnet.
- Gustavo's planned `leo_brazil` home SSID, whose devices he wants forwarded to the LHC exit node — a setup he said has worked before (message:86e8b1c4-f7a6-42f7-a791-eee72faa3f65).

## Open threads
- [ ] LHC ACL fix (2026-11-09): after the group's ACL change, `aylons-lhc`'s exit flows are rejected due to acl and the internet leg is dead, while tunnels and the exit node's Home Assistant still answer; the fix must come from the LHC admins — restore the grant for `aylons-lhc` to exit via node 19 — and Gustavo offered to retest as soon as they look at it (MEMORY.md#L25; message:assistant-msg-551f700e-8288-423c-aae6-fbecdad0a231).
- [ ] leo_brazil SSID forwarding to the LHC exit node (2026-11-09): Gustavo wants all devices on a new `leo_brazil` SSID forwarded to the LHC exit; the home-side plumbing is separate from the ACL fix, and it will not pass internet until that fix lands (message:86e8b1c4-f7a6-42f7-a791-eee72faa3f65; message:assistant-msg-1b9d5cec-8499-49ed-a7ce-9cf64bccc5a1).
