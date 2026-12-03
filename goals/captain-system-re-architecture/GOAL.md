# Captain system re-architecture

Goal ID: goal_1f9fb409d373
Goal slug: captain-system-re-architecture

## Description
Re-architect the Faifo captain system so the LLM owns understanding while deterministic code owns only validation, persistence, and state transitions on typed records. Gates become first-class typed records, dispatch becomes an explicit procedure call, and captains get per-captain process isolation. This is distinct from the earlier gate-loop fix.
