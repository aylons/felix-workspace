#!/usr/bin/env python3
"""Leo Wake-Up (15 min) build for Home Assistant. Approved by Gustavo 2026-11-30,
with music addition and light ending at 100%.
Runs ON the HA Pi. Edits /config/scripts.yaml and /config/dashboards/home.yaml.
Backs up each file first. Fails loudly on missing anchors."""
import shutil, sys

STAMP = "leo-wake-20261130"
BASE = "/config"

def load_tolerant(path):
    import yaml
    class L(yaml.SafeLoader):
        pass
    L.add_multi_constructor("!", lambda loader, suffix, node: None)
    L.add_multi_constructor("tag:yaml.org,2002:python/object/apply:", lambda loader, suffix, node: None)
    with open(path) as f:
        return yaml.load(f, Loader=L)

def edit(path, fn):
    with open(path) as f:
        old = f.read()
    new = fn(old)
    if new == old:
        raise SystemExit(f"NO CHANGE made to {path} - anchor problem")
    bak = f"{path}.bak-{STAMP}"
    shutil.copy2(path, bak)
    with open(path, "w") as f:
        f.write(new)
    load_tolerant(path)
    print(f"edited + validated {path} (backup {bak})")

SCRIPT_BLOCK = '''
leo_wake_up_15min:
  alias: "Leo Wake-Up (15 min)"
  description: "Gentle 15-minute wake-up for Leo: curtain opens 0-100%, light ramps warm 2200K to 3500K at 0-100%, and cheerful gentle music on the Pink Room Echo ramps in volume 0.05 to 0.30. Press again to restart; stop with script.turn_off."
  icon: mdi:weather-sunrise
  mode: restart
  sequence:
    - action: media_player.volume_set
      continue_on_error: true
      target:
        entity_id: media_player.leo_room_pink_echo
      data:
        volume_level: 0.05
    - action: media_player.play_media
      continue_on_error: true
      target:
        entity_id: media_player.leo_room_pink_echo
      data:
        media_content_type: custom
        media_content_id: "play cheerful gentle music for kids"
    - repeat:
        count: 15
        sequence:
          - if:
              - condition: template
                value_template: "{{ repeat.index > 1 }}"
            then:
              - delay: "00:01:00"
          - action: cover.set_cover_position
            target:
              entity_id: cover.leo_window_curtain
            data:
              position: "{{ (repeat.index * 100 / 15) | round(0) | int }}"
          - action: light.turn_on
            target:
              entity_id: light.leo_light
            data:
              brightness_pct: "{{ (repeat.index * 100 / 15) | round(0) | int }}"
              color_temp_kelvin: "{{ (2200 + (repeat.index - 1) * 1300 / 14) | round(0) | int }}"
              transition: 5
          - action: media_player.volume_set
            continue_on_error: true
            target:
              entity_id: media_player.leo_room_pink_echo
            data:
              volume_level: "{{ (0.05 + (repeat.index - 1) * 0.25 / 14) | round(3) }}"
'''

def scripts_edit(text):
    if "leo_wake_up_15min" in text:
        raise SystemExit("scripts.yaml already contains leo_wake_up_15min - aborting")
    if not text.endswith("\n"):
        text += "\n"
    return text + SCRIPT_BLOCK.lstrip("\n")

edit(f"{BASE}/scripts.yaml", scripts_edit)

TILE_BLOCK = '''          - type: tile
            entity: script.leo_wake_up_15min
            name: Leo Wake-Up (15 min)
            icon: mdi:weather-sunrise
            tap_action:
              action: perform-action
              perform_action: script.leo_wake_up_15min
'''

ANCHOR = '''          - type: tile
            entity: cover.leo_window_curtain
            name: Leo Window Shade
            features:
              - type: cover-open-close
              - type: cover-position
'''

def dash_edit(text):
    if "script.leo_wake_up_15min" in text:
        raise SystemExit("home.yaml already contains leo wake-up tile - aborting")
    assert ANCHOR in text, "Leo shade tile anchor not found in home.yaml"
    return text.replace(ANCHOR, ANCHOR + TILE_BLOCK, 1)

edit(f"{BASE}/dashboards/home.yaml", dash_edit)
print("BUILD OK")
