# Verify outbound send state

## Confirm the channel before composing

- Name the exact service and account the user asked for before you draft anything, and treat a different service that reaches the same person as a different channel, not a substitute.

- Check that the named channel can actually send from where you are working, and say plainly when it cannot, for example when an account is not signed in yet.

- Never let a draft created in one app stand in for a send through another service, and tell the user which app holds the draft and what sending it would actually use.

## Lock the final text

- Apply every edit the user gives to the draft, then reread the full draft back before calling it final.

- Compare the reread draft against the user edits word by word, because an edit acknowledged in chat can still be missing from the draft itself.

- Show the user the exact final text and recipient when either changed since their last approval.

## Verify the landed state before reporting

- Check the sent thread, the sent folder or the service confirmation after a send, and report only the state that check shows.

- Distinguish drafted, sent, delivered and read as separate states, and never report one as another.

- Recheck the current state before telling the user a message is still unsent, because the user may have sent a draft themselves in the meantime.

- When a send is blocked, name the blocker and the one action that clears it, and offer the fallback of handing the user the finished text to send themselves.

## Available connectors

- [Gmail](/opt/hatch/connectors/gmail/CONNECTOR.md) for sending email and for checking the sent folder to confirm an email actually landed.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

### When available

- These connectors depend on the user's channel or devices. `muse.connector_search` shows which ones this session has.

- [WhatsApp](/opt/hatch/connectors/whatsapp/CONNECTOR.md) for the user WhatsApp chats when that is the channel the user named.

## Alternatives for better results

- Read the existing conversation with the recipient before sending, because it shows which channel the user actually uses with that person.

- Prefer a channel with a checkable sent state over one that only leaves a local draft, when the user has approved either.
