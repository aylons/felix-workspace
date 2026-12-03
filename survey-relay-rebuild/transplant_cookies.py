#!/usr/bin/env python3
"""Transplant ONLY the Alchemer/Accelerant session cookies from Gustavo's
desktop Firefox cookies.sqlite into the relay profile's cookies.sqlite.

Usage: transplant_cookies.py <source cookies.sqlite> <relay profile dir>

- Reads moz_cookies rows whose host matches alchemer.com or
  accelerantresearch.com from the source.
- Inserts/replaces them in <relay profile dir>/cookies.sqlite (Firefox must
  be closed on the relay profile).
- Prints host + name + expiry for each transplanted row (NEVER the value).
The caller is responsible for deleting the source file afterwards.
"""
import sqlite3, sys, shutil, os

SRC = sys.argv[1]
PROFILE = sys.argv[2]
DST = os.path.join(PROFILE, "cookies.sqlite")

src = sqlite3.connect(f"file:{SRC}?mode=ro", uri=True)
rows = src.execute(
    "SELECT host, name, value, path, expiry, isSecure, isHttpOnly, "
    "inBrowserElement, sameSite, rawSameSite, schemeMap "
    "FROM moz_cookies WHERE host LIKE '%alchemer%' OR host LIKE '%accelerant%'"
).fetchall()
src.close()
print(f"source rows matched: {len(rows)}")
for r in rows:
    print(f"  host={r[0]} name={r[1]} expiry={r[4]} secure={r[5]} httpOnly={r[6]}")

if not rows:
    sys.exit("NO MATCHING COOKIES - transplant would be empty, aborting")

if os.path.exists(DST):
    shutil.copy2(DST, DST + ".bak-pretransplant")
dst = sqlite3.connect(DST)
cols = ("host, name, value, path, expiry, isSecure, isHttpOnly, "
        "inBrowserElement, sameSite, rawSameSite, schemeMap")
for r in rows:
    dst.execute(f"DELETE FROM moz_cookies WHERE host=? AND name=? AND path=?",
                (r[0], r[1], r[3]))
    dst.execute(f"INSERT INTO moz_cookies ({cols}) VALUES (?,?,?,?,?,?,?,?,?,?,?)", r)
dst.commit()
n = dst.execute(
    "SELECT COUNT(*) FROM moz_cookies WHERE host LIKE '%alchemer%' OR host LIKE '%accelerant%'"
).fetchone()[0]
dst.close()
print(f"relay profile now holds {n} alchemer/accelerant cookie rows")
print("TRANSPLANT_OK")
