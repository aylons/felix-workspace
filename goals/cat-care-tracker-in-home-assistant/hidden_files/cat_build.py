#!/usr/bin/env python3
"""Cat care tracker build for Home Assistant (approved by Gustavo 2026-11-26).
Edits YAML config on the HA Pi: configuration.yaml, scripts.yaml,
automations.yaml, dashboards/home.yaml. Backs up each file first.
Fails loudly on any missing anchor; validates YAML with a tolerant loader.
"""
import shutil, sys, datetime

STAMP = "cat-tracker-20261126"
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

# ---------------------------------------------------------------- configuration.yaml
TEMPLATE_BLOCK = '''  # --- Cat care tracker (2026-11-26): time-since + overdue sensors ---
  - binary_sensor:
      - name: "Cats Fed Overdue"
        unique_id: cats_fed_overdue
        icon: mdi:food-off
        state: >-
          {% set t = as_datetime(states('input_datetime.cats_last_fed')) %}
          {{ t is not none and (now() - t).total_seconds() > 43200 }}
      - name: "Litter Cleaning Overdue"
        unique_id: litter_cleaning_overdue
        icon: mdi:broom
        state: >-
          {% set t = as_datetime(states('input_datetime.litter_last_cleaned')) %}
          {{ t is not none and (now() - t).total_seconds() > 43200 }}
      - name: "Cats Need Attention"
        unique_id: cats_needs_attention
        icon: mdi:cat
        state: >-
          {{ is_state('binary_sensor.cats_fed_overdue', 'on')
             or is_state('binary_sensor.litter_cleaning_overdue', 'on') }}
  - sensor:
      - name: "Cats Fed Ago"
        unique_id: cats_fed_ago
        icon: mdi:food
        state: >-
          {% set t = as_datetime(states('input_datetime.cats_last_fed')) %}
          {% if t is none or t.year < 2020 %}never
          {% else %}{% set s = (now() - t).total_seconds() %}
          {% if s < 3600 %}{{ (s // 60) | int }} min ago
          {% elif s < 86400 %}{{ (s / 3600) | round(1) }} h ago
          {% else %}{{ (s / 86400) | round(1) }} d ago{% endif %}{% endif %}
      - name: "Litter Cleaned Ago"
        unique_id: litter_cleaned_ago
        icon: mdi:broom
        state: >-
          {% set t = as_datetime(states('input_datetime.litter_last_cleaned')) %}
          {% if t is none or t.year < 2020 %}never
          {% else %}{% set s = (now() - t).total_seconds() %}
          {% if s < 3600 %}{{ (s // 60) | int }} min ago
          {% elif s < 86400 %}{{ (s / 3600) | round(1) }} h ago
          {% else %}{{ (s / 86400) | round(1) }} d ago{% endif %}{% endif %}
      - name: "Ada Medicine Ago"
        unique_id: ada_medicine_ago
        icon: mdi:pill
        state: >-
          {% set t = as_datetime(states('input_datetime.ada_last_medicine')) %}
          {% if t is none or t.year < 2020 %}never
          {% else %}{% set s = (now() - t).total_seconds() %}
          {% if s < 3600 %}{{ (s // 60) | int }} min ago
          {% elif s < 86400 %}{{ (s / 3600) | round(1) }} h ago
          {% else %}{{ (s / 86400) | round(1) }} d ago{% endif %}{% endif %}
      - name: "Symba Medicine Ago"
        unique_id: symba_medicine_ago
        icon: mdi:pill
        state: >-
          {% set t = as_datetime(states('input_datetime.symba_last_medicine')) %}
          {% if t is none or t.year < 2020 %}never
          {% else %}{% set s = (now() - t).total_seconds() %}
          {% if s < 3600 %}{{ (s // 60) | int }} min ago
          {% elif s < 86400 %}{{ (s / 3600) | round(1) }} h ago
          {% else %}{{ (s / 86400) | round(1) }} d ago{% endif %}{% endif %}
'''

IB_BLOCK = '''  # Cat care tracker voice switches (2026-11-26): Alexa routines flip these
  # ON only; an automation stamps the matching input_datetime and turns the
  # switch back OFF, so each one is a momentary pulse, never a state.
  cats_fed_voice:
    name: Cats Fed (Alexa)
    icon: mdi:food
  litter_cleaned_voice:
    name: Litter Cleaned (Alexa)
    icon: mdi:broom
  ada_medicine_voice:
    name: Ada Medicine (Alexa)
    icon: mdi:pill
  symba_medicine_voice:
    name: Symba Medicine (Alexa)
    icon: mdi:pill
'''

