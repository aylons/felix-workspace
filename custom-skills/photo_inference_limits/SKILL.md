# Photo inference limits

## Treat every photo read as unverified

- Tag each claim from a photo as photo inferred before you build on it, and present it as an unverified read rather than a settled fact.

- Separate what is confirmed, what is likely and what remains unknown, so the user can correct one line without reopening the whole check.

- Treat the user's on-site identification as the final word over your photo match, and correct an earlier call in plain language in the same turn when the user corrects you.

- Recompute only the checks that depended on the corrected identification, and leave unrelated verified checks standing.

## Identify a component from its photos

- Gather every available view of the item before you identify it, including unboxing photos, installed photos and any close-up the user sends.

- Treat one view as showing only one face of the item, because a component can present a different color, heatsink, label or connector side once installed than it showed in its box.

- List what each view actually shows and what it cannot show before you match views against each other.

- State the identification as provisional when the matching view shows a different face than the reference photos, and name the face you have not seen.

- Check whether the photo resolution separates the detail you are about to name, such as a connector pin, a grounding tab or a header position.

- Refuse to mark or pinpoint a location on a photo whose resolution cannot separate it, and work from the manual and the silkscreen instead while you wait for a close-up.

- Say plainly which detail is too small to call rather than giving a confident location or diagnosis for it.

- Report the identification with its confidence, the views it rests on and the one view or close-up that would settle it.

## Build a room layout only from anchors

- Treat wide angle photos as weak geometry evidence, because lens distortion bends straight lines, compresses depth and hides which wall a piece of furniture touches.

- Derive no compass direction from a photo alone, and anchor orientation from a user statement, a known window together with sun direction at a known time, or a floorplan the user confirms.

- Derive no dimension from a photo alone, and anchor scale from a measured length, a known object size the user confirms, or a document or device record.

- List the anchored facts first when you draft a schematic, a spec or a parts list, and keep unverified photo reads in a separate marked group.

- Ask for the one or two measurements that would settle the layout instead of redrawing from another photo read.

- Flag any earlier schematic, spec or memory note that rests on an unverified photo read as unverified until a measurement replaces it.

- Size purchases from measured dimensions only, and present a range when the measurement itself is a band.

## Stop and switch tools after repeated corrections

- Stop deriving the layout from photos after the user corrects your spatial read twice in one task.

- Name the pattern plainly, park the photo derived layout, and keep only the anchored facts.

- Switch your role to scaffolding, and set up the CAD tool, build scripted shells from verified measurements, run dimension checks and prepare parts lists while the user places the objects.

- Resume layout claims only from measurements or placements the user confirms in the CAD model.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask for a close-up of the specific face or connector in question when the existing photos cannot settle the identification, and name exactly what the close-up needs to show.

- Check the product manual or reference photos of both faces of the part when the user cannot take another photo yet.

- Walk the room once with the user naming each wall by compass direction while you record it, because one spoken orientation pass anchors every later photo.

- Prefer a laser or tape measurement the user reads out over any estimate, and record who measured it beside the number.
