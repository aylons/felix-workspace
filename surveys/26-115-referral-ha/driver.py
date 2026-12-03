#!/usr/bin/env python3
"""Interactive WebDriver driver for the 26-115 screening attempt.
Stock Firefox 159 via geckodriver. Command/state file protocol:
 - write {"op": ...} JSON to cmd.json (driver watches mtime)
 - driver writes state.json after every command + shot.png screenshot
Ops: goto, dump, click{i}, fill{i,text}, select{i,text}, eval{script}, wait{sec}, shot
"""
import json, os, subprocess, sys, time, base64, urllib.request, urllib.error

BASE = "/home/felix/survey-ha"
CMD = os.path.join(BASE, "cmd.json")
STATE = os.path.join(BASE, "state.json")
SHOT = os.path.join(BASE, "shot.png")
LOG = os.path.join(BASE, "driver.log")
GD_PORT = 4445
GD = f"http://127.0.0.1:{GD_PORT}"

def log(msg):
    line = f"{time.strftime('%H:%M:%S')} {msg}"
    with open(LOG, "a") as f:
        f.write(line + "\n")
    print(line, flush=True)

def http(method, path, body=None, timeout=45):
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
        return {"value": {"error": f"transport: {type(e).__name__}: {e}"}}

DUMP_JS = r"""
const els=[...document.querySelectorAll('input,select,textarea,button')];
window.__els=els;
function vis(e){const s=getComputedStyle(e);const r=e.getBoundingClientRect();return s.display!=='none'&&s.visibility!=='hidden'&&(r.width>0||r.height>0||e.type==='hidden');}
function lab(e){let t='';try{if(e.id){const l=document.querySelector('label[for="'+CSS.escape(e.id)+'"]');if(l)t=l.innerText;}if(!t){const p=e.closest('label');if(p)t=p.innerText;}if(!t){let n=e;for(let k=0;k<4&&n;k++){n=n.parentElement;if(n&&n.innerText){t=n.innerText;break;}}}}catch(_){}return (t||'').replace(/\s+/g,' ').trim().slice(0,160);}
return {url:location.href,title:document.title,ready:document.readyState,
text:(document.body?document.body.innerText:'').replace(/\n{3,}/g,'\n\n').slice(0,7000),
els:els.map((e,i)=>({i:i,tag:e.tagName,type:e.type||'',name:e.name||'',id:e.id||'',vis:vis(e),
val:(e.type==='password'?'':String(e.value||'')).slice(0,80),checked:!!e.checked,label:lab(e),
opts:e.tagName==='SELECT'?[...e.options].map(o=>o.text):undefined}))};
"""

