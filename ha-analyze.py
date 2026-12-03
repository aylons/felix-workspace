import json, os, sys, tarfile, io

D = "/tmp/ha-deep-dump"

def load(name):
    with open(os.path.join(D, name)) as f:
        return json.load(f)

def reg_data(obj):
    # .storage format: {"data": {"devices": [...], "deleted_devices": [...]}}
    if isinstance(obj, dict) and "data" in obj:
        return obj["data"]
    return obj

def dev_summary(d):
    return {
        "id": d.get("id"),
        "name": d.get("name") or d.get("name_by_user"),
        "manufacturer": d.get("manufacturer"),
        "model": d.get("model"),
        "serial": d.get("serial_number"),
        "identifiers": d.get("identifiers"),
        "connections": d.get("connections"),
        "created_at": d.get("created_at"),
        "modified_at": d.get("modified_at"),
        "config_entries": d.get("config_entries"),
        "via": d.get("via_device_id"),
        "disabled_by": d.get("disabled_by"),
    }

def is_ikea(d):
    s = json.dumps(d).lower()
    return "ikea" in s or "alpstuga" in s or "vindstyrka" in s

def is_alexa(d):
    return "alexa_media" in json.dumps(d.get("identifiers") or []).lower()

def is_matter(d):
    ids = json.dumps(d.get("identifiers") or []).lower()
    con = json.dumps(d.get("connections") or []).lower()
    return "matter" in ids or "matter" in con

def analyze_registry(fname, label):
    print(f"\n===== DEVICE REGISTRY: {label} ({fname}) =====")
    try:
        obj = load(fname)
    except Exception as e:
        print("LOAD FAIL", e); return
    data = reg_data(obj)
    devs = data.get("devices", [])
    deleted = data.get("deleted_devices", [])
    print(f"devices={len(devs)} deleted_devices={len(deleted)}")
    for d in devs:
        if is_ikea(d) or is_matter(d):
            print("DEV*", json.dumps(dev_summary(d)))
    for d in deleted:
        if is_ikea(d) or is_matter(d) or is_alexa(d):
            print("DELETED*", json.dumps(dev_summary(d)))
    alexa = [d for d in devs if is_alexa(d)]
    print(f"-- alexa_media devices present: {len(alexa)}")
    for d in alexa:
        print("ALEXA", json.dumps(dev_summary(d)))
    alexa_del = [d for d in deleted if is_alexa(d)]
    for d in alexa_del:
        print("ALEXA-DELETED", json.dumps(dev_summary(d)))

def analyze_entities(fname, label, ikea_dev_ids):
    print(f"\n===== ENTITY REGISTRY: {label} ({fname}) =====")
    try:
        obj = load(fname)
    except Exception as e:
        print("LOAD FAIL", e); return
    data = reg_data(obj)
    ents = data.get("entities", [])
    deleted = data.get("deleted_entities", [])
    print(f"entities={len(ents)} deleted_entities={len(deleted)}")
    for e in ents:
        s = json.dumps(e).lower()
        if "alpstuga" in s or e.get("device_id") in ikea_dev_ids:
            print("ENT*", json.dumps({k: e.get(k) for k in
                  ("entity_id", "unique_id", "platform", "device_id", "created_at", "modified_at", "disabled_by", "original_name")}))
    for e in deleted:
        s = json.dumps(e).lower()
        if "alpstuga" in s or "matter" in s:
            print("ENT-DELETED*", json.dumps(e)[:600])

def analyze_config_entries(fname, label):
    print(f"\n===== CONFIG ENTRIES: {label} ({fname}) =====")
    try:
        obj = load(fname)
    except Exception as e:
        print("LOAD FAIL", e); return
    data = reg_data(obj)
    entries = data.get("entries", obj if isinstance(obj, list) else [])
    for e in entries:
        if e.get("domain") in ("thread", "matter", "otbr", "alexa_media", "homekit_controller", "esphome"):
            print("CFG", json.dumps({k: e.get(k) for k in
                  ("entry_id", "domain", "title", "source", "state", "created_at", "modified_at", "unique_id")}))

# --- thread datasets (current .storage) ---
print("===== THREAD DATASETS (.storage current) =====")
try:
    print(json.dumps(load("pi_thread.datasets.json"), indent=1))
