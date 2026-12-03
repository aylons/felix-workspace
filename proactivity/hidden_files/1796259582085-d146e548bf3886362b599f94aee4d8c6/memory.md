## [source:206] Correction

Updated: 2026-12-02 18:09:50.272493 UTC

- **Claim:** On Dec 2, 2026 Gustavo rejected the v1 vault-browser isolation design as still needing work, saying it is too strict and will impact function, and directed that the vault browser should be the main display browser, used whenever credentialed human-like navigation is preferred (e.g. survey answers or variant selection in listings); he said the minimum Bitwarden collection would make sense but questioned how it could work without impacting his use of Bitwarden, and asked whether 'agents never use it directly' means one specialized agent provides the browsing service for the others, warning otherwise it will always be way too limited.
- **Claim id:** 1f463ce1ad98c3d86b705ba788c51771
- **Speaker:** user
- **Updated at:** 2026-12-02T18:09:50.272493Z (UTC)

## [source:207] Fact

Updated: 2026-12-02 18:09:50.421282 UTC

- **Claim:** For the vault-browser redesign, one build decision is still open as of Dec 2, 2026: whether the service agent's scoping is policy enforcement (PIN gate + audit log) over Gustavo's full Bitwarden vault — Félix's recommendation — or a separate Bitwarden account shared only with the automation collection, with account-switching as part of the service agent's workflow. Gustavo has not yet answered it.
- **Claim id:** 2860c4cfc16d3d14183e37b1c662ec7b
- **Speaker:** user
- **Updated at:** 2026-12-02T18:09:50.421282Z (UTC)

## [source:208] Fact

Updated: 2026-12-02 21:33:30.834748 UTC

- **Claim:** On Dec 2, 2026 Gustavo had Félix brief Regis on LiveIt so Regis could fold it into the cleanup plan: LiveIt is Gustavo's task/planner app, Lifetime Pro, migrated and verified, with 26 calendars live and 7 stuck behind a Google-side share only Gustavo can do; inside it has duplicated areas, a doubled House maintenance project, 13 unassigned tasks, and a journal idle since Nov 16. The API reality Félix gave Regis: no official API — the reverse-engineered client can read everything, create tasks/projects, delete, and manage calendars, but cannot edit or move existing tasks, merge areas, or edit goals/habits; journal writes are built but not installed. The triage can therefore absorb the 7 pending LiveIt structure decisions instead of asking Gustavo twice.
- **Claim id:** 2da453ce47f0125acb5bb9ce51adf904
- **Speaker:** user
- **Updated at:** 2026-12-02T21:33:30.834748Z (UTC)

## [source:209] Fact

Updated: 2026-12-02 16:19:04.539692 UTC

- **Claim:** Gustavo has two Mini-DisplayPort adapters at home for the Quadro K1200: one mDP-to-HDMI and one mDP-to-DVI, with the DVI one in his hand on Dec 2, 2026.
- **Claim id:** 386c687549f101d78ae07a66304cf3f4
- **Speaker:** user
- **Updated at:** 2026-12-02T16:19:04.539692Z (UTC)

## [source:210] Event

Updated: 2026-12-02 22:15:33.043174 UTC

- **Claim:** On Dec 2, 2026 Gustavo sent the 7 AM clarification to Bob Wernersbach for the $200 TrueZONE kit meet: 7 AM, not 7 PM, evenings don't work, Thu or Fri (Dec 3-4) at 7 AM at the St. John police station. This supersedes the earlier state where the clarification was drafted but unsent; the meet day is still unconfirmed and awaiting Bob's reply. A 7 AM St. John meet means leaving Uptown around 05:50, so Leo's drop-off needs cover that morning.
- **Claim id:** 3fb0f140a2314cb19d55b1d74572b42b
- **Speaker:** user
- **Updated at:** 2026-12-02T22:15:33.043174Z (UTC)
- **Valid until:** 2026-12-04T23:59:59Z (UTC)

## [source:211] Event

Updated: 2026-12-02 21:33:30.463631 UTC

- **Claim:** After sending the Mertdogan message, the open next step is Gustavo calling Duly Behavioral Health scheduling himself to ask whether authorized referral 27601119 can book Kathleen Griffin now or scheduling must wait for Mertdogan's named update, and whether anything can be noted or held toward the Monday, January 4 telehealth slot Diana quoted Dec 1 (standing slots Mondays 8-11 AM). For his own call the direct Behavioral Health number 815-416-6790 (given by Duly scheduling rep Yolanda on Nov 12) is the better one to use; 815-942-6323 is the published number Brett was able to call and reached Diana on. Gustavo declined the separate Duly billing call (866-734-7680, Aetna 90837 amount / SupportLinc question) for Dec 2; it remains open.
- **Claim id:** 45ca5b3a455fd3d0e2c087279e45afb8
- **Speaker:** user
- **Updated at:** 2026-12-02T21:33:30.463631Z (UTC)

## [source:212] Fact

Updated: 2026-12-03 00:07:26.852151 UTC

