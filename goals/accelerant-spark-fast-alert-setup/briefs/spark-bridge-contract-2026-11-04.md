# Spark → Felix bridge contract (Felix side) — 2026-11-04

Requested by Gustavo 2026-11-04. Goal: Spark detects mail events on a Gmail push
trigger; Felix stops polling for detection and only spends tokens acting.

## Flow
Spark (Gmail push) → POST to Felix bridge mailbox (target `felix`) → Felix wake
loop polls the bridge ~every minute → Felix triages/acts → reports to Gustavo.

## Alert payloads Spark should send
1. **Accelerant invite** (label `Accelerant`, any new study invite/reminder):
   project code, pay, time required, deadline/quota language, survey link.
   Felix acts immediately under Gustavo's standing Accelerant authorization
   and reports the outcome.
2. **Important/actionable mail** (from Spark's inbox-cleanup routine): sender,
   one-line what-it-needs, any deadline. Brief — detection only, no full body
   unless needed.
3. **Cleanup report** (after Spark's routine runs): what was cleaned/archived,
   and what is LEFT that needs a human/Felix decision.

## Acceptance test (before anything is retired)
1. Spark posts one clearly-marked TEST alert to the bridge.
2. Felix confirms receipt via the wake loop and reports the round-trip time
   to Gustavo.
3. One real Accelerant invite (or a re-send of a recent one) traverses the
   path end to end.
Only then: delete Felix's hourly `accelerant-label-watch` cron. The daily
Gmail brief remains the backstop either way.

## Current state (verified 2026-11-04)
- Bridge discover (level 2, 66 procedures): endpoint `spark` is registered
  ONLINE ("Spark Ledger & Telemetry", transport SMTP) but exposes **zero
  procedures and has no captain**. There is nobody home to consult yet.
- Direct `spark.captain_consult` submit attempted 2026-11-04 (bridge accepted
  it as queued); with no procedure surface it is expected to sit unread.
- Live route taken: `uncle_ho.consult` submitted 2026-11-04
  (req_2131cbf98bb0, QUEUED) — governance owns domain creation; expected to
  evaluate and escalate a proposal to Gustavo.
- Gustavo's own steps (his side, by design): create the Spark routines
  (Accelerant watch; inbox cleanup of obvious junk + what's-left report +
  real-time important-things notification). He expects to intervene hands-on
  until the loop runs without him.

## Addendum 2026-11-04 ~09:15 — Spark's existing signal channel
Gustavo reports Spark has already been doing inbox work and posts to a Google
calendar named **"Auto Events"** whenever something interesting comes up.
Checked live: no "Auto Events" calendar is visible on the connected Calendar
account (gustavo@aylons.com.br; calendars: primary, Routines, Runna, Phases of
the Moon, Collection Reminders, wife's calendar + her imported feeds). The
calendar presumably lives on aylons@gmail.com, which is connected for Gmail
but NOT for Calendar. To make this channel readable by Felix: share "Auto
Events" with gustavo@aylons.com.br, or add the aylons@gmail.com account to the
Calendar connector. Once readable, a one-calendar events check is a much
cheaper watch than a Gmail sweep.
Status update 2026-11-04 ~09:20: aylons@gmail.com added to the Calendar
connector; "Auto events" is now readable by Felix (see daily log for the
calendar ID and current contents — Spark posts free family events there).
This channel works TODAY for Spark's finds, independent of the bridge work.
