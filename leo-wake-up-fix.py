#!/usr/bin/env python3
"""Leo Wake-Up fix (2026-12-02, at Gustavo's request after the Nov 30 run failed):
1. Music leg: verify the Echo actually enters 'playing' after the Spotify custom
   command (wait_template, one retry). Volume steps only fire while the player is
   playing AND playback was verified - the volume can never climb on a silent speaker.
   If playback never starts, leave volume at 0.05 and post a persistent notification.
2. Light leg: if the light is turned off mid-ramp, the script stops touching it
   (no pop-back-on at rising brightness). Step 1 always fires.
Runs ON the HA Pi. Backs up scripts.yaml first. Fails loudly on anchor problems."""
import re, shutil, sys

STAMP = "leo-wake-fix-20261202"
PATH = "/config/scripts.yaml"

NEW_BLOCK = '''leo_wake_up_15min:
  alias: "Leo Wake-Up (15 min)"
  description: "Gentle 15-minute wake-up for Leo: curtain opens 0-100%, light ramps warm 2200K to 3500K at 0-100%, and cheerful gentle music on the Pink Room Echo ramps in volume 0.05 to 0.30 once playback is verified playing. Volume never rises on a silent speaker; if the light is turned off mid-ramp the script stops touching it. Press again to restart; stop with script.turn_off."
  icon: mdi:weather-sunrise
  mode: restart
  sequence:
    - variables:
        music_ok: false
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
        media_content_id: "play cheerful gentle music for kids on Spotify"
    - wait_template: "{{ is_state('media_player.leo_room_pink_echo', 'playing') }}"
      timeout: "00:00:20"
      continue_on_timeout: true
    - if:
        - condition: template
          value_template: "{{ wait.completed }}"
      then:
        - variables:
            music_ok: true
      else:
        - action: media_player.play_media
          continue_on_error: true
          target:
            entity_id: media_player.leo_room_pink_echo
          data:
            media_content_type: custom
            media_content_id: "play cheerful gentle music for kids on Spotify"
        - wait_template: "{{ is_state('media_player.leo_room_pink_echo', 'playing') }}"
          timeout: "00:00:20"
          continue_on_timeout: true
        - if:
            - condition: template
              value_template: "{{ wait.completed }}"
          then:
            - variables:
                music_ok: true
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
          - if:
              - condition: template
                value_template: "{{ repeat.index == 1 or is_state('light.leo_light', 'on') }}"
            then:
              - action: light.turn_on
                target:
                  entity_id: light.leo_light
                data:
                  brightness_pct: "{{ (repeat.index * 100 / 15) | round(0) | int }}"
                  color_temp_kelvin: "{{ (2200 + (repeat.index - 1) * 1300 / 14) | round(0) | int }}"
                  transition: 5
          - if:
              - condition: template
                value_template: "{{ music_ok and is_state('media_player.leo_room_pink_echo', 'playing') }}"
            then:
              - action: media_player.volume_set
                continue_on_error: true
                target:
                  entity_id: media_player.leo_room_pink_echo
                data:
                  volume_level: "{{ (0.05 + (repeat.index - 1) * 0.25 / 14) | round(3) }}"
    - if:
        - condition: template
          value_template: "{{ not music_ok }}"
      then:
        - action: persistent_notification.create
          data:
            title: "Leo Wake-Up: music did not start"
            message: "The Pink Room Echo never entered the playing state, so the volume ramp was skipped and volume stayed at 0.05. Curtain and light ramps ran normally."
            notification_id: "leo_wake_music_failed"
'''

def load_tolerant(text):
    import yaml
    class L(yaml.SafeLoader):
        pass
    L.add_multi_constructor("!", lambda loader, suffix, node: None)
    L.add_multi_constructor("tag:yaml.org,2002:python/object/apply:", lambda loader, suffix, node: None)
    return yaml.load(text, Loader=L)

with open(PATH) as f:
    old = f.read()

pat = re.compile(r"^leo_wake_up_15min:\n(?:^(?:[ \t]+[^\n]*)?\n?)*", re.M)
m = pat.search(old)
if not m:
    raise SystemExit("ANCHOR FAIL: leo_wake_up_15min block not found")
if "play cheerful gentle music" not in m.group(0):
    raise SystemExit("ANCHOR FAIL: matched block does not contain the music command")
new = old[:m.start()] + NEW_BLOCK + old[m.end():]
if new == old:
    raise SystemExit("NO CHANGE produced")
parsed = load_tolerant(new)
assert "leo_wake_up_15min" in parsed, "parsed YAML lost the script"
bak = f"{PATH}.bak-{STAMP}"
shutil.copy2(PATH, bak)
with open(PATH, "w") as f:
    f.write(new)
load_tolerant(open(PATH).read())
print(f"FIX APPLIED: {PATH} updated (backup {bak}), YAML valid, block replaced {len(m.group(0))} -> {len(NEW_BLOCK)} chars")
