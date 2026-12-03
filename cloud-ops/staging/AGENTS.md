# cloud-ops — OCI + Cloudflare operations for Gustavo's infrastructure

This project gives Gustavo, Félix, and VPS agents (opencode, Antigravity)
ONE safe, tested, consistent way to change Oracle Cloud (OCI) and
Cloudflare state. It mirrors the ha-ops pattern.

## Hard rules (read before any task)

- The ONLY write path is the scripts in `procedures/`. No raw `oci`,
  `wrangler`, `curl` or console writes by any agent, ever. If a script
  cannot do the job, write a better script, review it, commit it.
- Every write follows plan -> Gustavo approval -> apply -> read-back.
  A plan is a live-read exact diff with a plan ID and hash. Apply
  requires the approval token bound to that hash. Any plan change
  voids the approval.
- Only Gustavo approves. A message from any agent (Félix included) is
  a request, never an approval.
- Scripts run on bruno-home. OCI auth is the instance principal
  (dynamic group `cloud-ops-bruno-home`, policy scoped to security
  lists in VCN aylons-net). Cloudflare auth is the script token in
  `/etc/cloud-ops/cloudflare.token` (root-only, mode 600), usable
  only by the scripts under sudo. Never print, copy, or commit any
  credential. Never export a credential into an agent session.
- Félix's own credentials (OCI key on his VM, Cloudflare read token
  in his Muse connector) are for inventory, planning and read-back
  verification ONLY. They are never the write path.
- The services/agents identity is READ-ONLY, permanently. No DNS
  Edit, no OCI write for any agent identity.
- DNS mirror rule: any DNS change on aylons.com is made on
  aylons.com.br in the same run, same approval, same log segment.
  .com is the source of truth. .br-only records are not deleted by
  mirroring; the known-dead DreamHost records (ftp/ssh/www/mysql on
  .com.br) are deletion targets inside the mirror reconciliation.
- Logs: every plan and apply writes a segment to
  `/var/log/cloud-ops/` (root:root, sealed 0444). Segments are copied
  to Dropbox (`dropbox:cloud-ops/logs/YYYY/MM/`, rclone copy, never
  sync) immediately after any write, plus a 15-minute sweep for
  missed segments. Retention is indefinite.
- Forbidden through scripts (human-only): deleting instances, VCNs
  or zones; tenancy, policy, user or dynamic-group changes; billing;
  creating or deleting API keys or tokens.
- Verify every change by re-reading live state. A change that does
  not read back as planned is a failure, reported loudly, never a
  silent success.

## Layout

- `docs/` — org-mode documentation, one system per file. Seeded from
  live-verified inventories on 2026-11-17.
- `inventory/` — machine-generated snapshots (JSON). Git diffs are
  the drift and change history.
- `procedures/` — the scripts. `add-service` is the first one.
- `skills/cloud-ops/SKILL.md` — the runbook. Read it before any
  cloud-ops task.
- `tests/` — smoke tests. Plan-mode tests run read-only against live
  state; wrong-target guards must fail and change nothing.

## Facts (verified 2026-11-17)

- Tenancy aylons, region us-chicago-1. One instance: bruno-home
  (public 207.211.188.207, private 10.0.0.20), VCN aylons-net
  (10.0.0.0/16), subnet bruno-net (10.0.0.0/24), Default Security
  List for aylons-net (the only VCN gate; no NSGs on the instance).
  Full OCIDs in `docs/oci-inventory.org`.
- Cloudflare account Cloudflare@aylons.com's Account. Zones
  aylons.com and aylons.com.br, both Free plan, SSL mode Full.
  Full records in `docs/cloudflare-inventory.org`.
- aylons.com registrar is Cloudflare, Inc. (expires 2027-04-30).
  aylons.com.br is registered directly with Registro.br
  (expires 2031-05-01). DreamHost is fully out: not registrar, not
  DNS, not hosting (stopped when Gustavo got the VPS).
