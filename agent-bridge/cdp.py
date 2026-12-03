#!/usr/bin/env python3
"""Minimal CDP driver for felix-browser on bruno-vps (runs ON the VPS).
Usage:
  cdp.py tabs
  cdp.py new <url>
  cdp.py eval <url-substr> <js-file> [wait_seconds]
"""
import json, sys, time, urllib.request
import websocket

BASE = "http://127.0.0.1:9224"

def http(path, method="GET"):
    req = urllib.request.Request(BASE + path, method=method)
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode())

def tabs():
    return [t for t in http("/json/list") if t.get("type") == "page"]

def find(substr):
    for t in tabs():
        if substr in t.get("url", ""):
            return t
    return None

class CDP:
    def __init__(self, ws_url):
        self.ws = websocket.create_connection(ws_url, timeout=30)
        self.i = 0
    def call(self, method, **params):
        self.i += 1
        self.ws.send(json.dumps({"id": self.i, "method": method, "params": params}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("id") == self.i:
                return msg
    def eval(self, expr, await_promise=False):
        r = self.call("Runtime.evaluate", expression=expr,
                      returnByValue=True, awaitPromise=await_promise)
        res = r.get("result", {}).get("result", {})
        if "exceptionDetails" in r.get("result", {}):
            return "EXC: " + json.dumps(r["result"]["exceptionDetails"])[:800]
        v = res.get("value")
        return v if v is not None else json.dumps(res)[:2000]

def main():
    cmd = sys.argv[1]
    if cmd == "tabs":
        for t in tabs():
            print(t["id"], "|", t.get("title", "")[:60], "|", t.get("url", "")[:120])
    elif cmd == "new":
        url = sys.argv[2]
        try:
            t = http("/json/new?" + urllib.parse.quote(url, safe=":/?&=%-._~"), method="PUT")
        except Exception:
            import urllib.parse as up
            t = http("/json/new?" + up.quote(url, safe=":/?&=%-._~"))
        print("TAB", t.get("id"), t.get("url"))
        time.sleep(float(sys.argv[3]) if len(sys.argv) > 3 else 6)
        c = CDP(t["webSocketDebuggerUrl"])
        c.call("Runtime.enable")
        print("TITLE:", c.eval("document.title"))
        print("TEXT:", (c.eval("document.body ? document.body.innerText.slice(0,1500) : ''") or "")[:1500])
    elif cmd == "eval":
        substr, jsfile = sys.argv[2], sys.argv[3]
        wait = float(sys.argv[4]) if len(sys.argv) > 4 else 0
        t = find(substr)
        if not t:
            print("NO TAB MATCHING", substr); return 1
        expr = open(jsfile).read()
        c = CDP(t["webSocketDebuggerUrl"])
        c.call("Runtime.enable")
        out = c.eval(expr, await_promise=True)
        print(out if isinstance(out, str) else json.dumps(out)[:4000])
        if wait:
            time.sleep(wait)
            print("--- after wait ---")
            print("TITLE:", c.eval("document.title"))
            print("TEXT:", (c.eval("document.body ? document.body.innerText.slice(0,2000) : ''") or "")[:2000])
    return 0

if __name__ == "__main__":
    sys.exit(main())
