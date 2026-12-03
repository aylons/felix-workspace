# MODEL.md — a one-man synthetic input personality

**Purpose.** Generate X11 input that behaves like *Gustavo on one occasion* —
not a generic "human-like" average, and not 10,000 random paths. One
`Personality` is sampled per session from the distributions below and then
held fixed, so every action in the session shares the same Fitts slope, the
same velocity-profile skew, the same dwell and hold habits. Self-consistency
is the point: detectors (and biometric classifiers generally) key on exactly
the per-user consistency that per-click randomization destroys.

**Deliverables in this folder**

| File | What |
|---|---|
| `human_input.py` | The driver (`move_to`, `click`, `type_text`, `warm_up`, `new_session`, `--dry-run`) |
| `fitted_params.json` | Raw fit + `generator_params` sampling ranges the driver loads |
| `MODEL.md` | This document |

Driver and fit were produced 2026-11-30. **No live survey was run.** The
driver never opens a page; it only emits input events.

---

## 1. The fitted data

Source: `../pointer.csv` — `epoch,x,y,buttons_down` at ~30.3 Hz (xinput
polling), recorded on bruno-home during the session in
`../findings-2026-11-30.md`. Gustavo's driving segment is
**22:05:00–22:09:30 UTC**; it contains **7 clicks** (22:07:58–22:08:07 UTC).
Everything before is the parked pointer at (960,540); everything after is
Félix's xdotool phase (12 movement samples across ~15 actions — the negative
control).

Two segmentations were fitted, and they bracket two different things:

* **Stillness-bounded bouts** (movement after ≥150 ms of stillness → press):
  the *aimed approaches*. n=3 clean bouts.
* **Release-bounded bouts** (previous release → press, leading idle trimmed):
  the whole *inter-click interval*, which includes reading/search wandering.
  n=7, first bout excluded from aggregates (it spans ~90 s after the VNC
  connect and contains a 29,826 px/s warp artifact).

### His numbers

| Quantity | Value | Notes |
|---|---|---|
| Click hold | values 33, 66, 67, 99, 99, 100, 100 ms; mean 81, median 99 | Quantized to the 33 ms polling grid; true distribution is continuous underneath. Bare `xdotool click` measured the same day: **<15 ms** (invisible at 30 Hz). |
| Pre-click dwell (stillness-bounded) | 100, 132, 132 ms | Trailing stillness before the press in clean approaches. |
| Pre-click dwell (release-bounded) | median 233 ms, range 100–500 | Includes final approach micro-stops. Generator uses median 200 ms, clamp 60–600. |
| Approach distance D | 101–482 px (clean bouts) | |
| Approach path length | 1.01–1.15 × D (clean bouts) | Near-straight, slightly curved. Wandering intervals reach 5× D — that is search, not aim, and is *not* modelled in a single approach. |
| Approach duration | 266–1125 ms (clean bouts) | |
| Peak velocity | 1,647–4,057 px/s (clean bouts) | Fast. A 300–900 px/s "human range" quoted by vendor blogs is well below his VNC-driven peaks. |
| Time of peak velocity | 0.19–0.45 of the movement (clean bouts) | **Early peak, long deceleration tail** — not the symmetric 0.5 of pure minimum-jerk. |
| Velocity peaks per bout | 1–3 (clean), up to 7 with wandering | ≥2 peaks = a corrective submovement. |
| Overshoot | 25 px past target on a 482 px approach (~5%) in 1 of 3 clean bouts | Generator: probability 0.35, magnitude 2–6% of D. |
| Release → next press gap | 0.30, 0.46, 1.40, 1.44, 1.91, 3.46 s | Reading/deciding pauses between actions. |
| Moving-step size | median 9.3 px, p90 95 px, max (in-click windows) 167 px | At 30 Hz polling; the browser sees the underlying X event stream, not this polling. |

**Caveats, plainly.** n=7 clicks from one sitting, through a VNC hop, at
33 ms time quantization. These are *indicative* parameters for one man, not
measurements of a population, and several (Fitts a/b) are only bracketed by
his data and anchored to literature values. That is sufficient for the job —
the screen we must pass compares against "obviously a teleporting script",
not against a biometric enrollment of Gustavo — but a second recorded
session would tighten every range here, especially hold and dwell.

---

## 2. Design choices: mechanism → his fit → literature

