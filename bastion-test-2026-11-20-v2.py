#!/usr/bin/env python3
"""Bastion test v2 — fixed CLI syntax (flattened options, OCI CLI 3.96.2).
Per target: create managed SSH session, poll to ACTIVE, SSH through the
bastion (via runtime CONNECT proxy), run hostname/uptime, delete session."""
import json, os, re, shlex, subprocess, time

OCI = os.path.expanduser("~/bin/oci")
BID = "ocid1.bastion.oc1.us-chicago-1.amaaaaaapfuwngqaxdrvknpjp46ftt5ruiqw3mefk2vx2admwrr4l4buvioa"
TARGETS = {
    "bruno-home":   ("ocid1.instance.oc1.us-chicago-1.anxxeljrpfuwngqc4qifhw4fdztfsdn7sywyjcmv6kux36dxtjjsabeozohq", "10.0.0.20"),
    "test-node-b1": ("ocid1.instance.oc1.us-chicago-1.anxxeljrpfuwngqcfktme7ekbzzw5xybi6fyld6i27onvyepmffu67ftmkjq", "10.0.0.186"),
}
KEY = "/tmp/bastion-test/id_ed25519"
PROXY = "python3 /home/hatch/workspace/agent-bridge/sshproxy.py %h %p"

def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)

def run(cmd, timeout=120):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)

def oci_json(args, timeout=120):
    p = run([OCI] + args + ["--output", "json"], timeout)
    out = p.stdout
    idx = [x for x in (out.find("{"), out.find("[")) if x >= 0]
    if not idx:
        raise RuntimeError(f"no JSON (rc={p.returncode}): out={out[:200]} err={p.stderr[:300]}")
    return json.loads(out[min(idx):])

def main():
    results = {}
    for name, (ocid, ip) in TARGETS.items():
        log(f"== {name} ({ip}) ==")
        sid = None
        try:
            sess = oci_json(["bastion", "session", "create-managed-ssh",
                             "--bastion-id", BID,
                             "--ssh-public-key-file", KEY + ".pub",
                             "--target-resource-id", ocid,
                             "--target-os-username", "ubuntu",
                             "--session-ttl", "1800",
                             "--display-name", f"felix-test-{name}"])
            sid = sess["data"]["id"]
            log("session created:", sid)
            state, s = None, None
            for _ in range(30):
                time.sleep(10)
                s = oci_json(["bastion", "session", "get", "--session-id", sid])
                state = s["data"].get("lifecycle-state")
                if state in ("ACTIVE", "FAILED", "DELETED"):
                    break
            log("session state:", state)
            if state != "ACTIVE":
                msg = (s["data"].get("lifecycle-details") if s else "") or ""
                results[name] = f"session did not activate ({state}) {msg}"[:220]
                continue
            cmd_tpl = (s["data"].get("ssh-metadata") or {}).get("command", "")
            m = re.search(r"@([a-z0-9.-]*oraclecloud\.com)", cmd_tpl)
            if not m:
                results[name] = f"could not parse bastion host: {cmd_tpl[:160]}"
                continue
            host = m.group(1)
            log("bastion host:", host)
            inner = ["ssh", "-i", KEY, "-o", "StrictHostKeyChecking=no",
                     "-o", "UserKnownHostsFile=/dev/null", "-o", "BatchMode=yes",
                     "-o", f"ProxyCommand={PROXY}", "-W", "%h:%p", "-p", "22",
                     f"{sid}@{host}"]
            outer = ["ssh", "-i", KEY, "-o", "StrictHostKeyChecking=no",
                     "-o", "UserKnownHostsFile=/dev/null", "-o", "BatchMode=yes",
                     "-o", "ConnectTimeout=30",
                     "-o", "ProxyCommand=" + shlex.join(inner),
                     "-p", "22", f"ubuntu@{ip}", "hostname; uptime; id -un"]
            p = run(outer, 120)
            out = (p.stdout or "").strip()
            log("ssh rc:", p.returncode, "| out:", out[:300].replace("\n", " / "))
            if p.returncode == 0 and out:
                results[name] = f"PASS — logged in through bastion: {out.splitlines()[0]}"
            else:
                results[name] = f"SSH failed rc={p.returncode}: {(p.stderr or '')[:200]}"
        except Exception as e:
            results[name] = f"ERROR: {e}"
            log(results[name])
        finally:
            if sid:
                try:
                    run([OCI, "bastion", "session", "delete", "--session-id", sid, "--force"], 60)
                    log("session deleted")
                except Exception as e:
                    log("session delete failed:", e)
    log("==== SUMMARY ====")
    for k, v in results.items():
        log(k, "=>", v)

if __name__ == "__main__":
    main()