- **Claim:** Google Phone app native call recordings are NOT directly syncable: they live in app-private storage that no file manager, Syncthing, or unrooted ADB can read, so Syncthing cannot point at the Phone app's own folder. A recording must first land in a shared folder (via Share, a Files-visible Call Recordings folder, or a recording app that writes to shared storage) before the Felix intake can pick it up automatically. Gustavo was asked to check (1) the Files app for a visible Call Recordings folder for the Dec 2 Duly call and (2) Syncthing for the 'Call Recordings - Felix intake' folder offer.
- **Claim id:** 4845ceba5a9aeaa9c705a3a89818fa77
- **Speaker:** user
- **Updated at:** 2026-12-03T00:07:26.852151Z (UTC)

## [source:213] Event

Updated: 2026-12-02 18:09:50.351643 UTC

- **Claim:** ProjectionLab Premium renewed on Dec 1, 2026 for $120.45 on Gustavo's card ending 1792, with paid access through Nov 30, 2027. Turning off auto-renew was recommended by Félix but no decision from Gustavo was recorded in this window.
- **Claim id:** 4c41a96ea38677b923116304894d8b29
- **Speaker:** user
- **Updated at:** 2026-12-02T18:09:50.351643Z (UTC)

## [source:214] Fact

Updated: 2026-12-03 00:07:26.727621 UTC

- **Claim:** Call-recording Syncthing intake is built and tested (2026-12-02): a receive-only, delete-proof Syncthing folder 'Call Recordings - Felix intake' was created on bruno-home and shared with the phone's existing 'Pixel 8' Syncthing device identity; the intake pipeline pulls new files, transcribes locally, and files audio + transcript + summary under phone_transcripts/, and a 5-minute watcher was verified to fire on a new file.
- **Claim id:** 4fa776614ec0760ede181917521689f2
- **Speaker:** user
- **Updated at:** 2026-12-03T00:07:26.727621Z (UTC)

## [source:215] Correction

Updated: 2026-12-02 16:19:04.012206 UTC

- **Claim:** The Packard Bell (now barradopirai) migration to its internal disk is complete as of Dec 2, 2026: root is /dev/sda1 (149 GB internal disk), Docker is active, SSH is healthy, Windows is gone from the disk, and the USB stick is unmounted and now just a spare. This supersedes the earlier state where Debian ran from the USB stick (/dev/sdb1) with Windows partitions untouched on the internal disk.
- **Claim id:** 50cd3fdf54de8b8878deecf2f09ce152
- **Speaker:** user
- **Updated at:** 2026-12-02T16:19:04.012206Z (UTC)

## [source:216] Fact

Updated: 2026-12-02 22:15:33.190249 UTC

- **Claim:** Gustavo has the cash for the Bob Wernersbach meet ready: he got $95 on Dec 1, 2026 from selling a watch, and said the money is ready, so no ATM stop is needed before the $200 meet.
- **Claim id:** 5ac4de3d9ece3105795a400368f6ea3f
- **Speaker:** user
- **Updated at:** 2026-12-02T22:15:33.190249Z (UTC)
- **Valid until:** 2026-12-04T23:59:59Z (UTC)

## [source:217] Fact

Updated: 2026-12-02 21:33:30.671555 UTC

