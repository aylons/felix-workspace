---
display_name: "Hai Nguyen"
first_name: "Hai"
last_name: "Nguyen"
summary: "Solo developer of LiveIt at Doit Apps; on Nov 27 Gustavo signed into LiveIt as aylons@gmail.com with Lifetime Pro confirmed, but the data import stalled and calendar sync is blocked by the Workspace org."
---

# Hai Nguyen

## Facts
- Solo developer of LiveIt (liveit.me, formerly Journal It!), at Doit Apps (memory/2026-11-16.md#L1437).
- Gustavo posted in r/liveitapp on 2026-11-09 asking whether LiveIt has an API; Hai replied directly to him on 2026-11-10 that there is no API yet (message:assistant-msg-6126ad65-7ddb-47b4-8b89-23444fbc092a).
- In that same thread Hai said v11.0 is coming with an MCP client and an MCP server is planned for v11.1; v11.0 beta was a few days away as of 2026-11-10 (message:assistant-msg-6126ad65-7ddb-47b4-8b89-23444fbc092a).
- Per Hai's own AppSumo Q&A answer on changing email on a Google sign-in account, data can be exported and imported to another account, and the license itself moves by contacting him for a license transfer (message:assistant-msg-e7cc6316-fb86-4b45-80cc-72eef91a6c7d; memory/2026-11-16.md#L1479).
- Last spoke: 2026-11-10, by his Reddit reply to Gustavo (message:assistant-msg-6126ad65-7ddb-47b4-8b89-23444fbc092a). A license-transfer email was sent to him on 2026-11-25; no reply is recorded yet (message:assistant-msg-7322d561-0e9d-4ebb-bfe4-33fbf99693bc).
- On 2026-11-27, the migration following Hai's instructions had progressed: the old account was fully exported (58 MB ZIP with all data plus photos/files, and a text-only backup, in ~/workspace/liveit-api/exports/; verified contents: 67 entries, 34 tasks, 6 projects, 2,109 note items, 235 photo records, with only 7 photos having actual files in LiveIt's cloud storage), and the license was moved via Hai's AppSumo dashboard flow — the sign-in email is now aylons@gmail.com, with the dashboard confirming Lifetime Pro (Tier 1), status Active (message:assistant-msg-54b87ffc-e5f1-40b3-970a-a1e004c72b3f).
- On 2026-11-27 Gustavo signed into LiveIt in the web viewer as aylons@gmail.com, and the app confirmed Pro in Settings: "Lifetime via AppSumo — All features are available" (message:assistant-msg-b6eeab16-8fbb-4f0f-9994-c83ee35603aa).
- On 2026-11-27 the data import stalled: Felix's automation suppressed the file picker when clicking Import, so no file was selected and the "Processing files" spinner waited on nothing; the retry needs Gustavo to pick the file himself in the chooser — navigate to /home/felix and select LiveIt-backup-withphotos-2026-11-27.zip — and the tab was later reported on an infinite spin, to be tried again (message:assistant-msg-b6eeab16-8fbb-4f0f-9994-c83ee35603aa; message:21e150b0-b84f-4930-a878-3f68d2426aa6).
- On 2026-11-27 LiveIt's Google Calendar sync was found flagged "blocked by organization": Gustavo's 13 calendars are connected, but the sync cannot read the domain-owned ones because the aylons.com.br Workspace org's third-party app policy blocks LiveIt from reaching them (message:assistant-msg-52a3dae3-96eb-4a6e-9f5f-7ce4701c2c94). Gustavo asked Felix to prepare so he can authorize Felix to go into the Admin console as aylons@aylons.com.br (message:0c804b25-fc27-495d-93f3-2ce6d924e4df).

