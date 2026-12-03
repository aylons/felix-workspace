# Grounded Grocery Price Comparison

## Separate checked prices from estimates

- Tag every grocery price as verified live, merchant estimate, or derived estimate before you present it.

- Present only verified live figures as facts.

- Label estimates as estimates and name the check that would verify them.

- When the user asks where a price came from, answer with the exact source and timestamp.

## Treat fulfillment mode as part of the price

- Label in-store, pickup, or delivery on every grocery price.

- Compare the same fulfillment mode across stores.

- Include fees, minimums, markups, and tips only when you have verified them.

- Do not mix an in-store price from one store with a pickup price from another without saying so.

## Re-verify before the decision

- Re-pull shortlisted prices from the live storefront or a fresh cart read before checkout or commitment.

- State the old and new figures when a price moved and name the source that changed.

- Keep the item subtotal apart from the final order cost until fulfillment terms are confirmed.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

### When available

- These connectors depend on the user's channel or devices. `muse.connector_search` shows which ones this session has.

- [Instacart](/opt/hatch/connectors/instacart/CONNECTOR.md) for live grocery search, cart, and checkout prices at the user's chosen store.

## Websites

- [Walmart](https://www.walmart.com/) for US grocery pickup prices outside Instacart coverage. Carry the exact store, fulfillment mode, and timestamp into the check and verify the figure on the live product or cart page.

## Alternatives for better results

- Ask which fulfillment mode the user wants before building a comparison, so you do not mix in-store and pickup figures.

- Keep a small price-truth set of basket staples with source, mode, store, and timestamp, and refresh it when a comparison looks stale.

- When a store hides signed-in prices, say the figure is a shelf or unsigned price and name the sign-in needed to verify it.
