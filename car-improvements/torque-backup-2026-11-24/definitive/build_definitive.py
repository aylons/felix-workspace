#!/usr/bin/env python3
"""
Build the DEFINITIVE Torque Pro backup from Gustavo's second (tick-everything) backup.

Base:  ../second/torqueProFullBackup_2023-10-27_1430.zip  (80 logged PIDs, indexes 0-79)
Out:   torqueProFullBackup-DEFINITIVE.zip  (same directory as this script)

Only 4 entries are modified; every other entry is copied byte-for-byte, with the
original entry names (including the leading "/") and original entry order preserved.

  /torqueConf.dat                  - PID logging list pruned 80 -> 44, renumbered 0..43,
                                     every per-index field carried from the source entry.
  /vehicles/1791456691380.tdv      - tankCapacity 246.0517657 -> 40.0 (litres; UI = 10.6 US gal)
                                     displacement 1.6 -> 1.5
                                     fuelCost 0.3566322764983525 -> 0.9403 (per-litre storage;
                                       UI $/gal = value x 3.78541; $3.559/gal paid 2026-11-24)
                                     name (blank) -> "Fit 2015"
  /sharedPreferences               - logGSesnsors true -> false (G-sensor logging off).
                                     Nothing else touched. (File contains a credential;
                                     this script never prints values from it.)
  /torqueDial.dat                  - x/y position swap of dial0 (Accel) and dial17 (Fuel),
                                     putting the Fuel dial on screen 1.

Run:  python3 build_definitive.py           (build + self-check)
      python3 build_definitive.py --verify  (verify an existing definitive zip against base)
"""
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE_ZIP = HERE.parent / "second" / "torqueProFullBackup_2023-10-27_1430.zip"
OUT_ZIP = HERE / "torqueProFullBackup-DEFINITIVE.zip"

CONF_ENTRY = "/torqueConf.dat"
TDV_ENTRY = "/vehicles/1791456691380.tdv"
PREFS_ENTRY = "/sharedPreferences"
DIAL_ENTRY = "/torqueDial.dat"
MODIFIED = {CONF_ENTRY, TDV_ENTRY, PREFS_ENTRY, DIAL_ENTRY}

# ---------------------------------------------------------------- keep / drop --
# Source indexes (0-79 in the second backup's torqueConf.dat) to KEEP, in the
# order they will appear in the definitive file (grouped: ECU core, fuel,
# O2/lambda, GPS, internal integrators). Everything not listed here is dropped;
# see SETTINGS.md for the per-item reasons.
KEEP_SOURCE_INDEXES = [
    # --- standard Mode-01 ECU measurements ---
    26,  # Engine RPM
    22,  # Engine Coolant Temperature
    24,  # Engine Load
    25,  # Engine Load (Absolute)
    65,  # Throttle Position (Manifold)
    61,  # Relative Throttle Position
    0,   # Absolute Throttle Position B
    5,   # Accelerator Pedal Position D
    47,  # Intake Manifold Pressure
    51,  # Mass Air Flow Rate
    46,  # Intake Air Temperature
    66,  # Timing Advance
    12,  # Barometric pressure (from vehicle)
    62,  # Run time since engine start
    77,  # Voltage (Control Module)
    78,  # Voltage (OBD Adapter)
    20,  # EGR Commanded
    21,  # EGR Error
    27,  # Evap System Vapour Pressure
    32,  # Fuel Rail Pressure
    18,  # Distance travelled since codes cleared
    19,  # Distance travelled with MIL/CEL lit
    64,  # Speed (OBD)
    # --- fuel ---
    31,  # Fuel Level (From Engine ECU)
    29,  # Fuel flow rate/hour
    37,  # Fuel used (trip)            [Torque-internal]
    33,  # Fuel Remaining (Calculated) [Torque-internal]
    17,  # Distance to empty (Est.)    [Torque-internal]
    71,  # Trip Distance               [Torque-internal integrator]
    # --- fuel trim / O2 / lambda (all confirmed answering in HA 2026-11-24) ---
    35,  # Fuel Trim Bank 1 Short Term
    34,  # Fuel Trim Bank 1 Long Term
    36,  # Fuel trim {O2L:2}
    54,  # O2 Sensor1 Wide Range Current
    55,  # O2 {O2L:1} Wide Range Equivalence Ratio
    14,  # Commanded Equivalence Ratio (lambda)
    13,  # Catalyst Temperature (Bank 1, Sensor 1)
    8,   # Air Fuel Ratio (Measured)   [commanded AFR dropped - derivable from lambda]
    # --- GPS (phone-side, zero OBD polling cost) ---
    41,  # GPS Latitude
    42,  # GPS Longitude
    39,  # GPS Altitude
    40,  # GPS Bearing
    63,  # Speed (GPS)
    43,  # GPS Satellites
    38,  # GPS Accuracy
]

