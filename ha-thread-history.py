import asyncio, json, sys, os
sys.path.insert(0, "/home/aylons/projects/ha-ops/server")
os.environ.setdefault("HA_BASE_URL", "http://100.90.175.98:8123")
os.environ.setdefault("HA_TOKEN_FILE", "/home/aylons/.config/ha-mcp/token")
import ha_mcp

async def main():
    entries = ha_mcp._rest("GET", "/api/config/config_entries/entry")
    if isinstance(entries, list):
        for e in entries:
            dom = e.get("domain", "")
            if dom in ("thread", "matter", "otbr", "homekit_controller", "alexa_media", "ikea", "dirigera"):
                print("CFG", json.dumps(e))
    devs = await ha_mcp._ws_call("config/device_registry/list")
    ents = await ha_mcp._ws_call("config/entity_registry/list")
    matter_devs = set()
    for en in ents:
        if en.get("platform") in ("matter", "thread"):
            if en.get("device_id"):
                matter_devs.add(en["device_id"])
    for d in devs:
        man = (d.get("manufacturer") or "").lower()
        ids = json.dumps(d.get("identifiers") or [])
        if "ikea" in man or "matter" in ids or d.get("id") in matter_devs:
            print("DEV", json.dumps(d))
    for en in ents:
        if en.get("device_id") in matter_devs:
            print("ENT", json.dumps(en))

asyncio.run(main())
