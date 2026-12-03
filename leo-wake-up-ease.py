#!/usr/bin/env python3
"""Leo Wake-Up perceptual easing (2026-12-02, Gustavo): brightness sensation is
not linear, so the curtain and light ramps follow a squared curve - slow start,
faster finish - making the *perceived* ramp roughly linear.
Physical fraction = (index/15)^2 for both cover position and light brightness
(light floored at 1% so step 1 is a real turn-on). Volume and color temp unchanged.
Runs ON the HA Pi. Backs up scripts.yaml first. Fails loudly on anchor problems."""
import re, shutil

STAMP = "leo-wake-ease-20261202"
PATH = "/config/scripts.yaml"

OLD_LINEAR = '"{{ (repeat.index * 100 / 15) | round(0) | int }}"'
NEW_CURTAIN = '"{{ ((repeat.index / 15) ** 2 * 100) | round(0) | int }}"'
NEW_LIGHT = '"{{ [1, ((repeat.index / 15) ** 2 * 100) | round(0) | int] | max }}"'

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
# block ends at the next top-level key (line starting with a non-space char) or EOF
tail = old[start:]
m = re.search(r"\n(?=[A-Za-z_][^\n]*:\n)", tail[10:])
end = start + 10 + m.start() + 1 if m else len(old)
block = old[start:end]

if block.count(OLD_LINEAR) != 2:
    raise SystemExit(f"ANCHOR FAIL: expected exactly 2 linear ramp templates in block, found {block.count(OLD_LINEAR)}")

# First occurrence = cover position, second = light brightness (order in the block).
i1 = block.find(OLD_LINEAR)
block = block[:i1] + NEW_CURTAIN + block[i1 + len(OLD_LINEAR):]
i2 = block.find(OLD_LINEAR)
if i2 < 0:
    raise SystemExit("ANCHOR FAIL: second linear template vanished")
block = block[:i2] + NEW_LIGHT + block[i2 + len(OLD_LINEAR):]

new = old[:start] + block + old[end:]
parsed = load_tolerant(new)
assert "leo_wake_up_15min" in parsed, "parsed YAML lost the script"
bak = f"{PATH}.bak-{STAMP}"
shutil.copy2(PATH, bak)
with open(PATH, "w") as f:
    f.write(new)
load_tolerant(open(PATH).read())
print(f"EASING APPLIED: {PATH} updated (backup {bak}), YAML valid")
