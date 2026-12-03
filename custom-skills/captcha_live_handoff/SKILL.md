# CAPTCHA live handoff

## Stand by before you invite a solve

- Start the runner or watcher at the gate before you notify the user, so someone is already watching when the solve lands.

- Confirm the browser session is alive and parked on the gate page before you send anything.

- Treat the solve token as short lived at about two minutes, and never ask for a solve while no runner is standing by to use it.

## Clip the live view to the CAPTCHA

- Serve a live view clipped to the CAPTCHA frame region, for example with `x11vnc -clip` on its own port, so the user solves inside the live session from a phone.

- Verify the clipped view actually shows the CAPTCHA frame before you send its link.

- Never substitute a static cropped screenshot for the live clipped view, because the user cannot solve inside a picture.

- Never send only the full desktop view when a clipped view is possible, because finding and zooming the frame on a phone wastes the token window.

## Act inside the token window

- Notify the user immediately when the CAPTCHA appears, with the clipped live view link and a one line note on what to solve.

- Watch for the user signal that the solve is done and click Next or submit yourself within seconds of that signal.

- Click past the gate page yourself after the solve instead of asking the user to navigate further.

## Verify the gate actually passed

- Confirm the next page loaded or the gate cleared before you resume the form or session work, and report only that verified stage.

- Rearm the standby runner and a fresh clipped view before asking for another solve when a token expires, and say plainly that the earlier solve was wasted and why.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Park the session at the gate and prepare the clipped view during other form sections, so the handoff is ready the moment a CAPTCHA appears rather than being built after it.

- Ask the user to signal done in chat the moment they finish the solve, because that signal starts the click that must land inside the token window.
