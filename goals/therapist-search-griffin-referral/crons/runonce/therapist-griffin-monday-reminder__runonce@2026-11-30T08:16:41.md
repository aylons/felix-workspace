---
id: therapist-griffin-monday-reminder
title: Therapist — Griffin Monday reminder
enabled: true
owner: goal:therapist-search-griffin-referral
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-11-30T08:16:41
delivery:
  - chat_id: d43a91b8-d4c6-4cb7-b151-522b17cf8a92
metadata:
  tags: [cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"d43a91b8-d4c6-4cb7-b151-522b17cf8a92","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"167d7928-7c6b-4ffd-a078-30f3214a0064"}'
  presentation_locale: en-US
---
Remind Gustavo in this chat on Monday morning, Nov 30, 2026, about the therapist pick — this is his Monday agenda item, first thing.

Say: Today is the Griffin day. Steps:
1. Send (or approve sending) the MyChart message to Dr. Mertdogan asking for an internal referral to Kathleen Griffin, LCPC, at Duly — with the fallback question asking who else on Duly's bipolar care team he'd recommend for CBT/DBT work if Griffin is unavailable. Draft is in ~/workspace/benefits-assessment-2027/griffin-monday-packet-2026-11-30.md — quote it in full, don't rewrite it from memory.
2. Call Duly Behavioral Health at 815-416-6790 as an existing Mertdogan patient following up the referral (not a cold new-patient inquiry). Ask: is the referral received / can it open Griffin's panel; earliest first appointment, telehealth, standing weekly slot, and Aetna allowed for 90837; if Griffin is closed even via referral, who on the bipolar care team IS accepting with CBT/DBT; and can the first 10 sessions run under SupportLinc EAP (888-881-5462, group code "argonne").
3. If a Griffin consult is offered, use the 5 discriminating questions in the packet (formal CBT/DBT training + consultation team; bipolar caseload; coordination with Mertdogan / mood-shift handling; individual relationship work with a non-attending spouse; how progress is measured in 2-3 months).

Kill rule: if Griffin opens AND the consult is sharp/structured, kill the fresh search and start with her.
Fresh-search fallback order if Griffin stays closed or the consult is vague: 2. Tides Mental Health (312-376-1665) — intake must name the clinician + their bipolar training; 3. Mind Body Co-op (872-274-4344) — ask Hexin Bi / Nicole Piatek's bipolar caseload; 4. Lindsay Brauer, PhD (872-256-2767) — Aetna/private-pay + accepting?; 5. Clarity Clinic (312-815-9660) — interrogate Brad Brucker / Rachel Winters.
Full scorecard: ~/workspace/benefits-assessment-2027/therapist-scorecard-2026-11-26.md. Fresh search: ~/workspace/benefits-assessment-2027/fresh-search-2026-11-26.md.
Deliver this reminder in this side chat (Pick a new therapist) only, as a Monday-morning agenda item. Do not send the MyChart message or place calls on his behalf — those are his Monday actions.
