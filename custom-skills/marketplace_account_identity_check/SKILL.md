# Marketplace account identity check

## Confirm the account before you act

- Read the account shown on the signed in page before you create a draft, send a message, or start a checkout.

- Treat a verification code destination as the identity of the account that signed in.

- Compare the code destination and the signed in account name with the account the user intended.

- Check the saved logins for the marketplace before you assume which login the browser used.

- Name the intended account and the confirmed account in your working note before you act.

## Stop on a mismatch

- Stop before you create or edit anything when the confirmed account differs from the intended account.

- Tell the user which account actually signed in and which account was intended.

- Leave any draft on the wrong account untouched until the user says what to do with it.

- Sign in again only with the login the user confirms for the intended account.

- Record the mismatch and the corrected account before you continue the task.

## Available connectors

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for Marketplace search and listing details.

- [Messenger](/opt/hatch/connectors/messenger_read/CONNECTOR.md) for contacting a Marketplace seller.

- [1Password](/opt/hatch/connectors/onepassword/CONNECTOR.md) for choosing a saved login when signing in.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to confirm the intended account when two accounts for the same marketplace could both be saved.

- Keep a short note of which account is used for buying and which account is used for selling, and check it before a sign in.
