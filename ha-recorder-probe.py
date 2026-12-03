import sys, os, json
sys.path.insert(0, "/home/aylons/projects/ha-ops/server")
os.environ.setdefault("HA_BASE_URL", "http://100.90.175.98:8123")
os.environ.setdefault("HA_TOKEN_FILE", "/home/aylons/.config/ha-mcp/token")
import ha_mcp

# Node-2 (deleted) incarnation shared these entity_ids with node 3 later.
# Probe recorder around 2026-09-01..2026-09-09 for the Thread network name
# the first ALPSTUGA reported, and for its temperature sensor (liveness).
for eid in ("sensor.alpstuga_air_quality_monitor_thread_network_name",
            "sensor.blue_alpstuga_blue_temperature"):
    for start in ("2026-09-02T00:00:00-05:00", "2026-09-05T00:00:00-05:00"):
        r = ha_mcp._rest("GET", f"/api/history/period/{start}?filter_entity_id={eid}&end_time=2026-09-09T00:00:00-05:00&minimal_response=false&no_attributes=false")
        if isinstance(r, list) and r and isinstance(r[0], list) and r[0]:
            print(eid, "from", start, "->", len(r[0]), "states; first/last:")
            print("  first:", json.dumps(r[0][0])[:400])
            print("  last :", json.dumps(r[0][-1])[:400])
        else:
            print(eid, "from", start, "-> EMPTY", json.dumps(r)[:200])
