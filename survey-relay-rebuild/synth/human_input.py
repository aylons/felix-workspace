#!/usr/bin/env python3
"""
human_input.py -- synthetic X11 input with ONE human's motor personality.

Built for the survey-relay work (see ../findings-2026-11-30.md): Alchemer's
entry screen reads the input event stream, and a teleporting xdotool click
(~0 ms hold, no approach path) was terminated at the first submit twice,
while Gustavo's hand-driven entry passed. This driver generates input that
behaves like *Gustavo on one occasion*:

  * A Personality is sampled ONCE per session from the parameter
    distributions fitted to his recorded pointer data (fitted_params.json,
    segment 2026-11-30 22:05-22:09:30 UTC) and then held constant, so the
    whole session is self-consistent -- one person, one sitting, not a
    per-click dice roll that averages into nobody.
  * Movement follows the aimed-movement literature: Fitts's-law timing
    (Shannon form), a skewed bell velocity profile (minimum-jerk family,
    Flash & Hogan 1985; peak shifted early as in his recordings and in
    Plamondon's sigma-lognormal picture), a slightly curved Bezier path,
    and -- with his fitted probability -- an overshoot + corrective
    submovement (Meyer et al. 1988, optimized-submovement model).
  * Clicks carry his microstructure: a pre-click dwell (~200 ms median)
    with 1 px hand tremor, and a button hold drawn around his recorded
    33-100 ms (vs the ~0 ms of a bare `xdotool click`).
  * Typing uses published human cadence (lognormal inter-key intervals,
    same-finger-bigram penalty, word-boundary pauses). It is a PLACEHOLDER:
    the recording held no keystrokes, so typing is NOT fitted to Gustavo.

Live mode drives X11 through xdotool subprocess calls (same tool the relay
already uses; each mousemove is one call, ~3-8 ms, inside the 9-13 ms emit
interval). Dry-run mode touches nothing: it prints the planned event stream
with timings.

Usage:
    python3 human_input.py --dry-run --seed 42 demo     # print a demo stream
    python3 human_input.py --seed 42 personality        # print sampled JSON

Library:
    from human_input import new_session
    s = new_session(seed=1234)          # samples one Personality
    s.warm_up()                         # entry behaviour: idle + hover moves
    s.click(645, 885, target_w=62)      # the survey's Next button
    s.click(197, 350, target_w=20)      # a radio button
    s.type_text("42")                   # an answer field

Stdlib only. No network. Never opens a survey by itself.
"""

import argparse
import json
import math
import os
import random
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PARAMS_PATH = os.path.join(HERE, "fitted_params.json")

# Fallback copy of fitted_params.json -> generator_params (kept in sync with
# the fit of 2026-11-30; the JSON file wins when present).
EMBEDDED_GENERATOR_PARAMS = {
    "fitts_a_s": {"session_uniform": [0.08, 0.20]},
    "fitts_b_s_per_bit": {"session_uniform": [0.13, 0.22]},
    "mt_lognormal_sigma": 0.18, "mt_min_s": 0.16, "default_target_w_px": 48,
    "velocity_peak_frac": {"session_uniform": [0.30, 0.46]},
    "profile_concentration": {"session_uniform": [3.6, 4.6]},
    "bezier_dev_frac": {"session_uniform": [0.01, 0.05]},
    "overshoot_prob": 0.35, "overshoot_frac": {"per_move_uniform": [0.02, 0.06]},
    "correction_pause_ms": {"per_move_uniform": [30, 90]},
    "correction_dur_ms": {"per_move_uniform": [90, 220]},
    "landing_offset_sigma_px": 5.5,
    "dwell_median_ms": 200, "dwell_session_mult": {"session_uniform": [0.8, 1.25]},
    "dwell_lognormal_sigma": 0.35, "dwell_clamp_ms": [60, 600],
    "hold_base_ms": {"session_uniform": [65, 100]},
    "hold_jitter_sd_ms": 12, "hold_clamp_ms": [35, 140],
    "emit_interval_ms": {"session_uniform": [9, 13]},
    "tremor_sigma_px": 0.7,
    "action_gap_median_s": 1.0, "action_gap_lognormal_sigma": 0.6,
    "action_gap_clamp_s": [0.25, 4.0],
    "warmup_idle_s": {"session_uniform": [0.8, 2.5]},
    "typing_PLACEHOLDER_not_fitted": {
        "base_iki_ms": {"session_uniform": [115, 175]},
        "iki_lognormal_sigma": 0.32, "same_finger_bigram_add_ms": 35,
        "space_mult": 1.15, "punct_mult": 1.25, "think_pause_prob": 0.05,
        "think_pause_ms": {"per_event_uniform": [300, 800]},
        "key_dwell_ms": {"per_key_uniform": [70, 120]},
    },
}


