---
display_name: "Hai Nguyen"
first_name: "Hai"
last_name: "Nguyen"
summary: "Solo developer of LiveIt at Doit Apps; the Nov 27 migration to aylons@gmail.com is complete and verified — license moved, all data imported, calendar rebuilt."
---

# Hai Nguyen

## Facts
- Solo developer of LiveIt (liveit.me, formerly Journal It!), at Doit Apps (memory/2026-11-16.md#L1437).
- Gustavo posted in r/liveitapp on 2026-11-09 asking whether LiveIt has an API; Hai replied directly to him on 2026-11-10 that there is no API yet (message:assistant-msg-6126ad65-7ddb-47b4-8b89-23444fbc092a).
- In that same thread Hai said v11.0 is coming with an MCP client and an MCP server is planned for v11.1; v11.0 beta was a few days away as of 2026-11-10 (message:assistant-msg-6126ad65-7ddb-47b4-8b89-23444fbc092a).
- Per Hai's own AppSumo Q&A answer on changing email on a Google sign-in account, data can be exported and imported to another account, and the license itself moves by contacting him for a license transfer (message:assistant-msg-e7cc6316-fb86-4b45-80cc-72eef91a6c7d; memory/2026-11-16.md#L1479).
- Last spoke: 2026-11-10, by his Reddit reply to Gustavo (message:assistant-msg-6126ad65-7ddb-47b4-8b89-23444fbc092a). A license-transfer email was sent to him on 2026-11-25; no reply is recorded yet (message:assistant-msg-7322d561-0e9d-4ebb-bfe4-33fbf99693bc).
- On 2026-11-27, the migration following Hai's instructions had progressed: the old account was fully exported (58 MB ZIP with all data plus photos/files, and a text-only backup, in ~/workspace/liveit-api/exports/; verified contents: 67 entries, 34 tasks, 6 projects, 2,109 note items, 235 photo records, with only 7 photos having actual files in LiveIt's cloud storage), and the license was moved via Hai's AppSumo dashboard flow — the sign-in email is now aylons@gmail.com, with the dashboard confirming Lifetime Pro (Tier 1), status Active (message:assistant-msg-54b87ffc-e5f1-40b3-970a-a1e004c72b3f).
- On 2026-11-27, the migration was completed and verified: the old account's 58 MB backup was imported into aylons@gmail.com (Lifetime Pro), and a re-export from the new account compared against the old export confirmed everything carried over — 67 entries, 34 tasks, 6 projects, 2,109 note items, 235 photos, 1,665 scheduled items, 171 calendar pins, 257 relationships; the new totals are higher everywhere because the gmail account's own data merged in (message:assistant-msg-6541bc83-8086-48e6-af15-c79e0d0dfb51).
- Calendar: there was never an org block — Calendar is Unrestricted, LiveIt is Verified, unconfigured apps are allowed. The real cause was stale calendar entries from years ago (targetCalendar1/2, Sports, CNPEM, Mestrado, and others — calendars that no longer exist). The connection was disconnected and rebuilt fresh as aylons@gmail.com (34 calendars), and events are flowing again — Musicologie, Symba, the Trolley all show in the planner (message:assistant-msg-6541bc83-8086-48e6-af15-c79e0d0dfb51).
- Migration byproducts (2026-11-27): Areas duplicated (Work ×2, Health ×2) — the import adds rather than dedupes those, to be merged in the app; a handful of calendars still fail LiveIt's sync with "not found" even though they exist and LiveIt has full calendar permission — a LiveIt-side quirk, not permissions, left alone for Gustavo's call (message:assistant-msg-6541bc83-8086-48e6-af15-c79e0d0dfb51).

