# DIY voice satellites — plan (Alexa replacement)

Captured 2026-10-09 from the evening design conversation. Living doc — update as the build moves.

## Goal
Self-hosted voice control, starting with a few rooms, eventually replacing Alexa.
Talking is solved (TTS out of a cheap DAC); listening is the hard part.

## Parts
- **4× INMP441 I2S mic modules** — $5.91/4-pack, Temu order #PO-211-18926820629111842, delivery Oct 27–30.
  Power at **3.3V** — the chip is 1.8–3.3V; the listing's "≤36V" is template garbage.
- **18× ESP32-C3 boards** — 3× 6-packs, same Temu order, ~$1.88/board, delivery Oct 27–30.
- **1× ESP32-C3 SuperMini** — AliExpress, ordered Sep 26, cleared US customs, landing any day.
- **Clock sync sketch**: `espnow_timesync.ino` (same folder) — ESP-NOW 1Hz disciplined clock,
  exposes `synced_micros()` (~10–100µs slave-to-slave). Flash tonight, zero new hardware.

## Architecture decisions (locked)
- **Selection diversity, not beamforming.** Mics distributed on 3–4 different walls give
  millisecond TDOA spreads — the geometry does the separation. Pick the best-SNR mic per
  utterance; no coherent combining, no per-node calibration pain.
- **Relative timestamps only.** No wall clock. Timestamp at the I2S DMA-complete handler
  (not in the network task — WiFi jitter pollutes it); the aggregator aligns streams by timestamp.
- **Sync ranking** (measured reality, best first):
  1. Wired sync pulse — ~2–5µs, needs a wire; practical for the one-room 4-wall experiment.
  2. Mains zero-cross PLL — ~50µs, free, wireless, at every node. 60Hz here (US).
     H11AA1 optocoupler (~$0.50) off the same mains tap as the HLK modules, software PLL
     between the 120Hz ticks. Watch split-phase: L1 vs L2 nodes see crossings 8.33ms apart
     (deterministic — record each node's leg). Grid wander is common-mode, cancels out.
  3. **ESP-NOW broadcast — chosen for now.** ~10–50µs, no extra hardware. Pin the radio to the
     AP's channel so it coexists with WiFi STA.
  4. Acoustic chirp calibration — elegant (calibrates true end-to-end sample offset incl. ADC
     pipeline), but 20ppm crystal drift means re-cal every few seconds standalone. Pairs with any above.
- **API seam**: `synced_micros()` doesn't change when the 1Hz radio broadcast is later swapped
  for the 120Hz mains tick.
- **Topology**: mics and speakers on separate controllers, different positions; more mics than
  speakers. Co-located mic+speaker pairs need AEC (satellite hears itself mid-sentence);
  distant mics just stay out of earshot.
- **Pipeline**: wake word on-device per node (micro_wake_word fits the C3) → stream to Home
  Assistant Assist for STT/LLM/TTS.

## Open calls (Gustavo's)
- Speakers: MAX98357A I2S boards are the standard pair for the talk-back side — price check on request.
- Aggregator host (HA box vs dedicated).
- Mic placement per room; run the one-room 4-wall experiment first, calibrate expectations there
  (Echo-class far-field is a 7-mic array — one INMP441/room is the starting point, not the end).
- House-wide clock coordinator as general infrastructure (beyond mics) — still on his mind.

## Timeline
- **Now**: SuperMini lands any day → validate the ESP-NOW sync sketch point-to-point.
- **Oct 27–30**: 18 C3 boards + 4 mics arrive → build the 4-wall distributed-mic experiment.
