#!/usr/bin/env python3
"""Phase 4 DNS repoint: bruno-home (207.211.188.207) -> boring node b1 (147.224.154.232).
Runs on bruno-home as root; token from /etc/cloud-ops/cloudflare.token.
For each record: GET (assert current content == OLD and proxied as expected),
PUT full body with content=NEW (type/name/proxied/ttl preserved), GET read-back.
Stops at the first failure."""
import json, sys, urllib.request, urllib.error

OLD = "207.211.188.207"
NEW = "147.224.154.232"
API = "https://api.cloudflare.com/client/v4"

RECORDS = [
    # zone aylons.com a77301dbaefcb7bd13100dad984e9ff1
    ("a77301dbaefcb7bd13100dad984e9ff1", "fd78bf5ada3b5b02bf3ff5bbda6f75c8", "aylons.com", True),
    ("a77301dbaefcb7bd13100dad984e9ff1", "297e4cbb2521b83da0302ac6afda52d3", "faifo.aylons.com", True),
    ("a77301dbaefcb7bd13100dad984e9ff1", "6659c81ee637fe0096405e4875587e67", "files.aylons.com", True),
    ("a77301dbaefcb7bd13100dad984e9ff1", "36bb4584b4070aeccb17402f667f380c", "grocy.aylons.com", True),
    ("a77301dbaefcb7bd13100dad984e9ff1", "cc5225564e1b7c703f3de86c2cb57e49", "hienanh.aylons.com", True),
    ("a77301dbaefcb7bd13100dad984e9ff1", "f92178f87873afa8735b3e4c9acc9d4c", "home.aylons.com", True),
    ("a77301dbaefcb7bd13100dad984e9ff1", "5003128f787fd5bde65681f1b856eaf1", "jupyter.aylons.com", True),
    ("a77301dbaefcb7bd13100dad984e9ff1", "30667c36b0352cd61008ef92c78dc04f", "knowledge.aylons.com", True),
    ("a77301dbaefcb7bd13100dad984e9ff1", "292c534e35fa8f40f04b3d0ee8de4581", "matrix.aylons.com", True),
    ("a77301dbaefcb7bd13100dad984e9ff1", "234ec0c6f1f4dd58693bcc50d163d0a1", "ntfy.aylons.com", True),
    ("a77301dbaefcb7bd13100dad984e9ff1", "a4d00b74ff7ccf400d124b1e3d28a769", "ssh.aylons.com", False),
    ("a77301dbaefcb7bd13100dad984e9ff1", "e01f9cc3a6952d513056e11ae02e6d19", "sync.aylons.com", True),
    ("a77301dbaefcb7bd13100dad984e9ff1", "7344b1726990385a92ad5ad2fd884925", "www.aylons.com", True),
    # zone aylons.com.br c56ad81ddcc955af2fcf72c797d2033b (mirror)
    ("c56ad81ddcc955af2fcf72c797d2033b", "e6d69b9b73a329b910c03ab03e26a663", "aylons.com.br", True),
    ("c56ad81ddcc955af2fcf72c797d2033b", "2ce18ad35b45e62edc1d035651fc865f", "readeck.aylons.com.br", True),
]

def call(method, path, token, body=None):
    req = urllib.request.Request(API + path, method=method)
    req.add_header("Authorization", "Bearer " + token)
    req.add_header("Content-Type", "application/json")
    data = json.dumps(body).encode() if body is not None else None
    try:
        with urllib.request.urlopen(req, data=data, timeout=30) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        return {"success": False, "errors": [{"code": e.code, "message": e.read().decode()[:300]}]}

def main():
    with open("/etc/cloud-ops/cloudflare.token") as f:
        token = f.read().strip()
    done = []
    for zone, rid, name, proxied in RECORDS:
        path = f"/zones/{zone}/dns_records/{rid}"
        cur = call("GET", path, token)
        if not cur.get("success"):
            print(f"ABORT {name}: pre-GET failed: {cur.get('errors')}"); sys.exit(1)
        r = cur["result"]
        if r["content"] != OLD or r["type"] != "A" or r["name"] != name or r["proxied"] != proxied:
            print(f"ABORT {name}: pre-state mismatch: type={r['type']} name={r['name']} content={r['content']} proxied={r['proxied']} (expected A/{name}/{OLD}/{proxied})")
            sys.exit(1)
        body = {"type": "A", "name": name, "content": NEW, "proxied": proxied, "ttl": r["ttl"]}
        put = call("PUT", path, token, body)
        if not put.get("success"):
            print(f"ABORT {name}: PUT failed: {put.get('errors')}"); sys.exit(1)
        back = call("GET", path, token)
        rb = back["result"]
        ok = rb["content"] == NEW and rb["proxied"] == proxied
        print(f"{'OK  ' if ok else 'BAD '}{name}: {OLD} -> {rb['content']} proxied={rb['proxied']} ttl={rb['ttl']}")
        if not ok:
            print(f"ABORT {name}: read-back mismatch"); sys.exit(1)
        done.append(name)
    print(f"ALL {len(done)} RECORDS REPOINTED AND READ BACK OK")

if __name__ == "__main__":
    main()
