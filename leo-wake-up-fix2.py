#!/usr/bin/env python3
"""Leo Wake-Up fix v3 (2026-12-02, after the live Dec 2 run):
Run evidence: script ran 07:01-07:15; the Alexa Spotify command again did not
start playback inside the verification window, so music_ok stayed false and the
volume never rose; Gustavo started Spotify manually at ~07:07 and got silence
because the speaker was left at 0.05.
Changes vs v2:
- No one-shot latch: the play command is re-sent on steps 1-5 whenever the Echo
  is not playing, and EVERY volume step fires whenever the player is playing at
  that moment (scheduled level for that step) - the ramp joins playback whenever
  it begins, whoever started it.
- If playback never happens during the run, the script restores volume to 0.30
  at the end (never leaves the speaker near-muted) and posts a notification.
- Light guard (stop touching a light turned off mid-ramp) and linear ramps kept.
Runs ON the HA Pi. Backs up scripts.yaml first. Fails loudly on anchor problems."""
import re, shutil

STAMP = "leo-wake-fix2-20261202"
PATH = "/config/scripts.yaml"

NEW_BLOCK = '''leo_wake_up_15min:
  alias: "Leo Wake-Up (15 min)"
  description: "Gentle 15-minute wake-up for Leo: curtain opens 0-100%, light ramps warm 2200K to 3500K at 0-100%, and cheerful gentle music on the Pink Room Echo ramps in volume 0.05 to 0.30. The play command is retried on the first steps until the Echo is playing, volume steps fire only while it is playing, and if playback never starts the volume is restored to 0.30 at the end so the speaker is never left near-muted. If the light is turned off mid-ramp the script stops touching it. Press again to restart; stop with script.turn_off."
  icon: mdi:weather-sunrise
  mode: restart
  sequence:
    - variables:
        ever_played: false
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
                value_template: "{{ repeat.index <= 5 and not is_state('media_player.leo_room_pink_echo', 'playing') }}"
            then:
              - action: media_player.play_media
                continue_on_error: true
                target:
                  entity_id: media_player.leo_room_pink_echo
                data:
                  media_content_type: custom
                  media_content_id: "play cheerful gentle music for kids on Spotify"
          - if:
              - condition: template
                value_template: "{{ is_state('media_player.leo_room_pink_echo', 'playing') }}"
            then:
              - variables:
                  ever_played: true
              - action: media_player.volume_set
                continue_on_error: true
                target:
                  entity_id: media_player.leo_room_pink_echo
                data:
                  volume_level: "{{ (0.05 + (repeat.index - 1) * 0.25 / 14) | round(3) }}"
    - if:
        - condition: template
          value_template: "{{ not ever_played }}"
      then:
        - action: media_player.volume_set
          continue_on_error: true
          target:
            entity_id: media_player.leo_room_pink_echo
          data:
            volume_level: 0.3
        - action: persistent_notification.create
          data:
            title: "Leo Wake-Up: music did not start"
            message: "The Pink Room Echo never entered the playing state during the run, so no volume ramp was applied. Volume was restored to 0.30 at the end so the speaker is not left near-muted. Curtain and light ramps ran normally."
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
print(f"FIX V3 APPLIED: {PATH} updated (backup {bak}), YAML valid, block replaced {len(m.group(0))} -> {len(NEW_BLOCK)} chars")