FIELD_PREFIXES = [
    "log_pid", "log_mode", "log_longPID", "log_header", "log_fullName",
    "log_shortName", "log_unit", "log_min", "log_max", "log_scale",
    "log_varType", "log_userpid", "log_rememberState", "log_pidUUIDa",
    "converted",
]
INDEXED_KEY = re.compile(r"^(" + "|".join(FIELD_PREFIXES) + r")(\d+)$")


def parse_properties(text):
    """Return (comment_lines, [(key, raw_value), ...]) preserving raw values exactly."""
    comments, pairs = [], []
    for line in text.split("\n"):
        if line.startswith("#"):
            comments.append(line)
        elif "=" in line:
            k, v = line.split("=", 1)
            pairs.append((k, v))
    return comments, pairs


def split_conf(pairs):
    globals_, entries = [], {}
    for k, v in pairs:
        m = INDEXED_KEY.match(k)
        if m:
            entries.setdefault(int(m.group(2)), {})[m.group(1)] = v
        else:
            globals_.append((k, v))
    return globals_, entries


def build_conf(src_text):
    comments, pairs = parse_properties(src_text)
    globals_, entries = split_conf(pairs)
    assert sorted(entries) == list(range(80)), "source indexes not 0..79"
    out = list(comments)
    out += [f"{k}={v}" for k, v in globals_]
    for new_i, src_i in enumerate(KEEP_SOURCE_INDEXES):
        fields = entries[src_i]
        for prefix in FIELD_PREFIXES:
            if prefix in fields:
                out.append(f"{prefix}{new_i}={fields[prefix]}")
    return "\n".join(out) + "\n"


def build_tdv(src_text):
    repl = {
        "tankCapacity": "40.0",
        "displacement": "1.5",
        "fuelCost": "0.9403",
        "name": "Fit 2015",
    }
    seen, out = set(), []
    for line in src_text.split("\n"):
        if "=" in line and not line.startswith("#"):
            k = line.split("=", 1)[0]
            if k in repl:
                line = f"{k}={repl[k]}"
                seen.add(k)
        out.append(line)
    assert seen == set(repl), f"tdv keys not all found: {set(repl) - seen}"
    return "\n".join(out)


def build_prefs(src_text):
    old = "logGSesnsors=class java.lang.Boolean|true"
    new = "logGSesnsors=class java.lang.Boolean|false"
    assert src_text.count(old) == 1, "logGSesnsors line not found exactly once"
    return src_text.replace(old, new)


def build_dial(src_text):
    # swap the x/y positions of dial0 (Accel) and dial17 (Fuel) only
    vals = {}
    for line in src_text.split("\n"):
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            if k in ("x0", "y0", "x17", "y17"):
                vals[k] = v
    assert len(vals) == 4, f"dial position keys missing: {vals.keys()}"
    swap = {"x0": vals["x17"], "x17": vals["x0"], "y0": vals["y17"], "y17": vals["y0"]}
    out = []
    for line in src_text.split("\n"):
        if "=" in line and not line.startswith("#"):
            k = line.split("=", 1)[0]
            if k in swap:
                line = f"{k}={swap[k]}"
        out.append(line)
    return "\n".join(out)


BUILDERS = {CONF_ENTRY: build_conf, TDV_ENTRY: build_tdv,
            PREFS_ENTRY: build_prefs, DIAL_ENTRY: build_dial}


def build():
    with zipfile.ZipFile(BASE_ZIP) as zb:
        infos = zb.infolist()
        payloads = {}
        for info in infos:
            data = zb.read(info.filename)
            if info.filename in BUILDERS:
                data = BUILDERS[info.filename](data.decode("utf-8")).encode("utf-8")
            payloads[info.filename] = data
    with zipfile.ZipFile(OUT_ZIP, "w", zipfile.ZIP_DEFLATED) as zo:
        for info in infos:
            ni = zipfile.ZipInfo(info.filename, date_time=info.date_time)
            ni.compress_type = info.compress_type
            ni.external_attr = info.external_attr
            ni.internal_attr = info.internal_attr
            ni.create_system = info.create_system
            zo.writestr(ni, payloads[info.filename])
    print(f"built {OUT_ZIP} ({OUT_ZIP.stat().st_size} bytes)")


