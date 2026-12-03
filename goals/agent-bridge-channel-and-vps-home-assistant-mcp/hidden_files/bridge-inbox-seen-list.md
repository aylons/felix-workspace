# bridge-inbox seen list (dedupe aid for bridge-inbox-poll workers)
# Message IDs here have already been triaged by Felix. The poller's server-side
# ack should prevent re-delivery; this list is a fallback: if a message ID below
# appears in a poll, do NOT re-alert Gustavo — just note the re-delivery in the
# run report and flag the ack anomaly.
#
# Format: <msg_id> | <ISO local time triaged> | <one-line summary>

msg_12800d66112a | 2026-10-12T15:05 CDT | scout: eBay 198436490193 I226 dual-port NIC verification passed $45 gate ($42.55 landed) — ACKED 0 on server, likely to re-deliver
