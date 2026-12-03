# Cat-poop investigation — Fri 2026-11-27, overnight Nov 26–27

Spot (Gustavo, 12:10 CST): under the piano, a bit further away than the stair-gate,
to the right side of the piano pedals. Distinct from the Nov 23 morning spot
(by the stair-gate post, Frigate ~x0.09,y0.78) — this one is east of the piano
bench, open floor between bench and dining table. Gustavo crouching there in
living_room latest.jpg 12:11:45 CST.

## Verdict: Ada (black cat) — by elimination, not a captured act

Frigate (saopaulo CT 101) events, 2026-11-26 18:00 to 2026-11-27 12:10 CST:

- Living room, 22:00–06:47: ONLY Ada. No Symba living-room event at all.
  - 23:26: Ada at the piano floor (2 events, boxes y0.83–0.97, x0.11–0.34),
    head down sniffing near the table chair. Floor in snapshot looks clean.
  - 00:27–00:30: Ada, 4 events, mid-room.
  - 01:03–01:39: Ada, 33 events, long wander mid-room. Frame 01:39:41
    (segment 07/39.36.mp4): piano floor CLEAN, no cat in frame.
  - 02:00–06:00: house almost silent. Only ONE event in the whole house:
    Ada, living_room, 03:36:57, cat 95%, box [0.044,0.836,0.109,0.097],
    at the stair-gate / piano floor corner. Segment 09/36.45.mp4 frame
    ~03:36:50: piano floor clean (before the event).
    No living-room segments at all 04:00–06:00 CST (UTC hours 10, 11 empty).
  - 06:46:39: Ada back at the piano-pedals floor, head down sniffing the
    spot (segment 12/46.34.mp4). 06:47:52–57: Ada mid-room.
- Symba (white) overnight: kitchen only — 23:xx 1 event, 00:xx 5 events.
  Her only living-room appearance was 18:17 Nov 26, box [0.056,0.73],
  at the piano floor — before the overnight window.
- Morning: no living-room person events 06:47–10:41. Gustavo first appears
  in living room 10:41. Daylight frames 09:07 and 10:41 show the open
  piano floor clean in IR/daylight at this camera angle — the poop itself
  was not clearly resolved as a dark blob in any pulled frame (small piece,
  IR night, shadow by bench leg). Do NOT claim a captured crouch.

So: the act was not captured (same gap pattern as Nov 23 morning), but Ada
is the only cat who was in the living room at all overnight, was at the
exact spot at 23:26, 03:36 and 06:46, and Symba never entered the room.
Confidence: high by elimination, inference not direct observation.

## Files
- living_latest_1215.jpg — Gustavo crouching at the spot, 12:11:45
- snaps/1817-symba.jpg, 2326-ada.jpg, 0027-ada.jpg, 0336-ada.jpg
- segs/0139seg.mp4, 0336seg.mp4, 0646seg.mp4, 0907seg.mp4, 1041seg.mp4
- Frigate event JSON in /tmp/frigate-*.json (18-22, 22-02, 02-06, 06-10, 10-12)

## Follow-up
- Poop-detection automation: subagent spawned 2026-11-27 ~12:11 to design/
  prototype an ROI frame-difference alert for the three known spots
  (gate-post, front-door/air-purifier, right-of-piano-pedals). Read-only
  prototype only — no live alerting / HA / Frigate config change without
  Gustavo's explicit go.
