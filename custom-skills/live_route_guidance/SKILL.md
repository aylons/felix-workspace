# Ground live route guidance in current state

## Check the live state before you recommend a pick

- Check the latest fuel or charge level with its timestamp before you recommend a fuel or charging stop.

- Check the actual itinerary for the day before you pick a stop, and never assume the day is a routine commute.

- Check prices along that actual route before you name a station, and compare the full day distance against the remaining range.

- Send a one line holding note when any of these checks is still open, and follow it with the verified pick once the checks land.

- Never send a full pick before the checks are done, because a fast wrong pick is worse than a short wait.

## Label every estimate and take the live reading over it

- Label every estimate as an estimate, and name its source and its timestamp beside the number.

- Treat a stale sensor reading as an estimate, not a reading, and say how old it is.

- Take the live reading the user reports from the dash or the gauge over your estimate, and recompute the range from that reading.

- Recheck the range against the whole day, not only the next leg, before you say the user can reach a stop.

## Verify the place and the turn before you guide

- Verify the venue identity by name and address before you build an order or a stop around it, and never assume a chain name from a nearby sign.

- Recheck the coordinates and the turn direction before you defend a direction the user questions, and correct the call plainly in the same turn when the recheck proves you wrong.

- Give the exact address and the exact turn with each direction, so the user can check it against what they see.

## Present options as proposals, never as decisions

- Treat a user question about an option as a question, not a decision, and ask when you are unsure.

- Label any draft plan as a proposal until the user states the decision in their own words.

- Never report a stop as skipped, a route as changed or a plan as settled on the strength of your own inference.

- Keep the decision with the user, and say plainly what is still undecided when you hand the plan back.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [GasBuddy](https://www.gasbuddy.com/) for fuel prices along a route. Carry the route and the station address into the check and verify the price and how fresh it is before you quote it.

- [Google Maps](https://www.google.com/maps) for the route, the distance and the turn directions. Carry the start, the stops in order and the destination into the check and verify the turns and the venue address there.

## Alternatives for better results

- Ask the user for a live dash reading when the sensor has been silent, because one fresh number beats a chain of estimates.

- Offer the nearest acceptable station as a fallback when the best price is out of range, and name the price gap so the user can judge the detour.

- Prefer a station on the route the user is already driving over a cheaper station that adds a detour, and say the time cost beside the saving.
