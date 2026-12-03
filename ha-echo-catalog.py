import asyncio, json, sys, os
sys.path.insert(0, "/home/aylons/projects/ha-ops/server")
os.environ.setdefault("HA_BASE_URL", "http://100.90.175.98:8123")
os.environ.setdefault("HA_TOKEN_FILE", "/home/aylons/.config/ha-mcp/token")
import ha_mcp

async def main():
    devs = await ha_mcp._ws_call("config/device_registry/list")
    ents = await ha_mcp._ws_call("config/entity_registry/list")
    areas = await ha_mcp._ws_call("config/area_registry/list")
    area_name = {a["area_id"]: a.get("name") for a in areas}
    # map device_id -> media_player entities
    dev_ents = {}
    for en in ents:
        did = en.get("device_id")
        if did and en.get("platform") == "alexa_media":
            dev_ents.setdefault(did, []).append(en.get("entity_id"))
    for d in devs:
        ids = d.get("identifiers") or []
        flat = [x for pair in ids for x in pair]
        if "alexa_media" not in flat:
            continue
        print("DEV", json.dumps({
            "id": d.get("id"),
            "name": d.get("name"),
            "name_by_user": d.get("name_by_user"),
            "manufacturer": d.get("manufacturer"),
            "model": d.get("model"),
            "model_id": d.get("model_id"),
            "sw_version": d.get("sw_version"),
            "hw_version": d.get("hw_version"),
            "serial_number": d.get("serial_number"),
            "identifiers": ids,
            "area_id": d.get("area_id"),
            "area": area_name.get(d.get("area_id")),
            "entities": dev_ents.get(d.get("id"), []),
        }))

asyncio.run(main())
