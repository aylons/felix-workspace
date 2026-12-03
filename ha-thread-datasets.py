import asyncio, json, sys, os
sys.path.insert(0, "/home/aylons/projects/ha-ops/server")
os.environ.setdefault("HA_BASE_URL", "http://100.90.175.98:8123")
os.environ.setdefault("HA_TOKEN_FILE", "/home/aylons/.config/ha-mcp/token")
import ha_mcp

async def main():
    for cmd in ("thread/list_datasets", "thread/get_dataset", "thread/info",
                "config/thread/list_datasets"):
        try:
            r = await ha_mcp._ws_call(cmd)
            print("OK", cmd, json.dumps(r)[:4000])
        except Exception as e:
            print("FAIL", cmd, str(e)[:200])

asyncio.run(main())
