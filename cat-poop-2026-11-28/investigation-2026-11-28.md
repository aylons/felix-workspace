# Cat-poop investigation — Sat 2026-11-28, 12:00–18:08 CST

Spot (Gustavo, 18:08 CST): poop near the front door, found on return from
Chinatown lunch + Ping Tom walk; he cleaned it. Known spot = Frigate
living_room ROI `front_door_purifier` [0.54, 0.48, 0.69, 0.60], floor in
front of the air purifier by the front door.

## Verdict: Symba (white cat) — by elimination + direct presence, NOT a captured act

- The ONLY cat at the front-door ROI in the whole 12:00–18:08 window was
  Symba: 15:40:44–15:42:00, three small-box events, all snapshot-verified
  as the WHITE cat with brown patches (sub-labels said Symba; colour, not
  the label, is the ID). He walked the door base sniffing, then crouched
  head-down at the ROI's right edge / sofa-arm corner at 15:41:56.
- Ada (black) NEVER visited the front-door ROI in the window. Her only
  confirmed living-room appearance was 18:00:44 at the piano floor
  (black cat in snapshot), after Gustavo's return; 17:46–18:00 she was in
  the kitchen (many small-box events). Morning 09:04 she walked through
  the door area (black cat, no crouch) — 9 h before the find, people in
  the room all day after; not a candidate.
- The act itself was NOT captured: no frame shows a crouch-defecation
  posture or the poop itself. The 15:41:56 crouch spot is occluded by the
  sofa arm in every frame, and the open ROI floor looks clean in the
  15:44:56, 15:52:05, 17:39:28 and 18:00:27 snapshots (a small dark blob
  at the sofa-arm edge in the 15:44/15:52 zooms tracks the afternoon
  shadow — patch medians move with the light, not a persistent poop).

## The complication: Hien Anh wiped that exact corner at 15:53

- 15:53:04–15:53:34, Hien Anh (beige sweater) came to the door WITH a
  white tissue already in hand and wiped the floor at the door/sofa-arm
  corner — the exact spot Symba had crouched at 15:41:56 — for ~30 s
  (clips 155304 + 155310). Frigate labelled these events dog/Ada and
  person/Ada; snapshots prove it is a person.
- So either (a) she cleaned Symba's 15:41 deposit and Gustavo's 18:08
  find was a second piece she missed (tucked behind the sofa arm, where
  the camera cannot see) or a second deposit, or (b) her wipe was of
  something else and the 15:41 deposit sat there until 18:08.
- No second cat visit to the door is recorded after 15:53. The only
  unrecorded windows are the no-event gaps 16:54–17:39 and 17:43–18:00
  (both cameras silent; a cat crossing the room normally triggers
  Frigate, as in every other visit, so a gap deposit would need the cat
  to stay low/behind the sofa throughout).
- SETTLES IT: ask Hien Anh whether she cleaned a poop at the front door
  at ~15:53, and whether she got all of it.

## Living-room cat events in the window (colour-verified from snapshots)

162 living_room events total 12:00–18:08. Cat-sized events (small boxes;
person-sized boxes excluded — many are people mislabelled cat/dog):

- 12:35:07 dog/Symba [0.090,0.814,0.056,0.151] — Symba (white/brown),
  gate_post / piano floor. Snapshot verified.
- 12:28:50/12:28:54 cat/None — tall boxes, people (Hien Anh), not cats.
- 15:38:03–15:39:38 cluster, piano floor (boxes x0.07–0.17, y0.54–0.75)
  — Symba (white/brown, snapshot 15:38:19 verified). Sub-labels flip
  Symba/Ada within seconds for the same white cat.
- 15:40:44 cat/Symba [0.589,0.477,0.083,0.071] — Symba, INSIDE
  front_door ROI. Snapshot: white/brown cat walking across the door floor.
- 15:41:24 cat/Symba [0.676,0.526,0.027,0.072] — Symba, ROI right edge.
  Snapshot: white cat sitting, facing camera.
- 15:41:56 cat/Symba [0.625,0.518,0.070,0.081] — Symba, INSIDE ROI.
  Snapshot + 6 s clip: head-down crouch at the sofa-arm corner, then
  walks away. No poop visible in the visible floor afterwards.
- 15:53:04 dog/Ada / 15:53:10 person/Ada — PERSON (Hien Anh) wiping the
  floor at the door corner, not a cat.
- 17:42:31 cat/None [0.569,0.298,0.103,0.278] — PERSON (Gustavo at the
  door, back to camera), not a cat.
- 18:00:44 cat/Ada [0.223,0.763,0.076,0.138] — Ada (BLACK), piano floor.
  Snapshot verified. After Gustavo's return.

Gaps with ZERO living_room events: 12:35–15:38, 16:54–17:39, 17:43–18:00.
Kitchen also silent 12:41–15:42 and 16:54–17:42.

## ROI overlaps (box-overlap test on the 162 events)

- front_door_purifier: only the three 15:40–15:42 Symba events are
  cat-sized; every other overlap is a person-sized box (people at the
  door, incl. the 15:53 wiper, 17:42 Gustavo).
- gate_post: cat-sized overlaps 12:35:07 (Symba) and 15:38:03 (Symba
  cluster); 15:39:27 dog/Ada box is the same white-cat cluster.
- piano_pedals_right: cat-sized overlaps 12:35:07, the 15:38–15:40 Symba
  cluster (incl. 15:39:00/15:39:27/15:40:32 sub-labelled Ada — same white
  cat), and 18:00:44 (Ada, black).

## Morning (06:00–12:00, 26 events, for baseline)

- Only one small cat event at the front-door ROI: 09:04:10 dog/Ada
  [0.512,0.522,0.094,0.080] — Ada (BLACK), walks through the door area
  sniffing, no crouch (6 s clip viewed). Not a candidate for the 18:08 find.

## Files (~/workspace/cat-poop-2026-11-28/)

- frigate-1128-living.json / -kitchen.json / -morning.json — raw event dumps
- snaps/ — 16 event snapshots (incl. 1795902044/2084/2116 ROI events,
  1795902784 15:53 wiper, 1795910444 18:00:44 Ada)
- segs/ — 7 event clips (154044, 154124, 154156, 155304, 155310, 090410…)
- frames/ — frame sheets 154044/154156/155304/155310/090410 + extracted frames
- crops/ — front-door ROI crops + corner zooms (154044/154156/154456/
  155205/160201/173928/180027) and piano crops

## Follow-up

- Ask Hien Anh about the 15:53 wipe (did she clean a poop? all of it?).
- The poop-detector prototype (~/workspace/cat-poop-detector/) would NOT
  have caught this one as deposited: the spot is occluded by the sofa arm
  from this camera angle — same blind-spot limit as the Nov 23/27 cases.
  The camera move Gustavo is planning (over the door) should re-check
  this corner's visibility.
