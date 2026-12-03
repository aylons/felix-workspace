import json, os, tarfile, io

D = "/tmp/ha-deep-dump"

def load(name):
    with open(os.path.join(D, name)) as f:
        return json.load(f)

def reg_data(obj):
    return obj.get("data", obj) if isinstance(obj, dict) else obj

def is_alexa(d):
    return "alexa_media" in json.dumps(d.get("identifiers") or []).lower()

print("===== ALEXA FLEET PER SNAPSHOT =====")
for fname, label in [
    ("pi_device_registry_20260731.json", "2026-07-31"),
    ("pi_device_registry_20260803.json", "2026-08-03"),
    ("pi_device_registry_20260815.json", "2026-08-15"),
    ("pi_device_registry_current.json", "CURRENT"),
]:
    data = reg_data(load(fname))
    devs = [d for d in data.get("devices", []) if is_alexa(d)]
    dele = [d for d in data.get("deleted_devices", []) if is_alexa(d)]
    print(f"\n-- {label}: {len(devs)} alexa devices, {len(dele)} deleted")
    for d in sorted(devs, key=lambda x: (x.get("model") or "", x.get("name") or "")):
        print(f"   {d.get('name')!r:28} model={d.get('model')!r:32} serial={d.get('serial_number')} created={d.get('created_at')}")
    for d in dele:
        ids = d.get("identifiers")
        print(f"   DELETED identifiers={ids} created={d.get('created_at')} modified={d.get('modified_at')}")

print("\n===== NON-ALEXA DELETED DEVICES PER SNAPSHOT =====")
for fname, label in [
    ("pi_device_registry_20260731.json", "2026-07-31"),
    ("pi_device_registry_20260803.json", "2026-08-03"),
    ("pi_device_registry_20260815.json", "2026-08-15"),
    ("pi_device_registry_current.json", "CURRENT"),
]:
    data = reg_data(load(fname))
    for d in data.get("deleted_devices", []):
        if not is_alexa(d):
            print(f"-- {label}: name={d.get('name')!r} name_by_user={d.get('name_by_user')!r} "
                  f"identifiers={d.get('identifiers')} created={d.get('created_at')} modified={d.get('modified_at')}")

def try_backup(tarname, label):
    print(f"\n===== BACKUP {label} =====")
    path = os.path.join(D, tarname)
    tf = tarfile.open(path)
    names = tf.getnames()
    print("outer members:", names)
    inner = [n for n in names if "homeassistant" in n]
    if not inner:
        return
    blob = tf.extractfile(inner[0]).read()
    print("inner first bytes:", blob[:16])
    itf = None
    for mode in ("r:gz", "r:*", "r:"):
        try:
            itf = tarfile.open(fileobj=io.BytesIO(blob), mode=mode)
            print("inner opened with mode", mode)
            break
        except Exception as e:
            print("mode", mode, "failed:", str(e)[:120])
    if itf is None:
        return
    inames = itf.getnames()
    want = [n for n in inames if any(k in n for k in ("thread.datasets", "core.device_registry", "core.config_entries"))]
    print("storage members:", want)
    for n in want:
        obj = json.loads(itf.extractfile(n).read())
        base = os.path.basename(n)
        if "thread.datasets" in base:
            print(f"-- {label} thread.datasets FULL:", json.dumps(obj))
        elif "device_registry" in base:
            data = reg_data(obj)
            devs, dele = data.get("devices", []), data.get("deleted_devices", [])
            print(f"-- {label} device_registry devices={len(devs)} deleted={len(dele)}")
            for d in devs + dele:
                s = json.dumps(d).lower()
                if "ikea" in s or "alpstuga" in s or "matter" in json.dumps(d.get("identifiers") or []).lower():
                    print("   BKDEV", json.dumps({k: d.get(k) for k in ("name", "name_by_user", "manufacturer", "model", "identifiers", "created_at", "modified_at")}))
            al = [d for d in devs if is_alexa(d)]
            print(f"   alexa count={len(al)} models={sorted(set(d.get('model') for d in al))}")
        elif "config_entries" in base:
            data = reg_data(obj)
            for e in data.get("entries", []):
                if e.get("domain") in ("thread", "matter", "otbr", "alexa_media"):
                    print("   BKCFG", json.dumps({k: e.get(k) for k in ("domain", "title", "source", "created_at", "modified_at")}))

try_backup("backup_20260730.tar", "2026-07-30 before_restore")
try_backup("backup_20260816.tar", "2026-08-16 automatic")
print("\nDONE2")