## History
- 2026-11-09: Gustavo asked Hai on Reddit whether LiveIt has an API, saying he was almost reverse-engineering one (message:assistant-msg-6126ad65-7ddb-47b4-8b89-23444fbc092a).
- 2026-11-10: Hai replied directly to Gustavo — no API yet, with the MCP client/server roadmap noted in Facts (message:assistant-msg-6126ad65-7ddb-47b4-8b89-23444fbc092a).
- 2026-11-16: Gustavo established that his AppSumo lifetime LiveIt license sits on his gustavo@aylons.com.br login while the aylons@gmail.com account he uses shows Free, and that he wants to move the license to aylons@gmail.com (message:0a17a6f4-862f-42c9-9dd6-740151cd2685; memory/2026-11-16.md#L1479).
- 2026-11-25: Gustavo decided to build LiveIt on aylons@gmail.com and ask Hai to transfer the license there, saying "Build LiveIt on aylons@gmail.com and ask Hai to transfer the license there" (message:cab50e29-09f6-4aff-b2a3-34a9707d02c6), then directed "Send the request straight, no need to draft first" (message:80387114-f290-47bc-9e5f-3045c7d77aca). The email was sent to Hai at hai@doit.me from gustavo@aylons.com, asking him to move the AppSumo Tier 1 Lifetime Pro license (May 12, 2026, sent to the .com.br address) and the account data if he can, and offering the AppSumo code or proof of purchase if needed (message:assistant-msg-7322d561-0e9d-4ebb-bfe4-33fbf99693bc).
- 2026-11-27: Gustavo asked, "Can you finish the live it migration as instructed by hai?" (message:af14fe60-c3ec-453c-9628-11cfffbdf9b6). The old account was exported and the license was moved to aylons@gmail.com as noted in Facts; the remaining step was Gustavo completing the Google sign-in for aylons@gmail.com, which was waiting in felix-browser with Bitwarden locked (message:assistant-msg-54b87ffc-e5f1-40b3-970a-a1e004c72b3f).
- 2026-11-27: Gustavo signed in as aylons@gmail.com — the LiveIt planner was up and a Google Calendar event (Black Friday) was already on today's view — and Pro was confirmed in the app (message:assistant-msg-52a3dae3-96eb-4a6e-9f5f-7ce4701c2c94; message:assistant-msg-b6eeab16-8fbb-4f0f-9994-c83ee35603aa). The import then stalled on the suppressed file picker (see Facts), and the calendar-sync block was identified as a Workspace third-party-app policy issue, with Gustavo asking Felix to prepare the Admin-console steps for his authorization (message:0c804b25-fc27-495d-93f3-2ce6d924e4df).

## The relationship
- The user has named no relationship with Hai, so none is stated.
- What the interaction shows: Gustavo is a LiveIt user who contacted its developer directly about an API/integration, and Hai answered him directly; the license transfer between Gustavo's two logins is a step that needs Hai.

## In common
- LiveIt / Journal It! journaling — Gustavo wants it working and integrated with Felix, with his daily journal log mirrored onto its timeline.

## Open threads
- [ ] LiveIt migration to aylons@gmail.com: license moved on 2026-11-27 via Hai's AppSumo dashboard flow (Lifetime Pro Tier 1, Active) and the old account fully exported; Gustavo signed in as aylons@gmail.com on 2026-11-27 and Pro was confirmed in the app. Still pending: the data import — the first attempt stalled with no file selected and the tab on an infinite spin, retry needs Gustavo to pick LiveIt-backup-withphotos-2026-11-27.zip in /home/felix himself — then checking migrated data counts against the old account, and re-pointing the LiveIt API client at the new account (message:assistant-msg-54b87ffc-e5f1-40b3-970a-a1e004c72b3f; message:assistant-msg-b6eeab16-8fbb-4f0f-9994-c83ee35603aa).
- [ ] LiveIt Google Calendar sync blocked by organization (2026-11-27): the aylons.com.br Workspace third-party-app policy blocks LiveIt from the domain-owned calendars. Felix prepared the Admin-console plan — read Security → API controls → Third-Party App Access first, then mark LiveIt (Journal It!) as Trusted, only on Gustavo's go — and Gustavo is to sign into admin.google.com as aylons@aylons.com.br himself, since Felix has no admin credentials and a second factor is likely (message:assistant-msg-52a3dae3-96eb-4a6e-9f5f-7ce4701c2c94; message:0c804b25-fc27-495d-93f3-2ce6d924e4df).

## Strengthening