class Driver:
    def __init__(self):
        self.sid = None
        self.eids = []

    def start(self):
        self.proc = subprocess.Popen(["geckodriver", "--port", str(GD_PORT)],
                                     stdout=open(os.path.join(BASE, "geckodriver.log"), "w"),
                                     stderr=subprocess.STDOUT)
        for _ in range(30):
            time.sleep(0.5)
            r = http("GET", "/status", timeout=3)
            if r.get("value", {}).get("ready"):
                break
        caps = {"capabilities": {"alwaysMatch": {
            "browserName": "firefox",
            "acceptInsecureCerts": True,
            "pageLoadStrategy": "none",
            "timeouts": {"pageLoad": 120000, "script": 20000, "implicit": 0},
            "moz:firefoxOptions": {
                "binary": "/opt/firefox/firefox",
                "args": ["-width", "1400", "-height", "1000"],
            }}}}
        r = http("POST", "/session", caps, timeout=90)
        self.sid = r.get("value", {}).get("sessionId")
        if not self.sid:
            raise RuntimeError(f"session failed: {r}")
        log(f"session {self.sid} started")

    def find_elements(self):
        r = http("POST", f"/session/{self.sid}/elements",
                 {"using": "css selector", "value": "input,select,textarea,button"})
        vals = r.get("value", [])
        self.eids = []
        for v in vals:
            for k, val in v.items():
                if k.startswith("element-"):
                    self.eids.append(val)
        return self.eids

    def dump(self, note=""):
        st = {"ts": time.strftime("%H:%M:%S"), "note": note}
        try:
            r = http("GET", f"/session/{self.sid}/url", timeout=10)
            st["url"] = r.get("value")
        except Exception as e:
            st["url_error"] = str(e)
        r = http("POST", f"/session/{self.sid}/execute/sync", {"script": DUMP_JS, "args": []}, timeout=35)
        v = r.get("value")
        if isinstance(v, dict) and "error" in v:
            st["dump_error"] = v.get("error")
            st["dump_message"] = str(v.get("message", ""))[:300]
        elif isinstance(v, dict):
            st.update(v)
        else:
            st["dump_raw"] = str(v)[:300]
        try:
            self.find_elements()
            st["element_count"] = len(self.eids)
        except Exception as e:
            st["elements_error"] = str(e)
        try:
            r = http("GET", f"/session/{self.sid}/screenshot", timeout=20)
            b64 = r.get("value")
            if isinstance(b64, str) and len(b64) > 100:
                with open(SHOT, "wb") as f:
                    f.write(base64.b64decode(b64))
                st["shot"] = SHOT
        except Exception as e:
            st["shot_error"] = str(e)
        with open(STATE, "w") as f:
            json.dump(st, f, indent=1)
        log(f"dump: url={st.get('url')} title={st.get('title')} els={st.get('element_count')} err={st.get('dump_error')}")
        return st

    def do(self, cmd):
        op = cmd.get("op")
        log(f"cmd: {cmd}")
        if op == "goto":
            r = http("POST", f"/session/{self.sid}/url", {"url": cmd["url"]}, timeout=130)
            v = r.get("value")
            if isinstance(v, dict) and "error" in v:
                log(f"goto error: {v.get('error')} {str(v.get('message',''))[:200]}")
            time.sleep(cmd.get("settle", 4))
        elif op == "click":
            self.find_elements()
            eid = self.eids[cmd["i"]]
            r = http("POST", f"/session/{self.sid}/element/{eid}/click", {}, timeout=30)
            v = r.get("value")
            if isinstance(v, dict) and "error" in v:
                log(f"click error: {v.get('error')} — falling back to JS click")
                http("POST", f"/session/{self.sid}/execute/sync",
                     {"script": f"window.__els[{cmd['i']}].click(); return true;", "args": []}, timeout=30)
            time.sleep(cmd.get("settle", 2))
        elif op == "fill":
            self.find_elements()
            eid = self.eids[cmd["i"]]
            http("POST", f"/session/{self.sid}/element/{eid}/click", {}, timeout=20)
            r = http("POST", f"/session/{self.sid}/element/{eid}/value", {"text": cmd["text"]}, timeout=30)
            v = r.get("value")
            if isinstance(v, dict) and "error" in v:
                log(f"fill error: {v.get('error')}")
            time.sleep(cmd.get("settle", 1))
        elif op == "select":
            script = ("const e=window.__els[%d]; const t=%s; "
                      "for(let k=0;k<e.options.length;k++){if(e.options[k].text.trim()===t.trim()||e.options[k].value===t){e.selectedIndex=k;break;}} "
                      "e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true})); return e.value;") % (cmd["i"], json.dumps(cmd["text"]))
            r = http("POST", f"/session/{self.sid}/execute/sync", {"script": script, "args": []}, timeout=30)
            log(f"select result: {r.get('value')}")
            time.sleep(cmd.get("settle", 1))
        elif op == "eval":
            r = http("POST", f"/session/{self.sid}/execute/sync", {"script": cmd["script"], "args": []}, timeout=40)
            log(f"eval result: {str(r.get('value'))[:500]}")
            time.sleep(cmd.get("settle", 1))
        elif op == "wait":
            time.sleep(cmd.get("sec", 5))
        self.dump(note=op)

def main():
    d = Driver()
    d.start()
    d.dump(note="started")
    last = 0
    while True:
        try:
            m = os.path.getmtime(CMD)
        except OSError:
            m = 0
        if m and m != last:
            last = m
            try:
                with open(CMD) as f:
                    cmd = json.load(f)
                d.do(cmd)
            except Exception as e:
                log(f"cmd failed: {type(e).__name__}: {e}")
                try:
                    d.dump(note="after-error")
                except Exception:
                    pass
        time.sleep(0.7)

if __name__ == "__main__":
    main()
