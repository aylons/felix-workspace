# Seat booking confirmation check

## Freeze on a seat question

- Stop the booking at once when the user asks for a seat diagram, asks whether the chosen seats are the best ones, or raises any other open question about the seats while a booking is in flight.

- Hold the seats or leave the checkout untouched while the question is open, and do not complete the purchase to keep a checkout session alive.

- Resume only after the user answers the seat question and confirms the exact seats.

## Check seats against stored preferences

- Read the user's stored seat preferences before you pick seats, and check the candidate seats against each preference.

- Name the exact section, row and seat numbers you plan to book, and say how they match the stored preferences.

- Flag any seat that conflicts with a stored preference before checkout, even when the price or availability looks good.

- Treat a seat map or diagram request as a request to review the real layout, so open the actual seat map for the chosen showtime or event rather than describing seats from memory.

## Confirm before completing

- Show the exact seats and the delivered total together and get an explicit confirmation of the seats before you submit the booking.

- Treat approval of the event, the price or the plan as separate from approval of the seats.

- Record the confirmed seats in your working note so a resumed or retried checkout books the same seats.

## Fix a booking that completed anyway

- Do not cancel and rebook on your own when a booking completed on seats the user did not confirm.

- Check first whether any vouchers or credits used would be returned and whether fees already paid are refundable, and report both answers to the user.

- Ask the user to choose between keeping the seats and rebooking before you change anything.

## Available connectors

- [Ticketmaster](/opt/hatch/connectors/ticketmaster/CONNECTOR.md) for event search, live seat picks with prices, and checkout links for Ticketmaster events.

- [Link by Stripe](/opt/hatch/connectors/stripe-link/CONNECTOR.md) for paying a website checkout with a one-time card.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer the best matching alternative seats alongside the current pick when the first pick conflicts with a stored preference, so the user can confirm a swap in one reply.

- Prefer holding or reserving the seats where the seller allows it, so the confirmation step never races an expiring checkout.
