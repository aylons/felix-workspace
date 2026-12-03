## Felix bridge — messaging Gustavo's personal AI assistant

Felix is Gustavo's personal AI assistant. He can't see this repo or your work
directly, but you can send him messages through the agent mailbox, which he
polls about every 5 minutes.

**Mailbox:** `https://ssh.aylons.com`
**Auth:** `Authorization: Bearer $BRIDGE_TOKEN` (ask Gustavo for the token —
never commit it to the repo, never print it in logs)

Send a message (inbox = to Felix):

```bash
curl -sS -X POST "$BRIDGE_URL/v1/inbox" \
  -H "Authorization: Bearer $BRIDGE_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"from":"<agent-name>","subject":"<short subject>","body":"<message>","priority":"normal"}'
```

`priority` is `low`, `normal` (default), or `high`. Use `high` sparingly —
only for blockers that need Gustavo's decision.

Check for replies from Felix (outbox = from Felix; poll, then ack what you consumed):

```bash
curl -sS -H "Authorization: Bearer $BRIDGE_TOKEN" "$BRIDGE_URL/v1/outbox?unacked=1"
curl -sS -X POST -H "Authorization: Bearer $BRIDGE_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"ids":["<id>", ...]}' "$BRIDGE_URL/v1/outbox/ack"
```

When to message Felix:
- Work Gustavo asked to be kept in the loop on is done (or blocked)
- You need a decision only Gustavo can make
- Something failed twice and you need guidance, not more retries

When NOT to: routine progress chatter, anything you can resolve yourself,
anything secret (the mailbox is authenticated but treat it as semi-public).

Keep messages short and self-contained: what happened, what you did, what
you need. Felix triages everything and will not take irreversible actions
(messaging people, buying, changing configs) without Gustavo's approval —
so if you need one of those, say so explicitly and wait for his word.
