# Escalate the browser before calling the user

## Treat a blocked browser as a fingerprint problem

- Treat a failure in a webdriver driven or headless browser as a fingerprint artifact first, not as proof that a site needs a human.

- Do not ask the user for clicks, a CAPTCHA solve or a login on the strength of a webdriver failure alone.

- Remember that the same page can open cleanly in a normally launched browser after a driven browser is walled, as Accelerant surveys and the Wiley and Ovid portals both showed.

## Escalate the automated routes first

- Work through the automated routes in order before you involve the user, and name each route you tried when you report the result.

- End the escalation at a normally launched Firefox with a full profile, with no webdriver flag and no marionette, driven on a viewable display.

- Use the full profile the task needs, such as a staged clone of the working profile, so the session carries the cookies, logins and settings the site expects.

- Drive that browser with xdotool and screenshots under Xvfb where the session needs it, using the survey pattern that already works for gated pages.

- Keep the pace human while you escalate, one paper or one search at a time, and never turn a single request into a bulk crawl.

## Call the user only after the clean launch fails

- Ask the user for a human step only after the normally launched Firefox with a full profile has also failed on the same page.

- Say plainly what you tried, what each route did and what the clean launch showed, so the user can judge whether a human step is really needed.

- Keep the session parked on the gate page and a runner standing by before you invite any solve, so a short lived token is used inside its window.

- Hand a CAPTCHA that survives escalation to the user through the captcha_live_handoff method, with a live view clipped to the CAPTCHA frame.

## Verify the route before you claim it

- Confirm the page actually loaded, the entitlement or login is recognized and no bot check is blocking the next step before you report success.

- Record what worked and what did not, with the route and the page, in the task spec or portal registry, so the next attempt starts from the proven route instead of researching it again.

- Treat a human step as a fallback for a check that genuinely resists the clean launch, not as the default for a walled page.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Try an author copy or an open copy first for a paywalled paper, because a copy that is already open needs no portal at all.

- Reuse the survey stage session pattern for any gated page, since the same normally launched browser that passes a survey gate also passes a portal gate.