def load_generator_params(path=None):
    """Read generator_params from fitted_params.json; fall back to embedded."""
    p = path or DEFAULT_PARAMS_PATH
    try:
        with open(p) as f:
            return json.load(f)["generator_params"]
    except (OSError, KeyError, ValueError):
        return EMBEDDED_GENERATOR_PARAMS


def _u(rng, spec, key):
    """Uniform draw from a fitted range spec: {<scope>_uniform: [lo, hi]}.
    The scope word (session / per_move / per_event / per_key) documents WHEN
    the value is drawn; the draw itself is the same."""
    (lo, hi), = spec[key].values()
    return rng.uniform(lo, hi)


class Personality:
    """One sitting of one person: every parameter sampled once, then fixed.

    Ranges come from fitted_params.json (Gustavo, 2026-11-30 recording) with
    literature anchors where his sample is thin (see MODEL.md).
    """

    def __init__(self, params, rng):
        g = params
        self.fitts_a = _u(rng, g, "fitts_a_s")            # s, Fitts intercept
        self.fitts_b = _u(rng, g, "fitts_b_s_per_bit")    # s/bit, Fitts slope
        self.mt_sigma = g["mt_lognormal_sigma"]
        self.mt_min = g["mt_min_s"]
        self.peak_frac = _u(rng, g, "velocity_peak_frac")  # velocity peak position
        self.concentration = _u(rng, g, "profile_concentration")
        self.dev_frac = _u(rng, g, "bezier_dev_frac")      # path curvature / D
        self.overshoot_prob = g["overshoot_prob"]
        self.dwell_base_ms = g["dwell_median_ms"] * _u(rng, g, "dwell_session_mult")
        self.dwell_sigma = g["dwell_lognormal_sigma"]
        self.dwell_clamp = g["dwell_clamp_ms"]
        self.hold_base_ms = _u(rng, g, "hold_base_ms")
        self.hold_sd = g["hold_jitter_sd_ms"]
        self.hold_clamp = g["hold_clamp_ms"]
        self.emit_ms = _u(rng, g, "emit_interval_ms")
        self.tremor_sigma = g["tremor_sigma_px"]
        self.gap_median_s = g["action_gap_median_s"]
        self.gap_sigma = g["action_gap_lognormal_sigma"]
        self.gap_clamp = g["action_gap_clamp_s"]
        self.warmup_idle_s = _u(rng, g, "warmup_idle_s")
        t = g["typing_PLACEHOLDER_not_fitted"]             # NOT fitted to him
        self.type_iki_ms = _u(rng, t, "base_iki_ms")
        self.type_sigma = t["iki_lognormal_sigma"]
        self.type_sfb_ms = t["same_finger_bigram_add_ms"]
        self.type_space_mult = t["space_mult"]
        self.type_punct_mult = t["punct_mult"]
        self.type_think_prob = t["think_pause_prob"]

    def as_dict(self):
        return {k: (round(v, 3) if isinstance(v, float) else v)
                for k, v in sorted(self.__dict__.items())}


