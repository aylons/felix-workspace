import os, json, urllib.request
from datetime import datetime, timezone, timedelta
BASE = "http://100.90.175.98:8123"
TOKEN = open("/home/aylons/.config/ha-mcp/token").read().strip()
CST = timezone(timedelta(hours=-6))
ENTS = ["script.leo_wake_up_15min", "light.leo_light", "media_player.leo_room_pink_echo", "cover.leo_window_curtain"]
def get(path):
    req = urllib.request.Request(BASE + path, headers={"Authorization": f"Bearer {TOKEN}"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)
def cst(ts):
    try: return datetime.fromisoformat(str(ts).replace("Z", "+00:00")).astimezone(CST).strftime("%m-%d %H:%M:%S")
    except Exception: return str(ts)
def hist(start, end, label):
    print(f"=== {label} ===")
    path = f"/api/history/period/{start}?end_time={end}&filter_entity_id={','.join(ENTS)}"
    data = get(path)
    rows = []
    for ent_list in data:
        eid = None
        for s in ent_list:
            eid = s.get("entity_id", eid)
            a = s.get("attributes", {}) or {}
            st = s.get("state")
            extra = ""
            if eid and eid.startswith("light"): extra = f"bri={a.get('brightness')}"
            elif eid and eid.startswith("media"): extra = f"vol={a.get('volume_level')} title={a.get('media_title')!r}"
            elif eid and eid.startswith("cover"): extra = f"pos={a.get('current_position')}"
            rows.append((s.get("last_changed",""), eid, st, extra))
    rows.sort()
    for t, e, st, extra in rows:
        print(cst(t), e, "->", st, extra)
hist("2026-11-30T12:55:00Z", "2026-11-30T13:50:00Z", "Nov 30 run window 06:55-07:50 CST")
hist("2026-12-01T10:30:00Z", "2026-12-01T15:30:00Z", "Dec 1 morning")
hist("2026-12-02T10:30:00Z", "2026-12-02T13:15:00Z", "Dec 2 morning")
