#!/usr/bin/env python3
"""Revert the perceptual easing (2026-12-02, Gustavo: consumer device scales are
already perceptually linearized, so the squared curve would double-correct).
Restores the original linear templates for cover position and light brightness.
Music verification and light-off guard from the earlier fix stay untouched."""
import re, shutil
STAMP = "leo-wake-ease-revert-20261202"
PATH = "/config/scripts.yaml"
NEW_CURTAIN = '"{{ ((repeat.index / 15) ** 2 * 100) | round(0) | int }}"'
NEW_LIGHT = '"{{ [1, ((repeat.index / 15) ** 2 * 100) | round(0) | int] | max }}"'
OLD_LINEAR = '"{{ (repeat.index * 100 / 15) | round(0) | int }}"'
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
if block.count(NEW_CURTAIN) != 1 or block.count(NEW_LIGHT) != 1:
    raise SystemExit(f"ANCHOR FAIL: curtain={block.count(NEW_CURTAIN)} light={block.count(NEW_LIGHT)}")
block = block.replace(NEW_CURTAIN, OLD_LINEAR).replace(NEW_LIGHT, OLD_LINEAR)
new = old[:start] + block + old[end:]
parsed = load_tolerant(new)
assert "leo_wake_up_15min" in parsed
bak = f"{PATH}.bak-{STAMP}"
shutil.copy2(PATH, bak)
with open(PATH, "w") as f:
    f.write(new)
load_tolerant(open(PATH).read())
print(f"EASING REVERTED: linear ramps restored (backup {bak}), YAML valid")