# --- trajectory maths ---------------------------------------------------------

def _beta_progress(alpha, beta, grid=240):
    """Cumulative integral of the beta-shaped velocity profile.

    v(tau) ~ tau^(alpha-1) (1-tau)^(beta-1); peak at (alpha-1)/(alpha+beta-2).
    Minimum-jerk (Flash & Hogan) velocity 30 tau^2 (1-tau)^2 is alpha=beta=3;
    Gustavo's peaks sit earlier than mid-move, so alpha < beta.
    Returns a lookup: progress(tau) in [0,1]."""
    ws = []
    for i in range(grid + 1):
        tau = i / grid
        if tau in (0.0, 1.0):
            ws.append(0.0)
        else:
            ws.append(tau ** (alpha - 1) * (1 - tau) ** (beta - 1))
    cum, total = [0.0], 0.0
    for i in range(1, grid + 1):
        total += 0.5 * (ws[i] + ws[i - 1]) / grid
        cum.append(total)
    return [c / total for c in cum], grid


def _bezier(p0, ctrl, p1, s):
    a = (1 - s) ** 2
    b = 2 * (1 - s) * s
    c = s ** 2
    return (a * p0[0] + b * ctrl[0] + c * p1[0],
            a * p0[1] + b * ctrl[1] + c * p1[1])


# QWERTY finger columns (for the same-finger-bigram typing penalty).
_FINGERS = ["qaz", "wsx", "edc", "rfvtgb", "yhnujm", "ik,", "ol.", "p;/"]
_FINGER_OF = {ch: i for i, group in enumerate(_FINGERS) for ch in group}

# xdotool keysyms for characters that are not their own keysym.
_KEYSYM = {" ": "space", ".": "period", ",": "comma", "-": "minus",
           "'": "apostrophe", "@": "at", "/": "slash", ";": "semicolon",
           "!": "exclam", "?": "question", "_": "underscore"}


