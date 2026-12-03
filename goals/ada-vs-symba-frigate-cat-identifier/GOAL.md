# Ada-vs-Symba Frigate cat identifier

Goal ID: goal_e703c61c287e
Goal slug: ada-vs-symba-frigate-cat-identifier

## Description
A small service on saopaulo CT 101 watches Frigate pet events (cat/dog labels on living_room, kitchen_cam, laundry), crops the detected box from each event snapshot, measures brightness, and writes back a sub-label: Ada (black cat, dark) or Symba (white cat, bright); ambiguous readings stay untagged. Calibration ground truth: the 2026-11-19 02:03 kitchen 'dog' event measured median luminance 55 (frame mean 108) — a dark animal, i.e. Ada.
