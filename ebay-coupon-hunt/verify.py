#!/usr/bin/env python3
import json, os, re, subprocess, sys, time
DISPATCH=os.path.expanduser("~/workspace/agent-bridge/felix_axi_dispatch.py")
GETTER=os.path.expanduser("~/workspace/agent-bridge/axi_get.py")
OUTDIR=os.path.expanduser("~/workspace/ebay-coupon-hunt/verified")
os.makedirs(OUTDIR, exist_ok=True)
def fetch(req_id, slug):
    outfile=f"/tmp/vfull_{slug}.json"
    subprocess.run(["python3",GETTER,req_id,outfile],capture_output=True,text=True,timeout=60)
    d=json.load(open(outfile)); req=d.get("request",d); rj=req.get("result_json")
    return json.loads(rj) if isinstance(rj,str) else rj
def verify(item_id):
    numeric=item_id.split("|")[1] if "|" in item_id else item_id
    pfile=f"/tmp/v_{numeric}.json"
    json.dump({"item_id": numeric}, open(pfile,"w"))
    r=subprocess.run(["python3",DISPATCH,"scout","scout.ebay.verify_item",pfile],capture_output=True,text=True,timeout=120)
    m=re.search(r'"req_id":\s*"(req_[a-f0-9]+)"', r.stdout)
    if not m:
        print(numeric, "NO REQ", r.stdout[:200]); return
    res=fetch(m.group(1), numeric)
    json.dump(res, open(os.path.join(OUTDIR,numeric+".json"),"w"), indent=1)
    print(f"{numeric}: passed={res.get('passed')} price=${res.get('live_price')} ship=${res.get('shipping_cost')} total=${res.get('total_landed')} seller={res.get('seller')} delivery={res.get('delivery_est')} failures={res.get('failures')} title={res.get('title','')[:80]} aspects={res.get('aspects')}")
    time.sleep(0.3)
for iid in sys.argv[1:]:
    try: verify(iid)
    except Exception as e: print(iid, "ERR", e)
print("DONE")
