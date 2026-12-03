# Reconcile store pickups

## Enumerate every order and slip

- List every order in the pickup run before judging any single ticket, and give each order its own slip or pickup numbers as well as its master order number.

- Treat a master order number and a pickup slip number as different identifiers, and quote the pickup slip number at the desk because a clerk may not find the master number.

- Count the pages of every slip and say which pages you have actually seen, so a first page of three never stands in for the whole slip.

- Mark any slip or page you have not seen as unreconciled, and never call a pickup accounted for while one is still unseen.

## Reconcile paper against the physical load

- Match each slip line to a physical item the user reports loading or seeing, line by line, before the user leaves the store area.

- Treat a gate pass quantity column as non-evidence when the pass is printed at entrance time, because it can show zero picked up for every line regardless of what was loaded.

- Trust the user physical report over paperwork when the two conflict, and recheck the source documents before changing a conclusion either way.

- Flag any line that is neither physically confirmed nor explained, and name the decision it blocks, such as a build step that needs that material today.

## Hold a verified conclusion

- State the reconciled result once, with the slip numbers and the items each slip covers, so the user can correct a specific line instead of the whole picture.

- Never reverse a verified reconciliation just because the user repeats a different premise, and recheck the slips first and show what changed if new evidence appears.

- Weigh the return cost while the user is still near the store, and say plainly when turning back now is far cheaper than returning from home later.

- Close the run by recording which items came home, which are still owed, and which later stage needs the owed items.

## Available connectors

- [Gmail](/opt/hatch/connectors/gmail/CONNECTOR.md) for order confirmations, pickup ready notices and locker codes that identify the slips to reconcile.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Home Depot](https://www.homedepot.com/) for guest aisle, bay and stock checks during a pickup run. Carry the exact product name into `browser.browse` and verify aisle and stock there without signing in.

- [Menards](https://www.menards.com/) for pickup order detail and rebate paperwork. Carry the pickup slip number into `browser.browse` and verify which lines belong to that slip.

- [Lowes](https://www.lowes.com/) for locker pickup status and hold deadlines. Carry the order number into `browser.browse` and verify the hold window before promising a pickup time.

## Alternatives for better results

- Ask the user for a photo of every page of every slip at the desk, because one missing page is where an unreconciled order usually hides.

- Do a physical count at the car before leaving the lot, because that is the last cheap moment to catch a missing line.

- Keep every picking ticket and receipt together after the run, because rebate and return claims later need the full paper set.