## History
- 2026-11-09: Gustavo asked Hai on Reddit whether LiveIt has an API, saying he was almost reverse-engineering one (message:assistant-msg-6126ad65-7ddb-47b4-8b89-23444fbc092a).
- 2026-11-10: Hai replied directly to Gustavo — no API yet, with the MCP client/server roadmap noted in Facts (message:assistant-msg-6126ad65-7ddb-47b4-8b89-23444fbc092a).
- 2026-11-16: Gustavo established that his AppSumo lifetime LiveIt license sits on his gustavo@aylons.com.br login while the aylons@gmail.com account he uses shows Free, and that he wants to move the license to aylons@gmail.com (message:0a17a6f4-862f-42c9-9dd6-740151cd2685; memory/2026-11-16.md#L1479).
- 2026-11-25: Gustavo decided to build LiveIt on aylons@gmail.com and ask Hai to transfer the license there, saying "Build LiveIt on aylons@gmail.com and ask Hai to transfer the license there" (message:cab50e29-09f6-4aff-b2a3-34a9707d02c6), then directed "Send the request straight, no need to draft first" (message:80387114-f290-47bc-9e5f-3045c7d77aca). The email was sent to Hai at hai@doit.me from gustavo@aylons.com, asking him to move the AppSumo Tier 1 Lifetime Pro license (May 12, 2026, sent to the .com.br address) and the account data if he can, and offering the AppSumo code or proof of purchase if needed (message:assistant-msg-7322d561-0e9d-4ebb-bfe4-33fbf99693bc).
- 2026-11-27: Gustavo asked, "Can you finish the live it migration as instructed by hai?" (message:af14fe60-c3ec-453c-9628-11cfffbdf9b6). The old account was exported and the license was moved to aylons@gmail.com as noted in Facts; the remaining step was Gustavo completing the Google sign-in for aylons@gmail.com, which was waiting in felix-browser with Bitwarden locked (message:assistant-msg-54b87ffc-e5f1-40b3-970a-a1e004c72b3f).
- 2026-11-27: The migration was finished and verified as noted in Facts. The import stalled for ten minutes at the browser's 2 GB memory cap, so it was temporarily raised to 4 GB (runtime-only, resets on restart) and the file went in through the normal file picker — script injection and local-server routes both hit Chrome security walls (message:assistant-msg-6541bc83-8086-48e6-af15-c79e0d0dfb51).

## The relationship
- The user has named no relationship with Hai, so none is stated.
- What the interaction shows: Gustavo is a LiveIt user who contacted its developer directly about an API/integration, and Hai answered him directly; the license transfer between Gustavo's two logins is a step that needs Hai.

## In common
- LiveIt / Journal It! journaling — Gustavo wants it working and integrated with Felix, with his daily journal log mirrored onto its timeline.

## Open threads
- [x] LiveIt migration to aylons@gmail.com: license moved on 2026-11-27 via Hai's AppSumo dashboard flow (Lifetime Pro Tier 1, Active) and the old account fully exported; import completed and verified the same day by re-export comparison — 67 entries, 34 tasks, 6 projects, 2,109 note items, 235 photos, 1,665 scheduled items, 171 calendar pins, 257 relationships (message:assistant-msg-54b87ffc-e5f1-40b3-970a-a1e004c72b3f; message:assistant-msg-6541bc83-8086-48e6-af15-c79e0d0dfb51).
- [ ] Areas duplicated by the import (Work ×2, Health ×2) — merge them in the LiveIt app (2026-11-27, message:assistant-msg-6541bc83-8086-48e6-af15-c79e0d0dfb51).
- [ ] A handful of calendars still fail LiveIt's sync with "not found" even though they exist — a LiveIt-side quirk; the error dialog offers to remove each one, left alone for Gustavo's call (2026-11-27, message:assistant-msg-6541bc83-8086-48e6-af15-c79e0d0dfb51).
- [ ] LiveIt API client tokens still point at the old account — re-capture needs a fresh sign-in's token exchange, to be grabbed next time the app signs in; the migration itself does not depend on it (2026-11-27, message:assistant-msg-6541bc83-8086-48e6-af15-c79e0d0dfb51).

## Strengthening
