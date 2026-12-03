# Verify delegated findings

## Triage every delegated finding

- Treat findings from scout agents, Faifo intake messages and any agent report as unverified claims until you check them.

- Verify before the user sees the claim when it asserts a price, an availability, a model identity or a promo outcome. Repeat check-ins and already verified repeats do not need another pass.

- Note the observing account and the timestamp. Coupon-scoped prices look different to different sessions.

## Check the live source

- Open the live listing or page yourself with `browser.spawn_task` and compare what you see with what the agent reported.

- Decompose the price into a stack: list or sale price, any coupon visible in your session, the coupon scope and minimums, and the shipping origin. Record the stack, never a bare price.

- Match the photos and the variant against the title. Bait pricing hides an accessory or paper only variant behind the headline number.

- If a check is blocked, such as a CAPTCHA during an audit scoped check, stop and report instead of guessing.

## Feed the correction back

- Send targeted correction feedback through the bridge outbox to the originating agent, routing by kind: tooling or API builds to system_developer, code bugs to opencode, architecture questions to lead_engineer, critical attention or purchases to operator.

- Say exactly what the agent misread and what would have caught it. One concrete case beats general advice.

- Keep the feedback scoped to the finding. Do not rerun the agent's whole job for it.

## Relay the verified version

- Present the verified finding with a short verification note: what you checked, what matched and what differed.

- When verification fails or stays inconclusive, say so plainly and name what remains unknown. Do not pass an unchecked claim along as a fact.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the reporting agent for the raw price stack at report time when the pattern repeats: list price, applied coupons, observing account and timestamp.

- Prefer the live source over a third party read of a promo. A screenshot or an OCR of a coupon is not confirmed until the cart shows it.