IDT_BLOCK = '''  # Cat care tracker stamps (2026-11-26). Fed: shared, twice a day.
  # Litter: the temporary litter box while both cats have diarrhea.
  # Medicine: per-cat last-given stamps for Ada and Symba's temporary
  # course (no overdue logic - the course ends in a few days).
  cats_last_fed:
    name: "Cats Last Fed"
    has_date: true
    has_time: true
    initial: "2000-01-01 00:00:00"
    icon: mdi:food
  litter_last_cleaned:
    name: "Litter Box Last Cleaned"
    has_date: true
    has_time: true
    initial: "2000-01-01 00:00:00"
    icon: mdi:broom
  ada_last_medicine:
    name: "Ada Last Medicine"
    has_date: true
    has_time: true
    initial: "2000-01-01 00:00:00"
    icon: mdi:pill
  symba_last_medicine:
    name: "Symba Last Medicine"
    has_date: true
    has_time: true
    initial: "2000-01-01 00:00:00"
    icon: mdi:pill
'''

ALEXA_INCLUDE = '''        - input_boolean.cats_fed_voice
        - input_boolean.litter_cleaned_voice
        - input_boolean.ada_medicine_voice
        - input_boolean.symba_medicine_voice
'''

ALEXA_CONFIG = '''      input_boolean.cats_fed_voice:
        name: "Cats Fed"
        description: "Stamp the cats as fed just now"
      input_boolean.litter_cleaned_voice:
        name: "Litter Cleaned"
        description: "Stamp the temporary litter box as cleaned just now"
      input_boolean.ada_medicine_voice:
        name: "Ada Medicine"
        description: "Stamp Ada the cat's medicine as given just now"
      input_boolean.symba_medicine_voice:
        name: "Symba Medicine"
        description: "Stamp Symba's medicine as given just now"
'''

def cfg_edits(text):
    if "cats_last_fed" in text:
        raise SystemExit("configuration.yaml already contains cat tracker - aborting")
    # 1. template sensors: insert as first items of the template: list
    anchor = "\ntemplate:\n"
    assert anchor in text
    text = text.replace(anchor, anchor + TEMPLATE_BLOCK, 1)
    # 2. input_boolean voice switches: end of input_boolean block is the
    #    "# Energy rates" comment header that precedes input_number:
    anchor2 = "\n# Energy rates + a few HA-owned runtime helpers"
    assert anchor2 in text
    text = text.replace(anchor2, "\n" + IB_BLOCK + anchor2, 1)
    # 3. input_datetime stamps: block ends right before the Powercalc comment
    anchor3 = "\n# Powercalc Virtual Power"
    assert anchor3 in text
    text = text.replace(anchor3, "\n" + IDT_BLOCK + anchor3, 1)
    # 4a. alexa allowlist: append after the last script entry
    anchor4 = "        - script.print_label\n"
    assert anchor4 in text
    text = text.replace(anchor4, anchor4 + ALEXA_INCLUDE, 1)
    # 4b. alexa entity_config names: after the print_label config block
    anchor5 = '        description: "Print a 58mm thermal label via Faifo"\n'
    assert anchor5 in text
    text = text.replace(anchor5, anchor5 + ALEXA_CONFIG, 1)
    return text

try:
    edit(f"{BASE}/configuration.yaml", cfg_edits)
except SystemExit as e:
    if "already contains" in str(e):
        load_tolerant(f"{BASE}/configuration.yaml")
        print("configuration.yaml already edited in prior partial run - validated, skipping")
    else:
        raise

# ---------------------------------------------------------------- scripts.yaml
SCRIPTS_BLOCK = '''
# --- Cat care tracker (2026-11-26): one stamp action per tracker ---
cats_fed:
  alias: "Cats Fed"
  description: "Stamp input_datetime.cats_last_fed to now (cats fed, twice a day)."
  icon: mdi:food
  mode: single
  sequence:
    - action: input_datetime.set_datetime
      target:
        entity_id: input_datetime.cats_last_fed
      data:
        datetime: "{{ now().strftime('%Y-%m-%d %H:%M:%S') }}"
litter_cleaned:
  alias: "Litter Cleaned"
  description: "Stamp input_datetime.litter_last_cleaned to now (temporary litter box)."
  icon: mdi:broom
  mode: single
  sequence:
    - action: input_datetime.set_datetime
      target:
        entity_id: input_datetime.litter_last_cleaned
      data:
        datetime: "{{ now().strftime('%Y-%m-%d %H:%M:%S') }}"
ada_medicine_given:
  alias: "Ada Medicine Given"
  description: "Stamp input_datetime.ada_last_medicine to now (temporary course)."
  icon: mdi:pill
  mode: single
  sequence:
    - action: input_datetime.set_datetime
      target:
        entity_id: input_datetime.ada_last_medicine
      data:
        datetime: "{{ now().strftime('%Y-%m-%d %H:%M:%S') }}"
symba_medicine_given:
  alias: "Symba Medicine Given"
  description: "Stamp input_datetime.symba_last_medicine to now (temporary course)."
  icon: mdi:pill
  mode: single
  sequence:
    - action: input_datetime.set_datetime
      target:
        entity_id: input_datetime.symba_last_medicine
      data:
        datetime: "{{ now().strftime('%Y-%m-%d %H:%M:%S') }}"
'''

