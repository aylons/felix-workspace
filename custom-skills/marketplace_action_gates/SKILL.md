# Marketplace action gates

## Confirm the account before you act

- Read the account shown on the signed in page before you create a draft, send a message, or start a checkout.

- Treat a verification code destination as the identity of the account that signed in.

- Compare the code destination and the signed in account name with the account the user intended.

- Check the saved logins for the marketplace before you assume which login the browser used.

- Check the saved login entry point before you conclude no login exists, because a login saved under one domain variant of a service may not be found through another variant.

- Name the intended account and the confirmed account in your working note before you act.

## Stop on a mismatch

- Stop before you create or edit anything when the confirmed account differs from the intended account.

- Tell the user which account actually signed in and which account was intended.

- Leave any draft on the wrong account untouched until the user says what to do with it.

- Sign in again only with the login the user confirms for the intended account.

- Record the mismatch and the corrected account before you continue the task.

## Verify fit before you jump

- Verify compatibility from the listing itself before you post an interest comment or provisionally accept a pickup time under a standing jump authorization.

- Match any part number, model number or variant in the listing against the model the user has recorded for their own appliance, vehicle or device that the item would fit.

- Treat a category score, a keyword match or a low price as a reason to check, never as proof that the item fits or suits the user.

- Keep the item digest only when fit cannot be verified from the listing and the recorded model, and name the missing fit fact in the digest entry.

- Jump only when fit is verified, the deal is clearly strong on its delivered or pickup terms, and no step involves payment, negotiation, or sharing the user's address or phone.

## Check exclusions and vetoes before you surface a post

- Check the candidate against the user's stored monitor exclusions and category rules before you jump on it or fast alert it.

- Check the digest list against posts the user already vetoed, and drop a vetoed post instead of resurfacing it unless its price, condition or terms materially changed.

- Name the material change when you do resurface a previously vetoed post, so the user can see why it is back.

- Log a new veto with the item and seller it covers, and state whether the user made it item specific or a category rule when they tell you.

- Treat a pass as item specific unless the user explicitly makes it a category rule, and log it at that scope.

- Drop duplicate cross postings of the same item and seller instead of surfacing the same post more than once.

## Withdraw without disclosing private information

- Withdraw with a short generic external reason such as timing, schedule or having already found one, and rotate the reason between withdrawals.

- Leave out the user's preferences, household rules, policies and personal details from every comment or message to a seller or group.

- Report the withdrawal to the user with the exact wording used, and remove or correct the comment when the user directs it.

## Available connectors

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for Marketplace and group search, listing details and the user's own comments.

- [Messenger](/opt/hatch/connectors/messenger_read/CONNECTOR.md) for contacting a Marketplace seller and continuing that conversation.

- [1Password](/opt/hatch/connectors/onepassword/CONNECTOR.md) for choosing a saved login when signing in.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to confirm the intended account when two accounts for the same marketplace could both be saved.

- Keep a short note of which account is used for buying and which account is used for selling, and check it before a sign in.

- Ask the seller for the exact part or model number when the listing photos show a label that the text omits, and stay digest only until the answer arrives.

- Search the part number against the manufacturer fit list when the recorded model check is inconclusive, rather than guessing from the item category.
