# Handler contract — felix.paper_request (Faifo intake for paperfetch)

When the bridge-axi-wake worker claims an AXI request with
`target="felix"`, `procedure="felix.paper_request"`, handle it as follows.
Standing authorization: MEMORY.md Pre-approvals #11 (Gustavo, 2026-12-03) —
requests from Gustavo, from Hiển Anh via WhatsApp, and from Regis via Matrix
are pre-authorized; no per-request approval. Human pace and the ban on
automated/systematic publisher fetching and anti-bot circumvention bind.

## Params
`{service: "paperfetch", cli: "/home/felix/paper-retrieval/paperfetch",
  requester: gustavo|hienanh|regis, channel: chat|whatsapp|matrix,
  delivery: chat|whatsapp|regis-inbox,
  doi? | url? | title? (+ author?, year?), pick?}`

## Steps
1. Run the CLI on bruno-home (via `~/workspace/agent-bridge/ssh-vps.sh`):
   `paperfetch request --doi <doi> --requester <r> --channel <c> --delivery <d>`
   (or `--url …` / `--title … --author … --year …`; add `--pick N` when the
   requester has chosen from a needs_pick list).
2. Act on the manifest `status`:
   - `already_in_library` / `fetched_open_access` → deliver the PDF
     (`pdf_path` in the manifest) via the delivery channel (below).
   - `needs_pick` → send the requester the ranked candidate list (number,
     title, authors, year) and ask for the number; resubmit with `--pick N`
     when they answer. Never pick silently.
   - `awaiting_portal_step` → the paper needs the human-paced USP portal
     route. Tell the requester it is queued for the portal step. The reach
     session (`reach/start-reach-stack.sh`) opens the article
     (`article_url`, route in the task JSON under
     `~/paper-retrieval/state/portal_tasks/`); after the PDF is downloaded
     into the reach session, file it with
     `paperfetch complete-portal <task_id> --file <downloaded.pdf>`, then
     deliver via the channel.
   - `failed` → report the error honestly to the requester and to Gustavo.
3. Settle the AXI request with the manifest JSON as the result (status,
   pdf_path/task_id included).

## Delivery channels
- `whatsapp` (Hiển Anh, or Gustavo test): 
  `~/workspace/agent-bridge/send_hienanh_whatsapp_document.py --to <number> --remote-file <pdf_path on bruno-home> [--caption …]`
  (Hiển Anh = 13098257262; Gustavo test = 18725295667.)
- `regis-inbox` (Regis): copy the PDF to boring-node
  `~/regis-inbox/reading/` (the established drop, via `ssh-boring.sh`) and
  note it in the Matrix room.
- `chat` (Gustavo): report the filed path in chat; attach on request.

## Registration status (2026-12-03)
`felix.paper_request` is a doorbell-class procedure on the EXISTING `felix`
endpoint (ONLINE, HTTP_POLL, governance domain) — the same mechanism as
`felix.whatsapp_doorbell` and `felix.matrix_doorbell`, which are likewise not
rows in `hub_procedures` yet complete daily. Catalog registration (a
`hub_procedures` Level-2 row) would require a code change to
`services/scout/faifo/catalog_sync.py` in aylons' Faifo repo plus a
faifo-felix-edge restart; that is a governance-owned change — see
`~/paper-retrieval/service/FAIFO_REGISTRATION.org` on bruno-home for the
ready-to-apply registration spec.
