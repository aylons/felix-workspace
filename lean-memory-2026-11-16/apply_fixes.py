#!/usr/bin/env python3
"""Build the final MEMORY.md / SOUL.md from Regis's drafts + Gustavo-approved fix list.
Every replacement must match exactly once or the script aborts."""
import sys

WS = '/home/hatch/workspace/lean-memory-2026-11-16/'

def strip_about(text):
    # Remove the leading '> **About this file.**' blockquote (Regis marked it as not part of the file)
    lines = text.splitlines()
    out, i = [], 0
    while i < len(lines):
        if lines[i].startswith('> **About this file.**'):
            while i < len(lines) and (lines[i].startswith('>') or lines[i].strip() == ''):
                i += 1
            continue
        out.append(lines[i]); i += 1
    return '\n'.join(out).lstrip('\n')

def sub(text, old, new, label):
    n = text.count(old)
    if n != 1:
        print(f'ABORT: {label}: pattern found {n} times'); sys.exit(1)
    return text.replace(old, new)

mem = strip_about(open(WS + 'MEMORY.proposed.md', encoding='utf-8').read())

# header comment: point at the real archive location
mem = sub(mem,
  'finished items move to MEMORY.archive.md. Restructured 2026-11-16 (Regis review); full prior text in MEMORY.archive.md.',
  'finished items move to the episode store. Restructured 2026-11-16 (Regis review, Felix fix list); full prior text in ~/memory/archive-2026-11-16.md.',
  'header')

# add the on-demand store index right after the header comment line
anchor = [l for l in mem.splitlines() if l.startswith('<!-- Durable facts')][0]
index_block = anchor + '''

## On-demand store (index — no values here; read the file when a task needs it)
- Form-fill data (names, DOBs, address, phone, plate, civil status): ~/memory/forms.md
- Health (mammogram record, Heart to Heart detail, providers): ~/memory/health.md
- Money detail (comp baseline, claim line items, benefit amounts): ~/memory/finance-private.md
- Episodes by month: ~/memory/episodes/ (e.g. episodes/2026-11.md)
- Full pre-restructure memory (158 entries, verbatim, 2026-11-16): ~/memory/archive-2026-11-16.md
- People and groups: ~/memory/people/ and ~/memory/groups/'''
mem = sub(mem, anchor, index_block, 'index block')

# FIX 1: mammogram resolved
mem = sub(mem,
  '- **NM mammogram prepay** (Hiển Anh, Wed Nov 18, 14:00, NM Prentice, 250 E Superior, 4th fl): MyNM shows $902.30 due; should be $0 (in-network preventive, Cigna). Felix calls NM Financial Counseling 312-926-6906 first and brings Gustavo in only if really needed. Gustavo handles this, not Hiển Anh.',
  '- **NM mammogram** (Hiển Anh, Wed Nov 18, 14:00, NM Prentice, 250 E Superior, 4th fl): appointment stands. The $902.30 MyNM prepay was RESOLVED 2026-11-16 — preventive Cigna screening, $0 due, nothing to prepay (record: ~/memory/health.md). Gustavo handles her insurance admin, not Hiển Anh.',
  'mammogram')

# FIX 2: Regis sharing — qualified version (Gustavo, 2026-11-16)
mem = sub(mem,
  "Felix may give Regis's team any info they request and should proactively warn them of anything that affects his workday (late start, schedule change, home internet down).",
  "Share with Regis's team only what they can act on or use to notify Gustavo, or what is needed when prioritising and arranging together — an attention filter, not a privacy one; proactive notice of anything affecting his workday applies within that filter.",
  'regis sharing')

# FIX 4: returns refresh
mem = sub(mem,
  '- **Returns** (verify each; some may have happened on 2026-11-16): Temu vampire costume + 8 mm wrench, Happy Returns, deadline Nov 17 00:28. SONOFF Zigbee Bridge Pro + Hydro DUO ($78.89) at Whole Foods by Wed Nov 18.',
  '- **Returns**: Temu Dorothy costume + butterfly wrench 8mm — re-filed 2026-11-16 (Happy Returns HRVS45C8; old code HRDV5HQM is invalid), $20.41 to Google Pay, drop planned Tue Nov 17. SONOFF return ($78.89) due Wed Nov 18 — a problem was flagged at Whole Foods on Nov 16, details unknown.',
  'returns')
mem = sub(mem,
  'Pixel case return still outstanding.',
  'Pixel case: USPS drop planned Tue Nov 17.',
  'pixel case')

# FIX 6: email roles verify flag resolved per Gustavo's note in the review
mem = sub(mem,
  ' Prefer email when a form offers a contact mode. (verify: muse.ai@aylons.com vs aylons@muse.ai roles)',
  ' Prefer email when a form offers a contact mode.',
  'email verify flag')

# FIX 3a: night-before scheduling (after Day shape bullet)
dayshape = [l for l in mem.splitlines() if l.startswith('- **Day shape**')][0]
mem = sub(mem, dayshape, dayshape + '\n- **Night-before scheduling**: set the next day\'s schedule the night before.\n- **Daily journaling log**: Felix keeps a daily log of what Gustavo actually did each day, for journaling.', 'night-before + journaling')

# FIX 3b: anniversary sitter standby (after Work presentation bullet)
pres = [l for l in mem.splitlines() if l.startswith('- **Work presentation**')][0]
mem = sub(mem, pres, pres + '\n- **Anniversary** Thu Nov 19, The Hand & The Eye (booked): the Leo sitter is Gustavo\'s to sort himself — Felix helps only if he asks; adding Hiển Anh\'s name to the reservation is parked at "not yet". Both standby, never proactive.', 'anniversary')

# Presence bullet: both-layers architecture (Gustavo, 2026-11-16)
mem = sub(mem,
  "- **Presence**: kecho router-presence plan P1–P6 awaits his approval (ip neigh, not DHCP leases; never her MacBook as a presence input). Hiển Anh's iPhone needs HA location set to Always (relay via Gustavo).",
  "- **Presence**: BOTH layers wanted — Apple TV as HomeKit hub (fastest, most reliable for Hiển Anh's iPhone home/away; system-level) AND kecho as the generic LAN presence service (plan P1–P6 awaits his approval; ip neigh, not DHCP leases; never her MacBook as a presence input). The HA Companion permission fix (Always + Precise + Background Refresh, relay via Gustavo) is still the only path that revives her HA GPS/SSID sensors.\n- **Coolo sensor**: the kept Coolo Zigbee mmWave presence sensor goes in the second-floor bathroom — presence + humidity are the point there; its temperature channel is not critical for thermal modeling.",
  'presence + coolo')

open(WS + 'MEMORY.new.md', 'w', encoding='utf-8').write(mem)
print('MEMORY.new.md bytes:', len(mem.encode()))

soul = strip_about(open(WS + 'SOUL.proposed.md', encoding='utf-8').read())
soul = sub(soul,
  'Episodes (calls, bookings, status, what happened when) go to a structured store you keep on his VPS services, searchable when needed, never loaded every turn.',
  'Episodes (calls, bookings, status, what happened when) go to your indexed ~/memory/ store — topic files you read on demand, never loaded every turn.',
  'soul store line')
open(WS + 'SOUL.new.md', 'w', encoding='utf-8').write(soul)
print('SOUL.new.md bytes:', len(soul.encode()))
print('ALL FIXES APPLIED')
