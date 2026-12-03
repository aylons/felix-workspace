import asyncio, json, sys, os
sys.path.insert(0, "/home/aylons/projects/ha-ops/server")
os.environ.setdefault("HA_BASE_URL", "http://100.90.175.98:8123")
os.environ.setdefault("HA_TOKEN_FILE", "/home/aylons/.config/ha-mcp/token")
import ha_mcp

OUT = "/tmp/ha-deep-dump"
os.makedirs(OUT, exist_ok=True)

def save(name, obj):
    with open(os.path.join(OUT, name), "w") as f:
        json.dump(obj, f, indent=1, default=str)
    n = len(obj) if hasattr(obj, "__len__") else "?"
    print("saved", name, n)

async def main():
    try:
        ces = await ha_mcp._ws_call("config_entries/get")
        save("config_entries.json", ces)
    except Exception as e:
        print("config_entries/get FAIL", str(e)[:300])
        try:
            entries = ha_mcp._rest("GET", "/api/config/config_entries/entry")
            save("config_entries_rest.json", entries)
        except Exception as e2:
            print("rest entries FAIL", str(e2)[:300])
    try:
        devs = await ha_mcp._ws_call("config/device_registry/list")
        save("devices.json", devs)
    except Exception as e:
        print("devices FAIL", str(e)[:300])
    try:
        ents = await ha_mcp._ws_call("config/entity_registry/list")
        save("entities.json", ents)
    except Exception as e:
        print("entities FAIL", str(e)[:300])
    for cmd, name in [("thread/list_datasets", "thread_datasets.json"),
                      ("thread/get_dataset", "thread_dataset_active.json"),
                      ("matter/info", "matter_info.json"),
                      ("backup/info", "backup_info.json"),
                      ("recorder/info", "recorder_info.json")]:
        try:
            r = await ha_mcp._ws_call(cmd)
            save(name, r)
        except Exception as e:
            print("FAIL", cmd, str(e)[:200])

asyncio.run(main())
