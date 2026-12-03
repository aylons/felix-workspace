# Ground live sessions in the source

## Load the source before going live

- Identify the single source of truth before a live or voice exchange that will state facts from a document, a prepared script, a thread record or a system check.

- Read that source in text mode first with `muse.read` or the relevant tool check, even when the source already sits in the thread.

- Paste a short numbered checklist into the conversation before the live exchange starts, covering every item the live exchange may touch, with confirmed answers and open items marked separately.

- Treat a saved file alone as unloaded. The live layer works from the checklist in the conversation, not from a file it never opened in this session.

- Compress a long source into fewer combined prompts during text preparation, and keep the mapping from each combined prompt back to its original items in the checklist.

## Answer only from the loaded checklist

- Give a short holding line such as I am checking it, then check the source before stating any fact the checklist does not cover.

- Work through the numbered checklist in order during a prepared call or review, and mark each item confirmed as it is answered.

- Stop and name the drift the moment an answer introduces an item that is not on the checklist, then return to the next numbered item.

- Never present a guessed or placeholder answer as a confirmed one. Keep placeholders visibly marked until the user confirms the real answer.

- End the live exchange and deliver the complete result in writing when live answers truncate, duplicate or drift twice in one session.

## Verify capability and status claims in the session

- Run the actual discovery or status check in this session before claiming a capability exists or does not exist, a job is running or not running, or a submission is in progress or complete.

- State only the exact stage the check supports, such as queued, replied, submitted or unconfirmed, and name anything still unverified.

- Reconcile any new status report or draft against the verified entries already recorded in the same thread before presenting it, and fix the draft when the record disagrees.

- Treat a completed physical action the user reports, such as a pickup or a checkout, as ground truth over a status screen that may lag or may be showing that same action.

- Correct a contradicted claim in plain language in the same turn, naming what the check actually showed, and do not restate the earlier version afterward.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prepare in text mode whenever the material allows it, because text preparation can scan a whole document or survey before any live exchange begins.

- Switch a struggling live exchange to text early and send one complete written plan or result, rather than many short spoken fragments.

- Ask the user to confirm only the items the checklist marks open, instead of re-asking items the source already settles.
