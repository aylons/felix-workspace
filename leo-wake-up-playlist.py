#!/usr/bin/env python3
"""Leo Wake-Up v4 (2026-12-02): the fuzzy Alexa command 'play cheerful gentle
music for kids on Spotify' never started playback in two real runs. Live test
07:27 CST proved the exact-name command works instantly: 'play the playlist
Wake Up Songs for Kids - Music to Wake up Children Softly on Spotify' (a
playlist already saved in Gustavo's Spotify library) restarted that playlist
at track 1 ('Good Morning') on the Pink Echo within seconds. Replace the
command string in both play_media actions and name the playlist in the
description. Runs ON the HA Pi; backs up first; fails loudly on anchors."""
import re, shutil
STAMP = "leo-wake-playlist-20261202"
PATH = "/config/scripts.yaml"
OLD_CMD = "play cheerful gentle music for kids on Spotify"
NEW_CMD = "play the playlist Wake Up Songs for Kids - Music to Wake up Children Softly on Spotify"
OLD_DESC = "cheerful gentle music on the Pink Room Echo ramps in volume"
NEW_DESC = "the Wake Up Songs for Kids playlist on the Pink Room Echo ramps in volume"
def load_tolerant(text):
    import yaml
    class L(yaml.SafeLoader):
        pass
    L.add_multi_constructor("!", lambda loader, suffix, node: None)
    L.add_multi_constructor("tag:yaml.org,2002:python/object/apply:", lambda loader, suffix, node: None)
    return yaml.load(text, Loader=L)
with open(PATH) as f:
    old = f.read()
start = old.find("leo_wake_up_15min:")
if start < 0:
    raise SystemExit("ANCHOR FAIL: script block not found")
tail = old[start:]
m = re.search(r"\n(?=[A-Za-z_][^\n]*:\n)", tail[10:])
end = start + 10 + m.start() + 1 if m else len(old)
block = old[start:end]
if block.count(OLD_CMD) != 2:
    raise SystemExit(f"ANCHOR FAIL: expected 2 command strings, found {block.count(OLD_CMD)}")
block = block.replace(OLD_CMD, NEW_CMD)
if OLD_DESC in block:
    block = block.replace(OLD_DESC, NEW_DESC)
new = old[:start] + block + old[end:]
parsed = load_tolerant(new)
assert "leo_wake_up_15min" in parsed
bak = f"{PATH}.bak-{STAMP}"
shutil.copy2(PATH, bak)
with open(PATH, "w") as f:
    f.write(new)
load_tolerant(open(PATH).read())
print(f"PLAYLIST COMMAND APPLIED (backup {bak}), YAML valid")
