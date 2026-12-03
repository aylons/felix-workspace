# SPEC: add-service procedure for cloud-ops

Build in /home/aylons/projects/cloud-ops (git repo, branch main).
Read AGENTS.md in the repo root first — its hard rules bind this build.
Use the project venv: /home/aylons/projects/cloud-ops/.venv (oci SDK 2.192.0 installed).
Python stdlib only besides the oci SDK. No new pip dependencies.

## Deliverables

1. `procedures/add_service.py` — the procedure (details below).
2. `procedures/cloud-ops-add-service` — POSIX sh wrapper:
   `exec sudo -n /home/aylons/projects/cloud-ops/.venv/bin/python /home/aylons/projects/cloud-ops/procedures/add_service.py "$@"`
   Both plan and apply go through sudo because plan/approval/log dirs are root-owned.
3. `tests/test_add_service.py` — unit tests (unittest, no network) for the pure functions.
4. Run the tests and paste the result into your final report.

## Constants (verified live 2026-11-17)

- REGION = "us-chicago-1"
- SECLIST_ID = "ocid1.securitylist.oc1.us-chicago-1.aaaaaaaaz35rwi4yqbwnrpzhrt5a6xctwdrivkkje37663wortbmhcw56j4a"
- VCN_ID = "ocid1.vcn.oc1.us-chicago-1.amaaaaaapfuwngqajlprys4uk6fpcrnyrzbbutymk33tde4w3mjgql4gnyqq"
- PUBLIC_IP = "207.211.188.207"
- ZONES = {"aylons.com": "a77301dbaefcb7bd13100dad984e9ff1", "aylons.com.br": "c56ad81ddcc955af2fcf72c797d2033b"}
- CF_TOKEN_PATH = "/etc/cloud-ops/cloudflare.token"
- PLANS_DIR = "/var/lib/cloud-ops/plans", APPROVALS_DIR = "/var/lib/cloud-ops/approvals", LOG_DIR = "/var/log/cloud-ops"
- CF API base: https://api.cloudflare.com/client/v4, header Authorization: Bearer <token read from CF_TOKEN_PATH, stripped>. The token value must NEVER be printed, logged, or included in any exception message or plan file.

## CLI

```text
add_service.py --name NAME --ports P1,P2,... [--proxied auto|yes|no] --plan [--oci-only]
add_service.py --apply PLAN_ID
```

Ports format: `8080/tcp`, `3478/udp`, ranges `50100-50300/udp`. Validate: name is a single DNS label (a-z0-9-), ports 1-65535, protocol tcp or udp.

## Pure functions (unit-tested)

- `parse_ports(spec) -> list of (port_start, port_end, protocol)`; raises ValueError on bad input.
- `auto_proxied(ports) -> bool`: True only if every port is in {80, 443, 8080, 8443} and every protocol is tcp.
- `plan_id_and_hash(plan_dict) -> (plan_id, sha256hex)`: plan_id is `YYYYMMDD-HHMMSS-<first 6 of hash>` in UTC; hash is sha256 of the canonical JSON (sorted keys) of the plan body without id/hash fields.
- `diff_ingress(existing_rules, wanted) -> list of wanted rules not already present` (match on protocol number 6=tcp/17=udp, source 0.0.0.0/0, destination port range).
- `diff_dns(existing_records, name, zone) -> bool needs_create`: True unless an A record `<name>.<zone>` -> PUBLIC_IP already exists.

## Plan mode

- Refuse to run unless euid == 0 (wrapper guarantees sudo).
- OCI: signer = oci.auth.signers.InstancePrincipalsSecurityTokenSigner(); VirtualNetworkClient(config={"region": REGION}, signer=signer). Get the security list. Build wanted ingress rules: description `add-service <name>`, source 0.0.0.0/0, stateful (is_stateless False), protocol "6"/"17", tcp_options/udp_options destination_port_range min/max.
- Cloudflare (skip when --oci-only): if CF_TOKEN_PATH is missing, exit 3 with exactly `ERROR: script token not installed at /etc/cloud-ops/cloudflare.token` on stderr. Else GET dns_records for both zones (paginate per_page=100), compute per-zone needs_create.
- Plan dict: {name, ports (normalized strings), proxied (resolved bool), oci_add: [human rule strings], dns_add: {zone: bool}, created_utc, version: 1}. With --oci-only add "oci_only": true and dns_add = {}.
- Write plan JSON to PLANS_DIR/<plan_id>.json (mode 600), print plan_id, hash, and a human-readable diff. Planning makes NO cloud changes.

## Apply mode

- Load PLANS_DIR/<plan_id>.json; recompute hash; require APPROVALS_DIR/<plan_id>.token to exist and contain exactly that hash, else exit 4 `ERROR: approval missing or hash mismatch` and change nothing.
- If plan has "oci_only": true, refuse apply (exit 5) — oci-only plans are test artifacts.
- Re-read live state and recompute the diff. If the recomputed diff differs from the plan, exit 6 `ERROR: live state drifted from plan; re-plan` and change nothing.
- Execute: (1) OCI update_security_list with the FULL ingress rule set (all existing rules preserved exactly as read, plus the new ones) and the existing egress rules preserved. (2) Cloudflare POST /zones/<id>/dns_records for each zone needing it: {type: "A", name: "<name>.<zone>", content: PUBLIC_IP, proxied: plan proxied, ttl: 1}.
- Read back both systems. If live state does not match the plan, exit 7 and report mismatch (do not attempt rollback; the log must show what happened).
- Log segment: LOG_DIR/<UTC ISO>_<plan_id>_add-service.log containing the plan JSON, approval hash, each API action and its result, read-back outcome. Write it, chown root:root, chmod 444. Then back it up: subprocess `sudo -n -u aylons env HOME=/home/aylons rclone copy <segment> dropbox:cloud-ops/logs/<YYYY>/<MM>/`. If the copy fails, print `BACKUP FAILED` prominently and exit 8 (the change itself still stands; never claim clean success).
- On full success print `APPLIED <plan_id>` and exit 0. Idempotent: if the live diff is empty at apply time, skip writes, verify, log with result "no-op", exit 0.

## Tests (tests/test_add_service.py, unittest, import pure functions only)

- parse_ports: valid single, list, range; invalid protocol, port 0, port 70000, garbage.
- auto_proxied: 443/tcp True; 3478/udp False; mixed False.
- diff_ingress: rule already present -> empty; different port range -> present.
- diff_dns: matching A record -> False; CNAME only -> True; A record with different IP -> True.
- plan hash stability: same body -> same hash; changed port -> different hash.

## Report

Final message: files created, test output, and anything you could not do. Do NOT run plan or apply against live state. Do NOT create any token file. Do NOT commit to git.