### Movement time — Fitts's law (Shannon form)
`MT = a + b · log₂(D/W + 1)`, session `a ∈ [0.08, 0.20] s`,
`b ∈ [0.13, 0.22] s/bit`, per-move lognormal jitter σ=0.18, floor 0.16 s.
His clean bouts (e.g. D=101 px in 266 ms; D=267 px in 1125 ms including
corrections) bracket this band; the band's centre matches the mouse
throughput of ~4–5 bits/s (1/b) reported across the HCI literature.
Fitts (1954); Shannon formulation per MacKenzie (1992); the log form itself
falls out of both the iterative-corrections model (Crossman & Goodeve 1963)
and Meyer's stochastic optimized-submovement model (1988).
Sources: <https://www.hsmuniversity.org/us/course/cmput-421-human-computer-interaction/lesson-3-motor-performance-and-predictive-models>,
<https://psycnet.apa.org/record/1988-31551-001>

### Velocity profile — skewed bell (minimum-jerk family)
Progress along the path follows the cumulative integral of a beta-shaped
velocity profile `v(τ) ∝ τ^(α−1)(1−τ)^(β−1)` with the peak placed at the
session's `peak_frac ∈ [0.30, 0.46]`. Pure minimum-jerk (Flash & Hogan
1985) is the symmetric special case (α=β=3, peak at 0.5, peak speed
1.875·D/MT); real aimed movements — and all of Gustavo's clean bouts — peak
earlier and trail a long deceleration, which is also what Plamondon's
sigma-lognormal model produces by summing agonist/antagonist lognormal
impulses. A constant-velocity or linear-interpolation profile (the naive
automation default) has physically impossible discontinuous acceleration
and is a first-order bot tell.
Sources: <https://www.researchgate.net/publication/19142358_The_Coordination_of_Arm_Movements_An_Experimentally_Confirmed_Mathematical_Model>,
<https://blog.crawlex.net/blog/mouse-path-fitts-law/>

### Path geometry — slight curvature, coupled to speed
Quadratic Bézier, control point offset perpendicular by
`dev_frac ∈ [0.01, 0.05] × D` (his clean approaches: path/D 1.01–1.15,
deviation small but never 0). Human hand paths are "approximately straight"
but never ruler-straight (Abend, Bizzi & Morasso 1982; Flash & Hogan 1985);
along curved segments, speed and curvature obey the two-thirds power law
(Lacquaniti, Terzuolo & Viviani 1983) — a single progress curve driving both
coordinates reproduces the coupling approximately, which is all a
frame-coalesced browser event stream preserves anyway.
Source: <https://blog.crawlex.net/blog/mouse-path-fitts-law/>

### Overshoot + corrective submovement
With session probability 0.35 (his: 1 of 3 clean bouts, ~5% overshoot), the
primary submovement aims *past* the landing point by 2–6% of D, pauses
30–90 ms, then a 90–220 ms corrective submovement settles onto the target.
This is Meyer et al.'s optimized-submovement structure — a fast, noisy
primary impulse plus an optional correction whose frequency rises with
primary velocity — and "overshoot then correct" is one of the named
features behavioural detectors extract.
Sources: <https://psycnet.apa.org/record/1988-31551-001>,
<https://www.empirium.io/blog/behavioral-biometrics-detection>

### Landing offset — never dead centre
Clicks land at target + Gaussian(σ=5.5 px) per axis. Vendor feature tables
put human click precision at 5–25 px from target centre and flag <3 px as
a bot tell; a bare `xdotool click x y` lands on the exact pixel every time.
Source: <https://www.empirium.io/blog/behavioral-biometrics-detection>

### Dwell and hold — the microstructure that failed us
Pre-click dwell: session base = 200 ms median × [0.8, 1.25], per-click
lognormal σ=0.35, clamp [60, 600] ms — his 100–500 ms. During the dwell the
driver emits ~1 px Ornstein-Uhlenbeck tremor moves (hand tremor is 1–3 px;
a frozen pointer is as unnatural as a teleporting one).
Button hold: session base ∈ [65, 100] ms, per-click jitter sd 12 ms, clamp
[35, 140] — his recorded 33–100 ms, against the <15 ms of `xdotool click`.
Hold ("click time") is an explicit per-action feature in the standard
mouse-dynamics pipelines (it exists only for point-and-click actions).
Sources: <https://deepwiki.com/ahlashkari/IMAPBotLyzer/6.3-mouse-feature-extraction>,
<https://www.empirium.io/blog/behavioral-biometrics-detection>