except Exception as e:
    print("FAIL", e)
for n in ("thread_datasets.json", "thread_dataset_active.json", "matter_info.json", "recorder_info.json"):
    print(f"===== API {n} =====")
    try:
        print(json.dumps(load(n))[:2500])
    except Exception as e:
        print("FAIL", e)

# --- registries across time ---
snapshots = [
    ("pi_device_registry_20260731.json", "2026-07-31 bak"),
    ("pi_device_registry_20260803.json", "2026-08-03 premeross"),
    ("pi_device_registry_20260815.json", "2026-08-15 migration"),
    ("pi_device_registry_current.json", "CURRENT (Nov 27)"),
]
ikea_ids = set()
for fname, label in snapshots:
    analyze_registry(fname, label)
    try:
        data = reg_data(load(fname))
        for d in data.get("devices", []) + data.get("deleted_devices", []):
            if is_ikea(d):
                ikea_ids.add(d.get("id"))
    except Exception:
        pass

for fname, label in [("pi_entity_registry_20260731.json", "2026-07-31 bak"),
                     ("pi_entity_registry_20260803.json", "2026-08-03 premeross"),
                     ("pi_entity_registry_current.json", "CURRENT")]:
    analyze_entities(fname, label, ikea_ids)

analyze_config_entries("pi_config_entries_20260731.json", "2026-07-31 bak")
analyze_config_entries("pi_config_entries_current.json", "CURRENT")

# API config entries (for created_at if present)
print("\n===== CONFIG ENTRIES (API) =====")
try:
    ces = load("config_entries.json")
    for e in ces:
        if e.get("domain") in ("thread", "matter", "otbr", "alexa_media"):
            print("CFGAPI", json.dumps(e)[:800])
except Exception as e:
    print("FAIL", e)

# --- backups: extract .storage/thread.datasets + registries ---
def analyze_backup(tarname, label):
    print(f"\n===== BACKUP {label} ({tarname}) =====")
    path = os.path.join(D, tarname)
    if not os.path.exists(path):
        print("missing"); return
    try:
        tf = tarfile.open(path)
    except Exception as e:
        print("TAR FAIL", e); return
    names = tf.getnames()
    print("members:", [n for n in names if not n.endswith(".tar.gz")][:10], "...")
    inner = [n for n in names if n.endswith("homeassistant.tar.gz")]
    if not inner:
        print("no homeassistant.tar.gz; members:", names[:20]); return
    f = tf.extractfile(inner[0])
    blob = f.read()
    itf = tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz")
    inames = itf.getnames()
    want = [n for n in inames if any(k in n for k in
            ("thread.datasets", "core.device_registry", "core.config_entries", "core.entity_registry"))]
    print("storage members:", want)
    for n in want:
        try:
            raw = itf.extractfile(n).read()
            obj = json.loads(raw)
        except Exception as e:
            print(n, "EXTRACT FAIL", e); continue
        base = os.path.basename(n)
        if "thread.datasets" in base:
            print(f"-- {label} thread.datasets:", json.dumps(obj)[:2000])
        elif "device_registry" in base:
            data = reg_data(obj)
            devs = data.get("devices", []); deleted = data.get("deleted_devices", [])
            print(f"-- {label} device_registry: devices={len(devs)} deleted={len(deleted)}")
            for d in devs + deleted:
                if is_ikea(d) or is_matter(d):
                    print("  BKDEV*", json.dumps(dev_summary(d)))
            alexa = [d for d in devs if is_alexa(d)]
            print(f"  -- alexa devices: {len(alexa)}")
            for d in alexa:
                print("  BKALEXA", json.dumps(dev_summary(d)))
            for d in deleted:
                if is_alexa(d):
                    print("  BKALEXA-DELETED", json.dumps(dev_summary(d)))
        elif "config_entries" in base:
            data = reg_data(obj)
            for e in data.get("entries", []):
                if e.get("domain") in ("thread", "matter", "otbr", "alexa_media"):
                    print("  BKCFG", json.dumps({k: e.get(k) for k in
                          ("entry_id", "domain", "title", "source", "created_at", "modified_at", "unique_id")}))

analyze_backup("backup_20260816.tar", "2026-08-16 automatic")
analyze_backup("backup_20260730.tar", "2026-07-30 before_restore")
print("\nDONE")
