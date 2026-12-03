#!/usr/bin/env python3
"""Mechanical diff: live MEMORY.md vs Regis's archive + proposed."""
import re, sys, collections

LIVE = open('/home/hatch/MEMORY.md', encoding='utf-8').read()
ARCH = open('/home/hatch/workspace/lean-memory-2026-11-16/MEMORY.archive.md', encoding='utf-8').read()
PROP = open('/home/hatch/workspace/lean-memory-2026-11-16/MEMORY.proposed.md', encoding='utf-8').read()

def norm(s):
    return re.sub(r'\s+', ' ', s).strip().lower()

def bullets(text):
    """Top-level '- ' bullets with continuation lines."""
    out, cur = [], None
    for line in text.splitlines():
        if line.startswith('- '):
            if cur is not None: out.append(cur)
            cur = line[2:]
        elif cur is not None and (line.startswith(' ') or line.startswith('\t')) and line.strip():
            cur += ' ' + line.strip()
        elif line.startswith('##') or line.startswith('# '):
            if cur is not None: out.append(cur); cur = None
    if cur is not None: out.append(cur)
    return out

live_b = bullets(LIVE)
print(f"LIVE bullets: {len(live_b)}")

# Archive: '- [TAG; orig. line N] note' then blockquote '> ...' lines
arch_entries = []  # (tag, note, verbatim)
lines = ARCH.splitlines()
i = 0
while i < len(lines):
    m = re.match(r'^- \[([^\]]+)\]\s*(.*)$', lines[i])
    if m:
        tag, note = m.group(1), m.group(2)
        verb = []
        i += 1
        while i < len(lines) and lines[i].lstrip().startswith('>'):
            t = lines[i].lstrip()
            verb.append(t[2:] if t.startswith('> ') else '')
            i += 1
        arch_entries.append((tag, note, ' '.join(verb)))
    else:
        i += 1
print(f"ARCHIVE entries: {len(arch_entries)}")
tags = collections.Counter(t.split(';')[0].strip() for t, _, _ in arch_entries)
print("Tag distribution:", dict(tags))

live_norm = [norm(b) for b in live_b]
live_set = set(live_norm)

def fingerprint(s):
    return norm(s)[:110]

live_fp = {fingerprint(b): b for b in live_b}

# 1) archive verbatims not matching any live bullet (stale snapshot or edited since)
print("\n=== ARCHIVE entries whose verbatim text does NOT match live MEMORY (edited/removed since snapshot) ===")
stale = 0
for tag, note, verb in arch_entries:
    if not verb.strip():
        continue
    if fingerprint(verb) not in live_fp:
        stale += 1
        print(f"- [{tag}] {verb[:100]}...")
print(f"count: {stale}")

# 2) live bullets not present in archive (added after snapshot) -> WOULD BE LOST in a naive swap
arch_fps = {fingerprint(v) for _, _, v in arch_entries if v.strip()}
print("\n=== LIVE bullets NOT in archive (post-snapshot additions/changes) ===")
missing = 0
for b in live_b:
    if fingerprint(b) not in arch_fps:
        missing += 1
        print(f"- {b[:160]}")
print(f"count: {missing}")

# 3) dispositions that drop content entirely
print("\n=== Entries with DROP/REMOVE/DELETE-type tags ===")
for tag, note, verb in arch_entries:
    if re.search(r'DROP|REMOVE|DELETE|DISCARD', tag, re.I):
        print(f"- [{tag}] note: {note[:140]}")
        print(f"    verbatim: {verb[:200]}")

# 4) sensitive-value scan of PROPOSED
print("\n=== Sensitive-value scan of MEMORY.proposed.md ===")
patterns = {
    'DOB 31 Jan 1984': r'31 jan 1984|january 31,? 1984',
    'divorce case no': r'2022d003166',
    'wife comp $263,868': r'263,?868',
    'claim amounts': r'\$49\.60|\$48\.59|\$8\.69|\$18\.73|\$385\.86',
    'confirmation code value-ish': r'confirmation code\s*(is|:|=)',
    'SSID Leo_Den': r'leo_den',
    'MAC address': r'([0-9a-f]{2}:){5}[0-9a-f]{2}',
    'phone 872-529': r'872-529',
    'IRS $265.34': r'265\.34',
    'benefit $ amounts': r'\$213/mo|\$33\.50|\$7,?500|\$821\.50',
    'plate': r'\bplate\b',
}
for name, pat in patterns.items():
    hits = re.findall(pat, PROP, re.I)
    print(f"- {name}: {'FOUND ' + str(len(hits)) if hits else 'clean'}")

# 5) proposed structure
print("\n=== MEMORY.proposed.md structure ===")
for line in PROP.splitlines():
    if line.startswith('#'):
        print(line)
print(f"proposed bytes: {len(PROP.encode())}, live bytes: {len(LIVE.encode())}")
print(f"proposed bullets: {len(bullets(PROP))}")

# 6) index lines in proposed pointing to on-demand store
print("\n=== Index/store pointer lines in proposed ===")
for line in PROP.splitlines():
    if re.search(r'->|→|store/|~/memory/', line):
        print(line[:200])
