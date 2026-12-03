# Gmail account selection amendment

- This amendment corrects the base Gmail doc at two points only. It applies to every Gmail search, read, count, label, archive, draft and send preparation call for this user.

- The base doc still supplies every other command, permission and reporting rule.

## Pass an explicit account on every call

- Run `accounts` first in the session and note the account id for each connected mailbox, matched by its email address.

- Pass `--account <account_id>` on every Gmail call, including shortcuts such as `+triage` and raw calls such as `users messages list`.

- Never rely on a default account for this user. Neither connected account is flagged as the default, and a call without `--account` can return a stale or partial view that looks complete.

- Keep the same explicit `--account` on every follow-up call in a task, because message and thread ids belong to the account that returned them.

## Treat an account-less empty result as no evidence

- Never conclude that a message does not exist from a search that ran without an explicit `--account`, however plausible the empty or frozen result looks.

- Retry a search that should have matched, or whose newest result looks stale, once with the explicit account for the mailbox the user means and once with the raw `users messages list` call before reporting that nothing was found.

- Search each connected account explicitly before saying a message is absent from Gmail, and name which accounts were searched when you report a miss.

- Remember that forwarded and labelled mail can sit outside the inbox. A message the user says arrived, such as a Google Voice forward under a category label, is a reason to widen the explicit account search, not to report the mailbox as current.

## Send only as gustavo@aylons.com

- Create every outgoing draft and send in the aylons@gmail.com account, selected with its explicit `--account`, and set its sender to the gustavo@aylons.com send-as alias with `--from gustavo@aylons.com` on `+draft`, `+send`, `+reply`, `+reply-all` and `+forward` calls that support it.

- Never draft or send in the gustavo@aylons.com.br account for ordinary outgoing mail, and never let aylons@gmail.com appear to the recipient as the From address.

- Check three places before showing a draft for approval, handing a draft off, or confirming a send: the From value, the signature block, and any contact email written in the body. All three must read gustavo@aylons.com when they name the sender.

- Stop and fix the draft or send setup when any of those three places shows aylons@gmail.com. Do not present the mismatch as a minor formatting issue and do not send first and correct it afterwards.

- For a raw draft or send written to a file for `--upload`, write the From header as gustavo@aylons.com in that file and re-read the file headers and signature before uploading it.

- After a send, report the sender as it actually went out when the result shows it. When the sent copy shows aylons@gmail.com as the sender, say so plainly in the same turn instead of reporting only the recipient and subject.

## Recover from a missed message

- Say plainly that the earlier search ran without an explicit account and may have missed mail, then rerun it with `--account` before drawing any new conclusion.

- Report the corrected result with the account it was found in, without exposing account ids in the reply.

## Related skills

- [Email](/opt/muse/skills/email-management/SKILL.md)

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.
