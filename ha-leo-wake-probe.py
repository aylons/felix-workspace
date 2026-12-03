import os, json, urllib.request
from datetime import datetime, timezone, timedelta

BASE = "http://100.90.175.98:8123"
with open("/home/aylons/.config/ha-mcp/token") as f:
    TOKEN = f.read().strip()
CST = timezone(timedelta(hours=-6))
ENTS = ["script.leo_wake_up_15min", "light.leo_light", "media_player.leo_room_pink_echo", "cover.leo_window_curtain"]

def get(path):
    req = urllib.request.Request(BASE + path, headers={"Authorization": f"Bearer {TOKEN}"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def cst(ts):
    try:
        return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(CST).strftime("%m-%d %H:%M:%S")
    except Exception:
        return ts

print("=== CURRENT STATES ===")
for e in ENTS:
    try:
        s = get(f"/api/states/{e}")
        a = s.get("attributes", {})
        keys = {k: a.get(k) for k in ("last_triggered", "brightness", "volume_level", "media_title", "media_content_id", "media_content_type", "current_position") if k in a}
        print(e, "| state:", s.get("state"), "| last_changed:", cst(s.get("last_changed", "")), "|", keys)
    except Exception as ex:
        print(e, "FAIL", str(ex)[:200])

def hist(start, end, label):
    print(f"=== HISTORY {label} ===")
    path = f"/api/history/period/{start}?end_time={end}&filter_entity_id={','.join(ENTS)}&minimal_response=false&no_attributes=false"
    try:
        data = get(path)
    except Exception as ex:
        print("hist FAIL", str(ex)[:300]); return
    rows = []
    for ent_list in data:
        for s in ent_list:
            a = s.get("attributes", {})
            extra = ""
            if s["entity_id"].startswith("light"):
                extra = f"bri={a.get('brightness')}"
            elif s["entity_id"].startswith("media"):
                extra = f"vol={a.get('volume_level')} title={a.get('media_title')!r} cid={str(a.get('media_content_id'))[:40]!r}"
            elif s["entity_id"].startswith("cover"):
                extra = f"pos={a.get('current_position')}"
            elif s["entity_id"].startswith("script"):
                extra = f"last_trig={cst(a.get('last_triggered','')) if a.get('last_triggered') else ''}"
            rows.append((s.get("last_changed", ""), s["entity_id"], s.get("state"), extra))
    rows.sort()
    for t, e, st, extra in rows:
        print(cst(t), e, "->", st, extra)

hist("2026-12-01T10:30:00Z", "2026-12-01T15:30:00Z", "Dec 1 morning")
hist("2026-12-02T10:30:00Z", "2026-12-02T13:15:00Z", "Dec 2 morning")
