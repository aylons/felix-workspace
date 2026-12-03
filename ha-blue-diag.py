import asyncio, json, sys
sys.path.insert(0, "/home/aylons/projects/ha-ops/server")
# reuse token/base from ha_mcp without importing FastMCP tools side effects is fine
import os
os.environ.setdefault("HA_BASE_URL", "http://100.90.175.98:8123")
os.environ.setdefault("HA_TOKEN_FILE", "/home/aylons/.config/ha-mcp/token")
import ha_mcp

async def main():
    ents = await ha_mcp._ws_call("config/entity_registry/list")
    for en in ents:
        eid = en.get("entity_id","")
        if "blue" in eid or eid in ("light.blue_north","light.blue_south"):
            print("ENT", json.dumps(en))
    devs = await ha_mcp._ws_call("config/device_registry/list")
    for d in devs:
        name = (d.get("name") or "") + " " + (d.get("name_by_user") or "")
        if "blue" in name.lower():
            print("DEV", json.dumps(d))
    areas = await ha_mcp._ws_call("config/area_registry/list")
    print("AREAS", json.dumps(areas))
    # labels / floors not needed
    # cloud / alexa exposure: try config entries
    entries = ha_mcp._rest("GET", "/api/config/config_entries/entry")
    if isinstance(entries, list):
        for e in entries:
            print("CFG", e.get("domain"), "|", e.get("title"), "| state=", e.get("state"), "| reason=", e.get("reason"), "| id=", e.get("entry_id"), "| disabled=", e.get("disabled_by"))

asyncio.run(main())
