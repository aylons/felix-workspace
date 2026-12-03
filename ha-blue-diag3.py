import asyncio, json, sys, os
os.environ.setdefault("HA_BASE_URL", "http://100.90.175.98:8123")
os.environ.setdefault("HA_TOKEN_FILE", "/home/aylons/.config/ha-mcp/token")
sys.path.insert(0, "/home/aylons/projects/ha-ops/server")
import ha_mcp

async def main():
    # options for the 4 not_loaded tuya_local entries
    for eid in ["01KYV9WKGCNBKNJMR0RZ5DF1TS","01KYV9WNTSB0B5095EREF1PZHF","01KYV9WQGVW8B03N6BCH1A08K6","01KYV9WSK73BDPWFWE82FNS0JK"]:
        try:
            print(eid, ha_mcp.ha_options(eid)[:800])
        except Exception as e:
            print(eid, "ERR", e)
    # devices for alexa_media entry
    devs = await ha_mcp._ws_call("config/device_registry/list")
    for d in devs:
        if "01KYC1AWRCJYMVM7SKS3WH5NAP" in (d.get("config_entries") or []):
            print("ALEXADEV", json.dumps(d)[:600])

asyncio.run(main())