class HumanInput:
    """Drives (or, in dry-run, plans) one session of synthetic input."""

    def __init__(self, personality, rng, dry_run=False, start=None):
        self.p = personality
        self.rng = rng
        self.dry_run = dry_run
        self.events = []            # dry-run transcript / live audit log
        self.clock_ms = 0.0         # virtual clock (dry-run); live uses wall
        self._t0 = time.monotonic()
        if start is not None:
            self.pos = (float(start[0]), float(start[1]))
        elif dry_run:
            self.pos = (960.0, 540.0)   # Xvfb centre: where the recording sat
        else:
            self.pos = self._query_pos()
        # velocity-profile lookup for this personality (built once)
        c = self.p.concentration
        alpha = 1 + c * self.p.peak_frac
        beta = 1 + c * (1 - self.p.peak_frac)
        self._prog, self._grid = _beta_progress(alpha, beta)
        self._tremor = [0.0, 0.0]       # OU tremor state

    # -- low-level emission ----------------------------------------------------

    def _now_ms(self):
        return self.clock_ms if self.dry_run else (time.monotonic() - self._t0) * 1000

    def _sleep_ms(self, ms):
        if ms <= 0:
            return
        if self.dry_run:
            self.clock_ms += ms
        else:
            time.sleep(ms / 1000.0)

    def _x(self, *args):
        if self.dry_run:
            return
        subprocess.run(["xdotool", *args], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def _query_pos(self):
        out = subprocess.run(["xdotool", "getmouselocation", "--shell"],
                             check=True, capture_output=True, text=True).stdout
        vals = dict(line.split("=", 1) for line in out.strip().splitlines()
                    if "=" in line)
        return (float(vals["X"]), float(vals["Y"]))

    def _emit_move(self, x, y, note=""):
        self.pos = (float(x), float(y))
        self.events.append((self._now_ms(), "MOVE", (round(x), round(y)), note))
        self._x("mousemove", str(round(x)), str(round(y)))

    def _emit_down(self, button=1):
        self.events.append((self._now_ms(), "DOWN", button, ""))
        self._x("mousedown", str(button))

    def _emit_up(self, button=1):
        self.events.append((self._now_ms(), "UP", button, ""))
        self._x("mouseup", str(button))

    def _emit_key(self, keysym, down):
        kind = "KEYDOWN" if down else "KEYUP"
        self.events.append((self._now_ms(), kind, keysym, ""))
        self._x("keydown" if down else "keyup", keysym)

    def _tremor_step(self):
        # Ornstein-Uhlenbeck hand tremor: correlated, ~1 px, never a jump.
        for i in (0, 1):
            self._tremor[i] = 0.72 * self._tremor[i] + \
                self.rng.gauss(0, self.p.tremor_sigma * 0.7)
        return self._tremor

    # -- movement planning ------------------------------------------------------

    def _movement_time(self, dist, target_w):
        """Fitts's law, Shannon form: MT = a + b * log2(D/W + 1), lognormal
        per-move jitter, floored -- his short clean bouts sit in this band."""
        id_bits = math.log2(dist / max(target_w, 1) + 1)
        mt = (self.p.fitts_a + self.p.fitts_b * id_bits) * \
            math.exp(self.rng.gauss(0, self.p.mt_sigma))
        return max(mt, self.p.mt_min)

    def _path_points(self, p1, dur_s):
        """Sample one aimed submovement from self.pos to p1 over dur_s.

        Geometry: quadratic Bezier, control point pushed perpendicular by
        dev_frac * D (his paths curve a little; detectors measure exactly
        this deviation-from-chord). Timing: the session's beta-bell progress
        curve. Points are emitted every emit_ms with interval jitter."""
        p0 = self.pos
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        dist = math.hypot(dx, dy)
        if dist < 2:
            return []
        perp = (-dy / dist, dx / dist)
        side = 1 if self.rng.random() < 0.5 else -1
        dev = side * self.p.dev_frac * dist
        ctrl = (p0[0] + dx / 2 + perp[0] * dev, p0[1] + dy / 2 + perp[1] * dev)
        pts = []
        t = 0.0
        while t < dur_s:
            tau = min(t / dur_s, 1.0)
            fi = tau * self._grid
            lo = int(fi)
            frac = fi - lo
            s = self._prog[lo] * (1 - frac) + \
                self._prog[min(lo + 1, self._grid)] * frac
            x, y = _bezier(p0, ctrl, p1, s)
            tr = self._tremor_step()
            pts.append((t * 1000, x + tr[0], y + tr[1]))
            t += (self.p.emit_ms * self.rng.uniform(0.85, 1.15)) / 1000.0
        pts.append((dur_s * 1000, p1[0], p1[1]))
        return pts

    def _drive_path(self, p1, dur_s):
        """Emit a planned submovement, sleeping the inter-point deltas
        (virtual clock in dry-run, wall clock live)."""
        pts = self._path_points(p1, dur_s)
        last = 0.0
        for dt_ms, x, y in pts:
            self._sleep_ms(dt_ms - last)
            last = dt_ms
            self._emit_move(x, y)

    # -- public actions -----------------------------------------------------------

    def warm_up(self):
        """Entry behaviour (findings H3): the page sat loaded while he
        connected, looked, and only then clicked. Idle, then one or two
        short non-click hover moves -- a live mousemove stream exists
        before the first submit, exactly what the bare relay lacked."""
        idle = self.p.warmup_idle_s * 1000
        self.events.append((self._now_ms(), "IDLE", round(idle), "warm-up"))
        self._sleep_ms(idle)
        for _ in range(self.rng.choice([1, 1, 2])):
            ang = self.rng.uniform(0, 2 * math.pi)
            d = self.rng.uniform(60, 260)
            tx = min(max(self.pos[0] + d * math.cos(ang), 5), 1915)
            ty = min(max(self.pos[1] + d * math.sin(ang), 5), 1075)
            self._drive_path((tx, ty), self._movement_time(d, 120))
            self._sleep_ms(self.rng.uniform(150, 600))

    def move_to(self, x, y, target_w=None):
        """Aimed hover move to (x, y); no click, no landing offset."""
        w = target_w or load_generator_params()["default_target_w_px"]
        dist = math.hypot(x - self.pos[0], y - self.pos[1])
        self._drive_path((float(x), float(y)), self._movement_time(dist, w))

    def click(self, x, y, button=1, target_w=None):
        """One point-and-click action in his microstructure:
        approach (sometimes overshooting, then correcting, per Meyer et
        al.'s optimized-submovement model and his fitted 0.35 rate) ->
        dwell with tremor -> press -> his hold duration -> release.
        The pointer lands offset from the exact target centre (Gaussian,
        sigma 5.5 px): detectors flag dead-centre clicks, and his hand
        does not produce them."""
        g = load_generator_params()
        w = target_w or g["default_target_w_px"]
        sigma = g["landing_offset_sigma_px"]
        land = (x + self.rng.gauss(0, sigma), y + self.rng.gauss(0, sigma))
        dist = math.hypot(land[0] - self.pos[0], land[1] - self.pos[1])
        mt = self._movement_time(dist, w)
        if dist > 60 and self.rng.random() < self.p.overshoot_prob:
            ux, uy = (land[0] - self.pos[0]) / dist, (land[1] - self.pos[1]) / dist
            ofrac = _u(self.rng, g, "overshoot_frac")
            over = (land[0] + ux * ofrac * dist, land[1] + uy * ofrac * dist)
            self._drive_path(over, mt * 0.82)
            self._sleep_ms(_u(self.rng, g, "correction_pause_ms"))
            self._drive_path(land, _u(self.rng, g, "correction_dur_ms") / 1000.0)
        else:
            self._drive_path(land, mt)
        # dwell: pointer rests on target, tremor keeps a faint event stream
        dwell = min(max(self.p.dwell_base_ms *
                        math.exp(self.rng.gauss(0, self.p.dwell_sigma)),
                        self.p.dwell_clamp[0]), self.p.dwell_clamp[1])
        self.events.append((self._now_ms(), "DWELL", round(dwell), ""))
        end = self._now_ms() + dwell
        while self._now_ms() < end - 30:
            self._sleep_ms(self.rng.uniform(25, 60))
            tr = self._tremor_step()
            self._emit_move(land[0] + tr[0] * 1.4, land[1] + tr[1] * 1.4,
                            "tremor")
        self._sleep_ms(max(0.0, end - self._now_ms()))
        # press + hold: his recorded 33-100 ms, never the ~0 ms of xdotool click
        hold = min(max(self.rng.gauss(self.p.hold_base_ms, self.p.hold_sd),
                       self.p.hold_clamp[0]), self.p.hold_clamp[1])
        self._emit_down(button)
        self._sleep_ms(hold)
        self._emit_up(button)
        self.events.append((self._now_ms(), "HOLD", round(hold), ""))

    def action_gap(self):
        """Pause between actions (reading/deciding): lognormal, median ~1 s,
        matching his release->next-press gaps of 0.3-3.5 s."""
        gap = self.p.gap_median_s * math.exp(self.rng.gauss(0, self.p.gap_sigma))
        gap = min(max(gap, self.p.gap_clamp[0]), self.p.gap_clamp[1])
        self.events.append((self._now_ms(), "IDLE", round(gap * 1000), "gap"))
        self._sleep_ms(gap * 1000)

    def type_text(self, s):
        """Type with published human cadence -- PLACEHOLDER, not fitted to
        Gustavo (the recording held no keystrokes). Lognormal inter-key
        intervals around the session base, +35 ms same-finger bigrams,
        slower space/punctuation, occasional word-boundary thinking pause,
        and a real key dwell via separate keydown/keyup (xdotool `type`
        with a fixed --delay is exactly the uniform cadence detectors flag)."""
        g = load_generator_params()["typing_PLACEHOLDER_not_fitted"]
        prev = None
        for ch in s:
            if prev is not None:
                iki = self.p.type_iki_ms * \
                    math.exp(self.rng.gauss(0, self.p.type_sigma))
                if _FINGER_OF.get(prev) is not None and \
                        _FINGER_OF.get(prev) == _FINGER_OF.get(ch):
                    iki += self.p.type_sfb_ms
                if ch == " ":
                    iki *= self.p.type_space_mult
                elif ch in ".,;!?":
                    iki *= self.p.type_punct_mult
                if prev == " " and self.rng.random() < self.p.type_think_prob:
                    iki += _u(self.rng, g, "think_pause_ms")
                self._sleep_ms(iki)
            keysym = _KEYSYM.get(ch, ch)
            self._emit_key(keysym, True)
            self._sleep_ms(_u(self.rng, g, "key_dwell_ms"))
            self._emit_key(keysym, False)
            prev = ch


def new_session(seed=None, dry_run=False, start=None, params_path=None):
    """Session entry point: sample ONE Personality and return its driver.
    Same seed -> same personality -> same style of stream (reproducible
    tests); different seed -> another plausible sitting of the same man."""
    rng = random.Random(seed)
    personality = Personality(load_generator_params(params_path), rng)
    return HumanInput(personality, rng, dry_run=dry_run, start=start)


# --- demo / CLI -----------------------------------------------------------------

def _fmt_events(events):
    lines = []
    for t, kind, data, note in events:
        lines.append(f"+{t:9.1f} ms  {kind:8s} {data} {note}".rstrip())
    return lines


def run_demo(seed):
    s = new_session(seed=seed, dry_run=True)
    print("# personality (sampled once for this session):")
    print(json.dumps(s.p.as_dict(), indent=1))
    s.warm_up()
    s.click(645, 885, target_w=62)          # survey Next button
    s.action_gap()
    s.click(197, 350, target_w=20)          # referral radio: No
    s.action_gap()
    s.click(290, 307, target_w=110)         # age field
    s.type_text("42")
    lines = _fmt_events(s.events)
    print(f"# event stream ({len(lines)} events):")
    for line in lines:
        print(line)
    moves = sum(1 for e in s.events if e[1] == "MOVE")
    holds = [e[2] for e in s.events if e[1] == "HOLD"]
    dwells = [e[2] for e in s.events if e[1] == "DWELL"]
    print("# summary vs his recorded ranges (findings-2026-11-30.md):")
    print(f"#   mousemove events before first DOWN : "
          f"{next(i for i, e in enumerate(s.events) if e[1] == 'DOWN')} "
          f"(his: ~60 samples pre-click; bare xdotool: 1)")
    print(f"#   total MOVE events                  : {moves}")
    print(f"#   click holds ms                     : {holds} (his: 33-100)")
    print(f"#   pre-click dwells ms                : {dwells} (his: 100-500)")
    print(f"#   total planned duration             : {s.clock_ms/1000:.1f} s")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--dry-run", action="store_true",
                    help="print the planned event stream; touch no X server")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--params", default=None, help="fitted_params.json path")
    ap.add_argument("command", choices=["demo", "personality"])
    args = ap.parse_args(argv)
    if args.command == "personality":
        s = new_session(seed=args.seed, dry_run=True, params_path=args.params)
        print(json.dumps(s.p.as_dict(), indent=1))
    else:
        if not args.dry_run:
            print("demo without --dry-run would drive the live X display; "
                  "refusing. Use --dry-run, or import as a library.",
                  file=sys.stderr)
            return 2
        run_demo(args.seed)
    return 0


if __name__ == "__main__":
    sys.exit(main())