def scripts_edits(text):
    if "cats_fed:" in text:
        raise SystemExit("scripts.yaml already contains cat tracker - aborting")
    return text.rstrip("\n") + "\n" + SCRIPTS_BLOCK

edit(f"{BASE}/scripts.yaml", scripts_edits)

# ---------------------------------------------------------------- automations.yaml
def auto_block(idx, alias, switch, script, desc):
    return f"""- id: '179610000000{idx}'
  alias: {alias}
  description: >-
    {desc}
  triggers:
    - trigger: state
      entity_id: input_boolean.{switch}
      to: 'on'
  conditions: []
  actions:
    - action: script.{script}
    - action: input_boolean.turn_off
      target:
        entity_id: input_boolean.{switch}
  mode: single
"""

AUTOS = "".join([
    auto_block(1, "Cats - Fed (Alexa voice stamp)", "cats_fed_voice", "cats_fed",
               "Alexa routine flips Cats Fed on; stamp last-fed and reset the switch to off."),
    auto_block(2, "Cats - Litter cleaned (Alexa voice stamp)", "litter_cleaned_voice", "litter_cleaned",
               "Alexa routine flips Litter Cleaned on; stamp litter_last_cleaned and reset the switch to off."),
    auto_block(3, "Cats - Ada medicine (Alexa voice stamp)", "ada_medicine_voice", "ada_medicine_given",
               "Alexa routine flips Ada Medicine on; stamp Ada's last medicine and reset the switch to off."),
    auto_block(4, "Cats - Symba medicine (Alexa voice stamp)", "symba_medicine_voice", "symba_medicine_given",
               "Alexa routine flips Symba Medicine on; stamp Symba's last medicine and reset the switch to off."),
])

def auto_edits(text):
    if "cats_fed_voice" in text:
        raise SystemExit("automations.yaml already contains cat tracker - aborting")
    anchor = "- !include localtuya_shades.yaml"
    assert anchor in text
    return text.replace(anchor, AUTOS + anchor, 1)

edit(f"{BASE}/automations.yaml", auto_edits)

# ---------------------------------------------------------------- dashboards/home.yaml
DASH_BLOCK = '''      # =======================================================================
      # CATS
      # =======================================================================
      - type: grid
        cards:
          - type: heading
            heading: Cats
            icon: mdi:cat
          - type: tile
            entity: binary_sensor.cats_needs_attention
            name: Cats Need Attention
            icon: mdi:cat
            color: red
          - type: tile
            entity: sensor.cats_fed_ago
            name: Cats Fed
            icon: mdi:food
            tap_action:
              action: perform-action
              perform_action: script.cats_fed
          - type: tile
            entity: sensor.litter_cleaned_ago
            name: Litter Box Cleaned
            icon: mdi:broom
            tap_action:
              action: perform-action
              perform_action: script.litter_cleaned
          - type: tile
            entity: sensor.ada_medicine_ago
            name: Ada Medicine
            icon: mdi:pill
            tap_action:
              action: perform-action
              perform_action: script.ada_medicine_given
          - type: tile
            entity: sensor.symba_medicine_ago
            name: Symba Medicine
            icon: mdi:pill
            tap_action:
              action: perform-action
              perform_action: script.symba_medicine_given

'''

def dash_edits(text):
    if "cats_needs_attention" in text:
        raise SystemExit("home.yaml already contains cat tracker - aborting")
    anchor = """      # =======================================================================
      # KITCHEN
"""
    assert anchor in text
    return text.replace(anchor, DASH_BLOCK + anchor, 1)

edit(f"{BASE}/dashboards/home.yaml", dash_edits)

print("ALL EDITS DONE")
