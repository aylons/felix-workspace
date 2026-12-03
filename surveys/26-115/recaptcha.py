#!/usr/bin/env python3
"""One-shot helper: attach to the running WebDriver session, switch into the
reCAPTCHA anchor iframe, click the checkbox, switch back to top frame."""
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

log = open("/home/felix/survey26/driver.log").read()
sid = re.findall(r"session ([0-9a-f-]{36}) started", log)[-1]
print("session:", sid)

r = http("POST", f"/session/{sid}/elements", {"using": "css selector", "value": "iframe"})
frames = [eid_of(v) for v in r.get("value", [])]
print("iframes:", len(frames))
target = None
for i, eid in enumerate(frames):
    a = http("GET", f"/session/{sid}/element/{eid}/attribute/src")
    src = a.get("value") or ""
    t = http("GET", f"/session/{sid}/element/{eid}/attribute/title")
    print(i, "| title:", t.get("value"), "| src:", src[:110])
    if "recaptcha" in src and "anchor" in src:
        target = eid
if not target:
    print("NO_ANCHOR_IFRAME")
    sys.exit(1)

key = [k for k in frames and [kk for kk in [target]]][0]  # placeholder
# Build element reference key name as returned by server: re-query to get the raw dict
r = http("POST", f"/session/{sid}/elements", {"using": "css selector", "value": "iframe"})
ref = None
for v in r.get("value", []):
    if eid_of(v) == target:
        ref = v
        break
print("switching to frame:", ref)
r = http("POST", f"/session/{sid}/frame", {"id": ref})
print("frame switch:", r.get("value"))

time.sleep(1)
r = http("POST", f"/session/{sid}/elements",
         {"using": "css selector", "value": "#recaptcha-anchor, .recaptcha-checkbox"})
vals = r.get("value", [])
print("anchor elements:", len(vals))
if vals:
    eid = eid_of(vals[0])
    r = http("POST", f"/session/{sid}/element/{eid}/click", {})
    print("click:", r.get("value"))
    time.sleep(4)
    r = http("POST", f"/session/{sid}/execute/sync",
             {"script": "const a=document.querySelector('#recaptcha-anchor'); return a? a.getAttribute('aria-checked') : 'none';", "args": []})
    print("aria-checked after click:", r.get("value"))

r = http("POST", f"/session/{sid}/frame", {"id": None})
print("back to top:", r.get("value"))