# -------------------------------------------------------------------- verify --
def verify():
    problems = []
    with zipfile.ZipFile(BASE_ZIP) as zb, zipfile.ZipFile(OUT_ZIP) as zo:
        bn, on = zb.namelist(), zo.namelist()
        print(f"entries: base={len(bn)} definitive={len(on)}")
        if bn != on:
            problems.append("entry name/order mismatch")
            for i, (a, b) in enumerate(zip(bn, on)):
                if a != b:
                    print(f"  first mismatch at {i}: base={a!r} def={b!r}")
                    break
        else:
            print("entry names + order: IDENTICAL (incl. leading '/')")
        differ = [n for n in bn if zb.read(n) != zo.read(n)]
        print(f"entries differing from base: {differ}")
        if set(differ) != MODIFIED:
            problems.append(f"unexpected differing entries: {set(differ) ^ MODIFIED}")

        # torqueConf checks
        _, src_pairs = parse_properties(zb.read(CONF_ENTRY).decode("utf-8"))
        _, src_entries = split_conf(src_pairs)
        _, new_pairs = parse_properties(zo.read(CONF_ENTRY).decode("utf-8"))
        _, new_entries = split_conf(new_pairs)
        idx = sorted(new_entries)
        print(f"definitive PID count: {len(idx)}")
        if idx != list(range(len(idx))):
            problems.append("new indexes not contiguous 0..N-1")
        names = [new_entries[i]["log_fullName"] for i in idx]
        expected = [src_entries[s]["log_fullName"] for s in KEEP_SOURCE_INDEXES]
        if names != expected:
            problems.append("keep-list names/order mismatch")
        else:
            print("keep-list names: EXACT match with intended list")
        pids = [(new_entries[i]["log_pid"], new_entries[i]["log_mode"]) for i in idx]
        if len(set(pids)) != len(pids):
            problems.append("duplicate (pid,mode) pairs")
        else:
            print("duplicate (pid,mode) pairs: none")
        for new_i, src_i in enumerate(KEEP_SOURCE_INDEXES):
            if set(new_entries[new_i]) != set(src_entries[src_i]):
                problems.append(f"field set differs at new {new_i} (src {src_i})")
            for f, v in src_entries[src_i].items():
                if new_entries[new_i][f] != v:
                    problems.append(f"value changed at new {new_i} field {f}")
        print("per-index field sets + values: carried unchanged from source entries")

        # tdv checks
        tdv = dict(parse_properties(zo.read(TDV_ENTRY).decode("utf-8"))[1])
        for k, want in [("tankCapacity", "40.0"), ("displacement", "1.5"),
                        ("fuelCost", "0.9403"), ("name", "Fit 2015")]:
            print(f"tdv {k} = {tdv.get(k)} (want {want})")
            if tdv.get(k) != want:
                problems.append(f"tdv {k} wrong")

        # prefs: exactly one line differs
        a = zb.read(PREFS_ENTRY).decode("utf-8").split("\n")
        b = zo.read(PREFS_ENTRY).decode("utf-8").split("\n")
        diff = [(x, y) for x, y in zip(a, b) if x != y]
        print(f"sharedPreferences differing lines: {len(diff)} "
              f"(logGSesnsors true->false: "
              f"{len(diff) == 1 and 'logGSesnsors' in diff[0][0]})")
        if not (len(diff) == 1 and "logGSesnsors" in diff[0][0]):
            problems.append("sharedPreferences diff unexpected")

        # dial: exactly the 4 position lines differ
        a = zb.read(DIAL_ENTRY).decode("utf-8").split("\n")
        b = zo.read(DIAL_ENTRY).decode("utf-8").split("\n")
        dkeys = [x.split("=", 1)[0] for x, y in zip(a, b) if x != y]
        print(f"torqueDial differing lines: {sorted(dkeys)}")
        if sorted(dkeys) != ["x0", "x17", "y0", "y17"]:
            problems.append("dial diff unexpected")

    if problems:
        print("PROBLEMS:", *problems, sep="\n  - ")
        return 1
    print("VERIFICATION: ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    if "--verify" in sys.argv:
        sys.exit(verify())
    build()
    sys.exit(verify())