- **Claim:** Regis co-drafted the cleanup-inventory plan with Félix on Dec 2, 2026, replying within about a minute. His terms: one inventory, one place; Argonne work content never crosses to the personal side (one master file Gustavo opens, work items written by Regis on the ANL side, personal items by Félix, only counts and one-line summaries cross); kill criteria default aggressive (duplicates, superseded, done-but-never-closed, other people's items, non-tasks, no next action untouched 60+ days), PARK as the default for ideas/somedays; triage in batches of 10-15 with pre-sorted verdicts, max two batches a day, only in a dedicated planning pomodoro, never inside work pomodoros; Pass 2 source-by-source ordered by weight on Gustavo's head, target backlog triaged in about 2 weeks; anti-regrowth intake rule (Félix/Regis capture new loops into the inventory within a day) plus a weekly one-pomodoro review; one org file, not a new system. Still open for Gustavo: where the master file lives (Regis proposes his org/ on uptown, next to the agenda) and whether he accepts aggressive-kill with PARK as the safety net. Félix is to merge both drafts into one finished proposal; no scavenging has started.
- **Claim id:** 7b902fb65f5da7f731f350ed5d9f3600
- **Speaker:** user
- **Updated at:** 2026-12-02T21:33:30.671555Z (UTC)

## [source:218] Event

Updated: 2026-12-02 22:15:33.429837 UTC

- **Claim:** Symba's vet visit at Uptown Animal Hospital still had not been rescheduled as of Dec 2, 2026 (the Mon Nov 30 2:30 PM appointment was cancelled); Gustavo deferred it to a re-check on Friday, Dec 4, in the morning.
- **Claim id:** 87894fdb71cf6c51b41ebf5b9fb7cc6a
- **Speaker:** user
- **Updated at:** 2026-12-02T22:15:33.429837Z (UTC)
- **Valid until:** 2026-12-04T23:59:59Z (UTC)

## [source:219] Event

Updated: 2026-12-02 22:15:33.278151 UTC

- **Claim:** Gustavo called Duly Behavioral Health himself on Dec 2, 2026 about the Kathleen Griffin referral (referral #27601119). Whether the referral was updated to name Griffin and whether a Jan 4 slot is booked remain unreported and open as of that evening.
- **Claim id:** 89188515cc8ca17388f2a3b9f1dbfb2b
- **Speaker:** observed
- **Updated at:** 2026-12-02T22:15:33.278151Z (UTC)

## [source:220] Correction

Updated: 2026-12-02 21:33:30.220569 UTC

- **Claim:** Gustavo sent the MyChart message to Dr. Mertdogan himself on Dec 2, 2026, in his own edited version (addressed 'Hi Jonh'), citing referral 27601119 from his September 8 visit, on file as a behavioral health screening with no therapist named, asking Mertdogan to update the referral to name Kathleen Griffin for CBT/DBT-based individual therapy on the bipolar care team, and inviting Mertdogan's recommendation of someone else on the team if they fit better. The next gate is Mertdogan acting and the updated referral reaching Duly scheduling.
- **Claim id:** 942a0aa3fe5fb46de976c9b7ab99e1ba
- **Speaker:** user
- **Updated at:** 2026-12-02T21:33:30.220569Z (UTC)

## [source:221] Event

Updated: 2026-12-02 21:33:31.071993 UTC

- **Claim:** Accelerant Project 26-004(12) ($2, 7-8 minute survey) was attempted Dec 2, 2026 under the standing authorization and terminated at the entry gate on the first Next click — no CAPTCHA, zero questions answered. It ran the full prescribed route (normally-launched Firefox on bruno-home, clean clone profile, kecho residential exit, synthetic entry fitted to Gustavo's recorded pointer kinematics with a proper 66-100 ms click hold) and was still screened, falsifying the hypothesis that pointer kinematics alone are what Alchemer's entry screen reads; no retry was burned. Per Gustavo's instruction the recorded failed session is now the new vault browser's baseline test case.
- **Claim id:** 97c96abd51aea9785d055b5ed22f21d8
- **Speaker:** user
- **Updated at:** 2026-12-02T21:33:31.071993Z (UTC)

## [source:222] Event

Updated: 2026-12-02 16:19:04.203781 UTC

- **Claim:** Wake-on-LAN works on the Packard Bell's 2007 BIOS, verified Dec 2, 2026: from fully powered off, a magic packet sent at about 09:24 CST woke it, with PXE handshake at 09:24:36, the installed system taking its lease at 09:25:23, and SSH answering by 09:26.
- **Claim id:** af477a3a16fb7a8dcd73def07189a541
- **Speaker:** user
- **Updated at:** 2026-12-02T16:19:04.203781Z (UTC)

## [source:223] Event

Updated: 2026-12-02 16:19:05.044319 UTC

- **Claim:** Gustavo passed on the Dell Precision T3500 in Des Plaines ($50, Xeon E5520, 12 GB DDR3, Quadro K2000, no drive) on Dec 2, 2026, judging it a bit too expensive; it was added to the garage fiber-host watch seen-list so it will not be re-flagged.
- **Claim id:** b06c175cd35730f6439044c64e78b808
- **Speaker:** user
- **Updated at:** 2026-12-02T16:19:05.044319Z (UTC)

## [source:224] Fact

Updated: 2026-12-02 16:19:04.885233 UTC

- **Claim:** While looking for mDP adapters in the work discard bin on Dec 2, 2026, Gustavo found and took a mDP-to-RJ45 adapter; its identity (Thunderbolt Ethernet dongle vs. half of a KVM/display extender system) was not yet pinned down and a photo of its label/part number was requested.
- **Claim id:** bc12ac67afba159355cbde2db79c80f9
- **Speaker:** user
- **Updated at:** 2026-12-02T16:19:04.885233Z (UTC)

## [source:225] Event

Updated: 2026-12-02 16:19:04.367093 UTC

- **Claim:** The Packard Bell lab satellite is now named barradopirai. Gustavo chose the name on Dec 2, 2026 because the machine is small, old and decaying, directed the rename immediately, and it was applied to the hostname, hosts file, and DHCP reservation label in butanta.
- **Claim id:** ea7932a93cc2013efaeac43d61102f14
- **Speaker:** user
- **Updated at:** 2026-12-02T16:19:04.367093Z (UTC)

## [source:226] Fact

Updated: 2026-12-02 16:19:04.721099 UTC

- **Claim:** For the K1200 display setup, one mDP-to-DP adapter (or mDP-to-DP cable) is still missing: it is needed to head the DisplayPort daisy-chain of the three DP panels, since the mDP-to-DVI adapter cannot carry that chain.
- **Claim id:** effe621f6b4ec21d47fadd9a1e399e3e
- **Speaker:** user
- **Updated at:** 2026-12-02T16:19:04.721099Z (UTC)

