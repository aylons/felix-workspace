#!/usr/bin/env python3
"""Bastion end-to-end test (Gustavo approved 2026-11-20, voice call).
For each target: check the Oracle Cloud Agent 'Bastion' plugin desired state,
create a managed SSH session, wait for ACTIVE, SSH through it (via the runtime
CONNECT proxy, since direct egress SSH is reset), run hostname/uptime, then
delete the session. Read-only on the targets themselves."""
import json, os, re, shlex, subprocess, time

OCI = os.path.expanduser("~/bin/oci")
TENANCY = "ocid1.tenancy.oc1..aaaaaaaaehwir4a5qdnymhuj6xclesydo52cdhmd45gvmjvx7m5j2vt7stfq"
TARGETS = {
    "test-node-b1": ("ocid1.instance.oc1.us-chicago-1.anxxeljrpfuwngqcfktme7ekbzzw5xybi6fyld6i27onvyepmffu67ftmkjq", "10.0.0.186"),
    "bruno-home":   ("ocid1.instance.oc1.us-chicago-1.anxxeljrpfuwngqc4qifhw4fdztfsdn7sywyjcmv6kux36dxtjjsabeozohq", "10.0.0.20"),
}
KEYDIR = "/tmp/bastion-test"
KEY = os.path.join(KEYDIR, "id_ed25519")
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
        raise RuntimeError(f"no JSON (rc={p.returncode}): {out[:200]} | {p.stderr[:200]}")
    return json.loads(out[min(idx):])

def main():
    os.makedirs(KEYDIR, exist_ok=True)
    if not os.path.exists(KEY):
        run(["ssh-keygen", "-t", "ed25519", "-N", "", "-f", KEY], 30)
    bastions = oci_json(["bastion", "bastion", "list", "-c", TENANCY, "--all"])
    active = [b for b in bastions["data"] if b.get("lifecycle-state") == "ACTIVE"]
    if not active:
        log("RESULT: no ACTIVE bastion found"); return
    bid = active[0]["id"]
    log("bastion id:", bid)

    results = {}
    for name, (ocid, ip) in TARGETS.items():
        log(f"== {name} ({ip}) ==")
        sid = None
        try:
            inst = oci_json(["compute", "instance", "get", "--instance-id", ocid])
            plugins = (inst["data"].get("agent-config") or {}).get("plugins-config") or []
            bp = [pl for pl in plugins if pl.get("name") == "Bastion"]
            log("Bastion plugin desired-state:", bp[0].get("desired-state") if bp else "NOT LISTED")

            details = json.dumps({"targetResourceId": ocid,
                                  "targetResourceOperatingSystemUserName": "ubuntu"})
            sess = oci_json(["bastion", "session", "create-managed-ssh",
                             "--bastion-id", bid,
                             "--ssh-public-key-file", KEY + ".pub",
                             "--target-resource-details", details,
                             "--session-ttl-in-seconds", "1800",
                             "--display-name", f"felix-test-{name}"])
            sid = sess["data"]["id"]
            log("session created:", sid)
            state = None
            for _ in range(40):
                time.sleep(10)
                s = oci_json(["bastion", "session", "get", "--session-id", sid])
                state = s["data"].get("lifecycle-state")
                if state in ("ACTIVE", "FAILED", "DELETED"):
                    break
            log("session state:", state)
            if state != "ACTIVE":
                results[name] = f"session did not activate ({state})"
                continue
            cmd_tpl = (s["data"].get("ssh-metadata") or {}).get("command", "")
            m = re.search(r"@([a-z0-9.-]*oraclecloud\.com)", cmd_tpl)
            if not m:
                results[name] = f"could not parse bastion host from ssh-metadata: {cmd_tpl[:160]}"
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
