# Gustavo review of Neon Ada-fix spec — 2026-11-24 ~11:24 CST

Status: REJECTED as a basis to act. Parked for a deeper structural architecture conversation later today (reminder set). Nothing implemented, nothing submitted to Ada.

Gustavo's points, in his words as heard (voice message, some phrasing garbled):

1. **Per-captain keys, not a shared captain key.** "Each captain should have its own key. Right? And even if they are using the same model of everything, it should each one should have its own. I don't know just feels cleaner like this. Maybe I'm absolutely wrong but feels like the right way even if all the [settings] will be the same for a while."
   → The Neon spec's single `svc-faifo-captain` key for all captains in faifo-felix-edge is NOT the direction.

2. **Keep the OpenCode CLI fallback.** "About the OpenCode CLI fallback by default no no no no no no I like the OpenCode CLI it works well that's not the way to solve it you have to solve the LiteLLM configuration and who uses what."
   → Disabling it by default (Neon Open Question 3, Option A) is rejected. Fix LiteLLM config / key assignment instead.

3. **Intent precedence at protocol level.** He insisted intent must have first precedence, handled as a protocol — not a one-off patch in _detect_defect / _deterministic_consult. Exact wording was garbled in transcription; confirm in the architecture conversation.

4. **A dedicated domain for LLM / AI infrastructure.** "In another thread they told it should be a domain just to keep the LLM and maybe other infrastructure for AI" — he wants this explored in the deeper conversation, broader than Neon's ai_router ownership options as presented.

5. **Stop.** "Don't act on this yet. Don't act on this yet. I have deeper architectural thoughts about this that cannot solve now. Remind me of this later today."

Files this supersedes as an action basis (kept as evidence/spec input, not approval):
- ~/workspace/agent-bridge/ada-hydrogen-assessment-2026-11-23.md
- ~/workspace/agent-bridge/ada-neon-fix-spec-2026-11-23.md
