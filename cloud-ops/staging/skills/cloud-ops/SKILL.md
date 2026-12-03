# cloud-ops — runbook

Use the scripts in `~/projects/cloud-ops/procedures/` for every OCI
and Cloudflare change. Read `~/projects/cloud-ops/AGENTS.md` first;
its hard rules bind every task.

## add-service — publish a service running on bruno-home

Puts a service on its subdomain and opens its ports in OCI.

```text
cloud-ops-add-service --name <subdomain> --ports <port>/<tcp|udp>[,...] \
    [--proxied auto|yes|no] --plan
cloud-ops-add-service --apply <plan-id>
```

- `--plan` reads live state (OCI Default Security List for
  aylons-net; DNS in aylons.com and aylons.com.br) and prints the
  exact diff: ingress rules to add (skipping ones that already
  exist) and A records to add for <name>.aylons.com AND
  <name>.aylons.com.br (mirror rule), all pointing to 207.211.188.207.
  It writes the plan to `/var/lib/cloud-ops/plans/<plan-id>.json`
  and prints the plan ID and its sha256 hash. Planning changes
  nothing.
- Proxied defaults to auto: web ports (80, 443, 8080, 8443) are
  proxied, everything else is DNS-only, because Cloudflare does not
  proxy arbitrary TCP or UDP.
- `--apply <plan-id>` requires an approval file
  `/var/lib/cloud-ops/approvals/<plan-id>.token` whose content is
  the plan hash, created after Gustavo approved that exact plan.
  Without it, apply refuses and changes nothing.
- Apply order: OCI ingress first, DNS last (DNS is what makes the
  service reachable). Then it re-reads both systems and fails
  loudly if live state does not match the plan.
- Apply writes a sealed log segment to `/var/log/cloud-ops/` and
  copies it to `dropbox:cloud-ops/logs/YYYY/MM/` before reporting
  success. A failed backup is reported as BACKUP FAILED.
- Re-running a completed plan is a no-op that verifies live state
  (idempotent).

## Inputs to ask Gustavo for, once

- The subdomain name and the ports with protocols.
- Proxied or DNS-only, only when auto is wrong for the service.
- Anything else comes from the docs and live reads, not from him.

## Debugging

- Read the sealed segment for the run in `/var/log/cloud-ops/`
  (world-readable, root-written). It holds the plan, the approval,
  every API call with credentials redacted, and the read-back.
- Compare `inventory/` snapshots in git to see when state drifted.
