---
id: ada-model-domain-architecture-reminder-nov24
title: 'Remind Gustavo: deeper Ada / model-domain architecture conversation'
enabled: true
owner: goal:model-and-ai-infrastructure-domain-architecture
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-11-24T19:07:21
delivery:
  - chat_id: 4c750d53-032f-49b0-aadd-b38f533b4544
metadata:
  tags: [cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"4c750d53-032f-49b0-aadd-b38f533b4544","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Remind Gustavo, in this chat, of the parked deeper architecture conversation he asked to be reminded of later today (Tue 2026-11-24).

Context to include in the reminder, briefly:
- He rejected the Neon Ada-fix spec as a basis to act on Nov 24 ~11:24 CST and said explicitly: do not act yet.
- His stated directions: (1) each captain should have its own LiteLLM key, even if models/settings are identical for now; a shared svc-faifo-captain key is not the direction. (2) Do NOT disable the OpenCode CLI fallback by default — he likes it and says it works well; fix the LiteLLM configuration and who-uses-what instead. (3) Intent precedence must be handled at protocol level, not as a local patch. (4) He wants to explore a dedicated domain to own the LLM layer and possibly other AI infrastructure, as suggested in another thread.
- Nothing has been implemented and nothing has been submitted to Ada.
- Review note: ~/workspace/agent-bridge/ada-neon-spec-gustavo-review-2026-11-24.md ; underlying files: ~/workspace/agent-bridge/ada-hydrogen-assessment-2026-11-23.md and ~/workspace/agent-bridge/ada-neon-fix-spec-2026-11-23.md
- Tracked item: Model and AI infrastructure domain architecture (goal_e87641397aeb)

Deliver the reminder as a short message asking if he wants to have that architecture conversation now. Do not implement anything, do not submit anything to Ada, and do not re-present the Neon recommendations as approved.
