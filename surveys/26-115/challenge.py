#!/usr/bin/env python3
"""Helper: in the running session, enter the reCAPTCHA bframe, click given
tile indices (0-based, row-major), then click Verify. Usage:
  python3 challenge.py 3 7      -> click tiles 3,7 then Verify
  python3 challenge.py probe    -> just report tile count + prompt text
"""
import json, re, sys, time, urllib.request, urllib.error

GD = "http://127.0.0.1:4444"

def http(method, path, body=None, timeout=30):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(GD + path, data=data, method=method,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        try:
            return json.loads(e.read().decode() or "{}")
        except Exception:
            return {"value": {"error": f"http {e.code}"}}
    except Exception as e:
        return {"value": {"error": f"transport: {e}"}}

def eid_of(v):
    for k, val in v.items():
        if k.startswith("element-"):
            return val
    return None

def find(css):
    r = http("POST", f"/session/{SID}/elements", {"using": "css selector", "value": css})
    return [eid_of(v) for v in r.get("value", [])]

def click(eid):
    return http("POST", f"/session/{SID}/element/{eid}/click", {})

def switch_to_bframe():
    r = http("POST", f"/session/{SID}/elements", {"using": "css selector", "value": "iframe"})
    for v in r.get("value", []):
        eid = eid_of(v)
        src = http("GET", f"/session/{SID}/element/{eid}/attribute/src").get("value") or ""
        if "bframe" in src:
            print("bframe switch:", http("POST", f"/session/{SID}/frame", {"id": v}).get("value"))
            return True
    print("NO_BFRAME")
    return False

log = open("/home/felix/survey26/driver.log").read()
SID = re.findall(r"session ([0-9a-f-]{36}) started", log)[-1]
print("session:", SID)

if not switch_to_bframe():
    sys.exit(1)
time.sleep(1)

r = http("POST", f"/session/{SID}/execute/sync",
         {"script": "const p=document.querySelector('.rc-imageselect-instructions, .rc-imageselect-desc-wrapper'); return p? p.innerText.replace(/\\n/g,' ') : 'no-prompt';", "args": []})
print("prompt:", r.get("value"))

tiles = find(".rc-imageselect-tile")
print("tiles:", len(tiles))

if len(sys.argv) > 1 and sys.argv[1] != "probe":
    for a in sys.argv[1:]:
        i = int(a)
        print(f"click tile {i}:", click(tiles[i]).get("value"))
        time.sleep(1.2)
    time.sleep(1)
    vb = find("#recaptcha-verify-button")
    if vb:
        print("verify:", click(vb[0]).get("value"))
    time.sleep(4)
    r = http("POST", f"/session/{SID}/execute/sync",
             {"script": "const e=document.querySelector('.rc-imageselect-error, .rc-imageselect-incorrect-response'); return e? e.innerText : 'no-error-shown';", "args": []})
    print("challenge error text:", r.get("value"))

print("back to top:", http("POST", f"/session/{SID}/frame", {"id": None}).get("value"))
# report checkbox state
r = http("POST", f"/session/{SID}/elements", {"using": "css selector", "value": "iframe"})
for v in r.get("value", []):
    eid = eid_of(v)
    src = http("GET", f"/session/{SID}/element/{eid}/attribute/src").get("value") or ""
    if "anchor" in src:
        http("POST", f"/session/{SID}/frame", {"id": v})
        time.sleep(0.5)
        r2 = http("POST", f"/session/{SID}/execute/sync",
                  {"script": "const a=document.querySelector('#recaptcha-anchor'); return a? a.getAttribute('aria-checked') : 'none';", "args": []})
        print("aria-checked:", r2.get("value"))
        http("POST", f"/session/{SID}/frame", {"id": None})
        break
