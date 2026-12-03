import asyncio, json, sys, os
os.environ.setdefault("HA_BASE_URL", "http://100.90.175.98:8123")
os.environ.setdefault("HA_TOKEN_FILE", "/home/aylons/.config/ha-mcp/token")
sys.path.insert(0, "/home/aylons/projects/ha-ops/server")
import ha_mcp

async def main():
    ents = await ha_mcp._ws_call("config/entity_registry/list")
    print("=== ALL light.* registry ===")
    for en in ents:
        eid = en.get("entity_id","")
        if eid.startswith("light."):
            print(eid, "| platform=", en.get("platform"), "| entry=", en.get("config_entry_id"), "| disabled=", en.get("disabled_by"), "| unique=", en.get("unique_id"), "| area=", en.get("area_id"))
    print("=== alexa_media platform entities (any domain) ===")
    for en in ents:
        if en.get("platform") == "alexa_media":
            print(en.get("entity_id"), "| disabled=", en.get("disabled_by"))
    print("=== not_loaded tuya_local entries options ===")
    entries = ha_mcp._rest("GET", "/api/config/config_entries/entry")
    for e in entries:
        if e.get("domain") == "tuya_local":
            print("TUYA_LOCAL", e.get("title"), e.get("state"), e.get("entry_id"))

asyncio.run(main())
