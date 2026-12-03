# Bring list — Thu Dec 3, 2026: barradopirai to the lab

Written Wed Dec 2, 2026 evening, from Gustavo's own plan in the main chat
(2026-12-03T02:38–02:40Z): bring the Packard Bell to the lab tomorrow and
swap its dead CMOS battery there, bringing a CR2032 from home so he skips
the stockroom run.

## Pack tonight
- [ ] **barradopirai (Packard Bell EasyNote)** — lid closed, as agreed; Debian
  now boots from its internal disk, Tailscale joined (100.88.193.117).
- [ ] **CR2032 cell from home** — the cell type is NOT confirmed (machine never
  opened, no service-manual spec found). Almost certainly a CR2032, but 2007
  laptops often use a welded-lead 2-pin wired variant, not a socketed cell.
  Plan covers both: socketed, it pops in; wired, solder leads at the lab
  bench (lab has the bench, leads and improvising stock — home does not).
- [ ] **Its power brick / mains lead** — check: whatever it is plugged into
  right now goes with it, so it can run on mains at the lab.

## At the lab, after the swap
- Re-apply BIOS settings — a fresh battery resets them to defaults (and
  transporting it unplugged does the same): **Wake-on-LAN from off, LAN boot
  ROM, boot order** (Debian internal disk first now).
- The swap itself may not be quick: on these EasyNotes the cell is usually
  under the keyboard / top cover, not behind a hatch.

## Still open (not a pack item)
- Subnet-router question from the same chat: barradopirai as the Tailscale
  gateway for the bench segment (192.168.99.0/24), GL.iNet demoted to a dumb
  WireGuard pipe to the VPS. Félix offered to spec the route advertisements
  and the GL.iNet side — Gustavo hasn't answered yet; whiteboard stage until
  he says spec it.
