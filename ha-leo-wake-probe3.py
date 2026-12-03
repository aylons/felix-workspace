import json, urllib.request
from datetime import datetime, timezone, timedelta
BASE = "http://100.90.175.98:8123"
TOKEN = open("/home/aylons/.config/ha-mcp/token").read().strip()
CST = timezone(timedelta(hours=-6))
def get(path):
    req = urllib.request.Request(BASE + path, headers={"Authorization": f"Bearer {TOKEN}"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)
def cst(ts):
    try: return datetime.fromisoformat(str(ts).replace("Z", "+00:00")).astimezone(CST).strftime("%m-%d %H:%M:%S")
    except Exception: return str(ts)
# Logbook Nov 30 12:55Z-14:30Z for the three entities
path = "/api/logbook/2026-11-30T12:55:00Z?end_time=2026-11-30T14:30:00Z&entity=light.leo_light,media_player.leo_room_pink_echo,script.leo_wake_up_15min"
try:
    data = get(path)
    for e in data:
        print(cst(e.get("when","")), "|", e.get("entity_id"), "|", e.get("state"), "|", e.get("name"), "|", (e.get("message") or "")[:160], "| ctx:", (e.get("context_name") or ""), "| user:", (e.get("context_user_id") or "")[:8], "| event:", e.get("event_type") or e.get("domain"))
except Exception as ex:
    print("logbook FAIL", str(ex)[:300])