### Event density and segmentation
The driver emits a move point every 9–13 ms (session-fixed), so a single
approach produces 30–110 `mousemove` events — his approaches produced ~60
recorder samples at 30 Hz, i.e. a comparably dense stream — instead of the
single event of a teleport. Detector pipelines segment the stream into
mouse-move / point-and-click / drag-and-drop actions at button releases
and compute per-action statistics of velocity, acceleration, jerk,
curvature, angular change and pauses (the Balabit-dataset convention used
by Antal & Egyed-Zsigmond, who found ~10–20 actions are needed for
user-level authentication — a single entry click is scored on cruder
features, which is precisely the regime this generator targets).
Sources: <https://blog.crawlex.net/blog/mouse-movement-biometrics/>,
<https://techxplore.com/news/2018-10-mouse-dynamics-intrusion.amp>

### Session warm-up
`warm_up()` idles 0.8–2.5 s, then makes 1–2 short non-click hover moves
before anything is clicked. In the recorded session the page sat loaded,
he connected, moved, and only then clicked; in the failed runs the first
submit came off a pointer that had never moved. Findings hypothesis H3
(time-to-first-submit / interaction warm-up) is unproven but cheap to
honour, and a live move stream before the first POST is what his passing
run had and both failing runs lacked.

### Typing — PLACEHOLDER, not fitted to Gustavo
The CSV held pointer and buttons only; **no keystroke of his exists in the
data**, so `type_text` uses published population cadence and is labelled as
such in code and params: session base inter-key interval ∈ [115, 175] ms
with lognormal σ=0.32 (IKI distributions are lognormal — fast bursts,
cognitive pauses), +35 ms for same-finger bigrams (measured same-finger
penalty ≈ +42.8 ms in a 41.8k-test corpus; hand alternation is the norm),
×1.15 after space, ×1.25 at punctuation, 5% word-boundary thinking pauses
of 300–800 ms, and a real 70–120 ms key dwell via separate
keydown/keyup (population median key hold ≈ 104 ms). The detection signals
this addresses — zero/constant dwell, uniform flight time, superhuman
sustained speed — are the standard keystroke-dynamics tells. Fit this to
him properly before trusting it anywhere typing is actually scored.
Sources: <https://pydoll.tech/docs/deep-dive/fingerprinting/behavioral-fingerprinting/>,
<https://www.divsin.men/projects/AI/keyboard_optimizer>,
<https://archive.org/download/DTIC_ADA1034375/DTIC_ADA1034375.pdf> (Gentner 1981)

---

## 3. Mapping to the detection signals in the findings

| Findings signal | What the screen plausibly measures | Generator's answer |
|---|---|---|
| H1 — pointer kinematics at entry | mousemove count before first submit; trajectory length/curvature; velocity-profile shape | Warm-up moves + dense (9–13 ms) beta-bell Bézier approaches; 88–102 events before the first DOWN in dry-run vs 1 for bare xdotool |
| H2 — click microstructure | press duration; pre-click dwell; landing precision | Hold 65–100 ms base (his 33–100); dwell ~200 ms median with tremor; landing offset σ 5.5 px |
| H3 — time-to-first-submit / warm-up | elapsed interaction before first POST; prior MM actions | `warm_up()`: idle + hover moves before any click |
| H4 — verdict sticks to the sguid | (server-side; nothing client-side to do) | Out of scope — but it means the generator only has to survive the *entry*, matching the operational rule in the findings |
| H5 — confound (different study / burned sguid) | — | Untestable from here; the prospective test in the findings (fresh invite, synthetic entry first, recorder on) is the arbiter |
| H6 — keystroke dynamics | dead for entry (no typing before first Next) | `type_text` placeholder covers later pages only |

Net: the generator reproduces, within his measured ranges, every client-side
quantity the findings implicate — approach path 392–1120 px class movements
with continuous sampling, early-peaked velocity, overshoot/correction,
100–500 ms-class dwells, 33–100 ms-class holds — while the bare-xdotool
baseline fails all of them at once.

## 4. Known limits

* One sitting, seven clicks, VNC in the path, 33 ms quantization. Ranges
  are honest brackets, not tight fits.
* The beta-bell is a two-parameter stand-in for a sigma-lognormal sum; at
  browser event rates the difference is below the noise floor of what a
  page can observe, but a research-grade replica would use Plamondon's
  model directly.
* No scroll, drag, or touch behaviour is modelled (none was recorded, and
  the survey entry needs none).
* Live-mode pacing depends on xdotool subprocess latency (~3–8 ms/call on
  bruno-home) staying inside the 9–13 ms emit interval; on a loaded box,
  raise `emit_interval_ms` rather than letting points bunch.
