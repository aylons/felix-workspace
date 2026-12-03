import json, os, sys, urllib.request, urllib.error
BASE="https://ssh.aylons.com"; TOK=os.path.expanduser("~/.config/felix-bridge/token")
target, proc, pfile, out = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
params=json.load(open(pfile)); params.setdefault("caller","felix")
tok=open(TOK).read().strip()
body={"caller":"felix","target":target,"procedure":proc,"params":params,"priority":"normal","ttl_sec":120}
req=urllib.request.Request(BASE+"/v2/axi/submit", data=json.dumps(body).encode(), method="POST", headers={"Authorization":"Bearer "+tok,"Content-Type":"application/json","Connection":"close"})
try:
    with urllib.request.urlopen(req, timeout=90) as r:
        data=r.read().decode(); open(out,"w").write(data); print("HTTP", r.status, "saved", len(data))
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode()[:300]); sys.exit(1)
