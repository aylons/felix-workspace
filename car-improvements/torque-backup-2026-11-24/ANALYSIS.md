# Torque Pro full backup — analysis (2026-11-24, investigation only, NOTHING uploaded back)

Source: Dropbox /GNB/Technical/torqueProFullBackup.zip — 986,272 bytes, client_modified 2026-11-24T13:05:42Z.
Local original (untouched): original/torqueProFullBackup.zip, sha256 b2b80818778823712a59c7d52cff4f79b30368247e56955a4a58c076901c7163
Technical contained exactly that one file.

## Structure (zip, 67 entries, ~30.9 MB uncompressed; bulk is logs)
- torqueConf.dat (3,608 B) — ASCII Java-properties: the LOGGING/UPLOAD PID selection (log_pid0..10)
- torqueDial.dat (6,034 B) — ASCII properties: dashboard dials 0..17 (positions by x/y, 7 screens)
- sharedPreferences (4,906 B) — ASCII, `key=class java.lang.X|value`. Contains uploadUrl=https://home.aylons.com/api/torque, httpsBearerEnabled=true, uploadToServer=true, loggingEmail=aylons@Gmail.com, logGSesnsors=true, celsius=false/mph. **Contains the HA bearer token in plain text — do not share this backup publicly.**
- vehicles/1791456691380.tdv (637 B) — ASCII vehicle profile (only profile; name empty)
- dashboards/ — EMPTY (no exported .dash; dashboard lives only in torqueDial.dat)
- tripLogs/ (12 trips, profile.properties + trackLog.csv), torqueLogs/ (11 CSVs, Oct 9 – Nov 24)

## Findings
- Logging selection is only 11 PIDs: AFR commanded, AFR measured, Distance-to-empty, **Fuel Level PID 47 = 0x2F (mode 1)**, Fuel Remaining (calc), GPS alt/bearing/lat/long/speed, Speed OBD (13).
- **RPM (0x0C=12) and Coolant (0x05=5) are NOT in the logging list** — they exist only as dashboard dials (dial1/dial12 Revs, dial5 Coolant). That is why HA rpm/coolant are unavailable: web upload follows the log list.
- Fuel Level IS logged and works in CSVs (Oct logs plausible; 2026-11-24 gas-station log 17.3–18.8%, matching the 16.86% screenshot). Nov 20 anomaly: one file all-zero fuel, the main evening file 30% zero rows — intermittent, not a missing PID.
- Vehicle profile is broken for calculated values: tankCapacity=246.0517657 (Fit = 40 L per spec), displacement=1.6, weight=1400, lastMPG=555088 — hence Fuel Remaining (calc) sits stuck at ~43–47% in every CSV and Distance-to-empty reads ~811 miles. ECU fuel % is unaffected.
- Dashboard (torqueDial.dat): 18 dials incl. junk (0-60, 0-100, 1/4m, 1/8m, HP, Boost on an NA car, Accel). Fuel dial17 (HalfMeter, PID 47, 0–100%) sits on a later screen (x=2444,y=1378); screen 1 has Accel/Revs/Throttle/Speed/Boost/Coolant.

## Proposed edited copy (LOCAL ONLY, unverified, do not restore yet)
edited-proposed/ + torqueProFullBackup-PROPOSED.zip (962 KB):
- torqueConf.dat: appended 18 standard Mode-01 PIDs (indexes 11–28, fields modelled on the in-file fuel/speed exemplars) → 29 logged PIDs: Engine Load 4, Coolant 5, STFT B1 6, LTFT B1 7, MAP 11, RPM 12, Timing 14, Intake Air 15, MAF 16, Throttle 17, O2 B1S1 20, Runtime 31, Dist-with-MIL 33, Dist-since-clear 49, Barometric 51, Catalyst Temp 60, Control Module Voltage 66, Ambient 70.
- vehicles/*.tdv: tankCapacity 246.0517657 → 40.0 — **unit assumption (litres) UNVERIFIED; confirm what the profile UI shows before restoring.**
- sharedPreferences: logGSesnsors true → false (accel axes off, per curated OFF list).
- edited-proposed-dashboard-variant/torqueDial.dat (separate, NOT in the proposed zip): only change is swapping x/y of dial0 (Accel) and dial17 (Fuel), putting Fuel on screen 1 alongside Revs/Speed/Coolant/Throttle.
- NOT included, honestly: Torque-internal (0xff…) PIDs for Fuel Flow, Fuel Used (trip), Trip Distance, instant/trip MPG — their internal IDs are not discoverable from this backup and were not invented. Add those in-app, or obtain Torque's PID database first.
- Known structural difference: proposed zip entry names lack the original's leading "/" (Python zipfile stripped it). Fix/verify before any restore attempt.
- No checksum/signature was found in any config file; all config is plain text, so offline editing is format-feasible — but restore-ability is UNPROVEN until tested on the phone with the original zip kept as rollback.
