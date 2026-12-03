---
id: regis-weekly-standing-requests
title: Weekly standing-requests list to Regis
enabled: true
owner: goal:weekly-standing-requests-list-to-regis
mode: task
schedule:
  kind: weekly
  timezone: '@user.current'
  time: 09:28:22
  dow: [Mon]
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  tags: [cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"167d7928-7c6b-4ffd-a078-30f3214a0064"}'
  presentation_locale: en-US
---
Weekly standing-requests refresh to Regis (Gustavo's standing instruction, 2026-11-27): keep Regis briefed on Gustavo's standing orders, processes, and long-term requests without Gustavo having to re-explain them. First edition of the list was compiled 2026-11-27 at ~/workspace/regis-weekly/standing-requests-2026-11-27.md — use it as the template and update it, do not rebuild the structure from scratch.

Each run:
1. Refresh the SOUL.md / MEMORY.md mirror on bruno-home: copy /home/hatch/SOUL.md and /home/hatch/MEMORY.md to /home/felix/from-regis/soul-memory/ via scp (ProxyCommand `python3 /home/hatch/workspace/agent-bridge/tsconnect.py %h %p`, key /home/hatch/.ssh/id_ed25519, UserKnownHostsFile /home/hatch/.ssh/known_hosts, host felix@100.78.234.86; mkdir -p the target dir first via ~/workspace/agent-bridge/ssh-vps.sh). Verify with md5sum that the mirrors match the live files.
2. Write a new dated edition of the list at ~/workspace/regis-weekly/standing-requests-YYYY-MM-DD.md, same sections as the 2026-11-27 edition: standing orders, processes, long-term requests & open threads, pre-approvals, hard gates / never-do list. Sources: ~/MEMORY.md, ~/SOUL.md, ~/AGENTS.md, ~/memory/*.md and ~/memory/episodes/, plus chat history (chat.list / chat.read_messages on the main chat and side chats) for anything new since the last edition. Every item traces to a real source with a date; never invent items, dates, or limits; drop items that have since closed. Never include sensitive values: no passwords, codes, card numbers, document numbers, or balances.
3. Copy the new edition to bruno-home at /home/felix/from-regis/standing-requests/standing-requests-YYYY-MM-DD.md (mkdir -p first).
4. Send Regis a Matrix message: write it to ~/workspace/agent-bridge/matrix-felix/msg-e2e-regis-YYYY-MM-DD-weekly-list.txt, then send with `cd ~/workspace/agent-bridge/matrix-felix && ./run-e2e.sh send '!W-RjZux2dkF0i-nH60XvSdi-5QlxhaVRPPEOoe8S-ws' <file>`. The message gives the mirror paths for SOUL.md/MEMORY.md, the path of the new list edition, and a short summary of what changed since last week (or "no material changes" when true). Verify the send in ~/.config/felix-matrix/sent-e2e.log (ok:true + event_id); if the send fails, retry once after a few minutes, then report the failure to the main chat.
5. Log the run to ~/memory/YYYY-MM-DD.md (one line) and add a timeline entry on tracked item goal_bbe1e7c3e25a.

Report to the main chat ONLY if the Regis send failed or something in the refresh needs Gustavo's decision. Otherwise stay silent — this is a routine Felix-to-Regis heartbeat, not something Gustavo needs pinged about weekly.
