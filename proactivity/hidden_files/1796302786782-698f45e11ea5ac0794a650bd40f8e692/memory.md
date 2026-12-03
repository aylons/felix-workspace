## [source:206] Event

Updated: 2026-12-03 12:19:42.714799 UTC

- **Claim:** The call-recording Syncthing pairing is complete: Gustavo's Pixel 11 Pro (Syncthing-Fork) and bruno-home are connected over Tailscale, and bruno-home verifies the phone sharing the 'Call Recordings - Felix intake' folder (folder ID felix-call-recordings) as valid, 100%, with no errors. The pairing is finished and permanent.
- **Claim id:** 048200cb9ab11be6e505c6890b83bf21
- **Speaker:** user
- **Updated at:** 2026-12-03T12:19:42.714799Z (UTC)

## [source:207] Event

Updated: 2026-12-03 11:06:36.429045 UTC

- **Claim:** On Dec 3, 2026, Gustavo asked why Félix had not helped Regis with the computing Park design, indicating he expected Félix to help Regis on that design; whether or how Félix had (not) helped was unresolved in the window.
- **Claim id:** 093e8927bbb1f678d1d51225d2385294
- **Speaker:** user
- **Updated at:** 2026-12-03T11:06:36.429045Z (UTC)

## [source:208] Correction

Updated: 2026-12-03 06:15:59.080256 UTC

- **Claim:** Hiển Anh (HA) will drop Leo off at daycare on Thu Dec 3, 2026 — not Gustavo — which frees Gustavo's early Argonne departure that morning.
- **Claim id:** 103c921cdccf4a3469236034b2b5ab2c
- **Speaker:** user
- **Updated at:** 2026-12-03T06:15:59.080256Z (UTC)

## [source:209] Fact

Updated: 2026-12-03 12:19:41.804750 UTC

- **Claim:** The Matrix doorbell watcher on bruno-home had been dead since the late-November Matrix migration: it long-polled a homeserver at 127.0.0.1:6167 where nothing listens and no homeserver process runs, logging 12,209 identical poll errors (one every 15 s) back to at least Dec 1 02:17 CST, retrying forever and alarming nobody — so Regis's unscheduled messages never woke Félix. On Dec 3 Félix fixed it: watcher v3 calls https://matrix.aylons.com and https://ssh.aylons.com (no localhost), polls are clean with zero errors since restart, a failure alarm fires after 12 consecutive poll failures, and the endpoint inventory is recorded in a new canonical reference file, servers/service-endpoints.org on bruno-home.
- **Claim id:** 1cc57a6f754016373efe1f864323ee03
- **Speaker:** user
- **Updated at:** 2026-12-03T12:19:41.804750Z (UTC)

## [source:210] Fact

Updated: 2026-12-03 12:19:43.344776 UTC

- **Claim:** Torque restore rejects even the untouched original Nov 24 backup, so the fault is on the phone side — how the file is picked/read, most likely Google Drive streaming it as a virtual document in the picker — not in Félix's rebuilt zips (the v2 zip-metadata hypothesis was also disproven by the same error). Next step: download a local copy to Downloads and restore from local storage.
- **Claim id:** 21dd9720acdd64924dfe32053a33b87d
- **Speaker:** user
- **Updated at:** 2026-12-03T12:19:43.344776Z (UTC)

## [source:211] Boundary

Updated: 2026-12-03 12:19:41.678398 UTC

- **Claim:** Standing rule from Gustavo: no more localhost — use the full DNS hostname, by service or class of service, even if it resolves to the same machine. Every call of this kind has to be written to a reference file.
- **Claim id:** 25804592f36a0582afb2954e2bd680d6
- **Speaker:** user
- **Updated at:** 2026-12-03T12:19:41.678398Z (UTC)

## [source:212] Event

Updated: 2026-12-03 12:19:43.048948 UTC

- **Claim:** A Temu return (order PO-211-17552408371831842) auto-closes Thu Dec 4 at 13:01 CT. It may be the same return as the USPS-delivered Temu package Gustavo forwarded on Dec 1 asking 'What's this one?', but that link is unverified.
- **Claim id:** 27c523edc386cbea6c2cb8211e33b2a3
- **Speaker:** observed
- **Updated at:** 2026-12-03T12:19:43.048948Z (UTC)
- **Valid until:** 2026-12-04T23:59:59Z (UTC)

## [source:213] Correction

Updated: 2026-12-03 05:12:28.580321 UTC

- **Claim:** Gustavo did NOT kill the eBay API hunt sweep: after Félix killed the whole 4-hourly sweep on his 'kill this sweep' instruction, Gustavo corrected that he meant only the Intel NIC hunt, and the sweep was restored exactly as it was (same 4-hour cadence, next run 01:41) with only the three Intel NIC queries removed from the search set and caps. ZCOMBO, Zigbee plugs, the white-robot watch, Monsieur Madame, CatGenie and the other hunts keep running.
- **Claim id:** 2b288727a487e217e3fa0955d5c65dde
- **Speaker:** user
- **Updated at:** 2026-12-03T05:12:28.580321Z (UTC)

## [source:214] Fact

Updated: 2026-12-03 12:19:42.609403 UTC

- **Claim:** Gustavo's DJI Mic Mini receiver has no display — just a gain dial and LEDs — and he has no camera to work with, so his mic use is phone-only on the Pixel 11 Pro (voice journaling / dictation on the move and phone video).
- **Claim id:** 30497c0e754960e9e934e9747b95a898
- **Speaker:** user
- **Updated at:** 2026-12-03T12:19:42.609403Z (UTC)

## [source:215] Event

Updated: 2026-12-03 12:19:42.047936 UTC

- **Claim:** Gustavo decided to keep his DJI Mic Mini and dropped the cheaper second-kit / Hollyland Lark A1 idea — no purchase. The Lark A1 has no Bluetooth-direct at all (dongle-or-nothing), which gives up the feature that made him pick the DJI in the first place, so it is not a cheaper Mic Mini substitute for his workflow.
- **Claim id:** 321c16c4aca639cf8742fdc86cb37ad5
- **Speaker:** user
- **Updated at:** 2026-12-03T12:19:42.047936Z (UTC)

## [source:216] Fact

Updated: 2026-12-03 06:15:59.223412 UTC

- **Claim:** On Dec 2, 2026, Gustavo's Pixel 11 Pro was added on bruno-home in Syncthing-Fork under its new device identity (replacing the old Pixel 8 identity previously trusted for the call-recordings intake), and the 'Call Recordings - Felix intake' folder was shared to it; as of the end of the window Gustavo still had to accept bruno-home and the folder offer on the phone — no prompt had arrived when he checked, so he was instructed to add bruno-home by pasting its device ID.
- **Claim id:** 366214ae5b83f7c843a2e886d2b9c1a5
- **Speaker:** user
- **Updated at:** 2026-12-03T06:15:59.223412Z (UTC)

## [source:217] Fact

Updated: 2026-12-03 05:12:29.065721 UTC

- **Claim:** For Android, the Syncthing app to use is Syncthing-Fork, the community continuation of the official Syncthing Android app (discontinued December 2024); F-Droid is the dependable source, and it may also be on the Play Store. A fresh install gets a new device identity, so it will not match the old 'Pixel 8' device identity bruno-home already trusts for the call-recordings intake, and pairing requires authorising the new device ID. Gustavo asked which app to use for his Pixel 11 Pro; installation was not confirmed in this window.
- **Claim id:** 3aa0203e8ede71bfef1863c2a1eabae3
- **Speaker:** user
- **Updated at:** 2026-12-03T05:12:29.065721Z (UTC)

## [source:218] Event

Updated: 2026-12-03 06:15:59.152312 UTC

- **Claim:** For the Dec 3, 2026 06:00 garbage collection, the bins are already out except for the second floor; a reminder was set for ~05:30 on Dec 3 to take the second-floor garbage out before collection.
- **Claim id:** 4598dc002a764f63b49b20fabdf26a9e
- **Speaker:** user
- **Updated at:** 2026-12-03T06:15:59.152312Z (UTC)
- **Valid until:** 2026-12-03T23:59:59Z (UTC)

## [source:219] Event

Updated: 2026-12-03 12:19:42.940346 UTC

- **Claim:** The read-only open-loops sweep (Phase 1) was approved and completed on Dec 3: 371 raw listings deduped to 248 unique open loops (tracker/goals 144, memory 74, LiveIt 50 from a stale Nov 28 capture, Faifo/bridge 24, house 21, money 18, email ~13 distinct, family 13, ideas 10), with 83 of the 144 tracked items stale since before Nov 24. Deliverables are ~/workspace/cleanup-inventory/INVENTORY.org and COUNTS-2026-12-03.md. Phase 2 triage has not started and remains Gustavo-gated for a planning pomodoro.
- **Claim id:** 49a49a370ab8acf951b9f25ea267a5d0
- **Speaker:** user
- **Updated at:** 2026-12-03T12:19:42.940346Z (UTC)

## [source:220] Event

Updated: 2026-12-03 03:09:55.187538 UTC

- **Claim:** barradopirai (the Packard Bell laptop) completed its Tailscale join on Dec 2, 2026 and is on the tailnet at 100.88.193.117, completing its build list: Debian on its own internal disk, Docker, SSH, Wake-on-LAN, lid ignored, and now Tailscale. This supersedes the Dec 2 state where Tailscale was still pending Gustavo's one tap.
- **Claim id:** 54032d1bdebb5c81b80de9b7286065cb
- **Speaker:** user
- **Updated at:** 2026-12-03T03:09:55.187538Z (UTC)

## [source:221] Fact

Updated: 2026-12-03 03:09:55.727630 UTC

- **Claim:** barradopirai's aylons account password was set unattended by a preseed file as an encrypted hash and was never communicated to Gustavo, so he does not know it from chat; access to the machine is by SSH key and sudo there is passwordless.
- **Claim id:** 5f5606b668b87228fd8e19997ace827c
- **Speaker:** user
- **Updated at:** 2026-12-03T03:09:55.727630Z (UTC)

## [source:222] Fact

Updated: 2026-12-03 03:09:55.509333 UTC

- **Claim:** Gustavo is considering using barradopirai (the Packard) as a Tailscale gateway/subnet router for the bench network, so the GL.iNet travel router would stop acting as a gateway and become just a WireGuard tunnel from the router to the VPS, with Tailscale for the network handled by the laptop. No decision to implement this was made in the window; it was still at the whiteboard stage.
- **Claim id:** 6087042bbb0e14fd01d415b93c02147e
- **Speaker:** user
- **Updated at:** 2026-12-03T03:09:55.509333Z (UTC)

## [source:223] Event

Updated: 2026-12-03 06:15:58.734631 UTC

- **Claim:** On the evening of Dec 2, 2026, Gustavo asked Félix to send the definitive Torque setup file to load, wanting Torque working for the Dec 3 drive; Félix sent the verified Nov 24 definitive backup (44 PIDs, Fit 2015 profile, 40.0 L tank), with instructions to back up current Torque first, restore, restart, and set the current-fuel-level slider to the live ECU fuel reading at that moment — not 93%, which was only the Nov 24 post-fill value.
- **Claim id:** 61c22a4be4c8b72ae889b12c65582290
- **Speaker:** user
- **Updated at:** 2026-12-03T06:15:58.734631Z (UTC)
- **Valid until:** 2026-12-03T23:59:59Z (UTC)

## [source:224] Event

Updated: 2026-12-03 06:15:59.364832 UTC

- **Claim:** Gustavo listed a 'French class' as a pending item for Dec 3, 2026, separate from the Lycée enrollment, with no detail given in the window about which class it is.
- **Claim id:** 7ba460df0116b5ab3d6c215a60e3c0cf
- **Speaker:** user
- **Updated at:** 2026-12-03T06:15:59.364832Z (UTC)
- **Valid until:** 2026-12-03T23:59:59Z (UTC)

## [source:225] Event

Updated: 2026-12-03 12:19:41.903385 UTC

- **Claim:** On Dec 3 Gustavo had Félix send the personal-side computing-park draft to Regis (verified landed in the Regis + Félix Matrix room), as a correction to Regis's 04:42 assumptions: butanta is the thin-client cockpit, campinas the workhorse compute VM, saopaulo stays near-bare (Frigate/Jellyfin bare-metal), barradopirai is the bench satellite (not a generic utility box), thanglong keeps the Dropbox/Paperless pipeline, voltaredonda is explicitly unclaimed on the personal side, and the personal backup target is the one open item for Gustavo's ~12:00 lunch call.
- **Claim id:** 800b6f9132df25b0ee00e7d42fd02806
- **Speaker:** user
- **Updated at:** 2026-12-03T12:19:41.903385Z (UTC)

## [source:226] Fact

Updated: 2026-12-03 03:09:55.656530 UTC

- **Claim:** barradopirai (the Packard Bell laptop) sits only on the bench segment 192.168.99.0/24, at bench LAN address 192.168.99.10.
- **Claim id:** 828a651d3278c3f8121f146b59c6ac97
- **Speaker:** user
- **Updated at:** 2026-12-03T03:09:55.656530Z (UTC)

## [source:227] Event

Updated: 2026-12-03 05:12:28.998567 UTC

- **Claim:** barradopirai (the Packard Bell laptop) was turned off on the evening of Dec 2, 2026 at Gustavo's instruction, and Félix verified it stopped answering, in preparation for the trip to the lab on Dec 3.
- **Claim id:** 874482aa13253833190bac006ab6b360
- **Speaker:** user
- **Updated at:** 2026-12-03T05:12:28.998567Z (UTC)

## [source:228] Correction

Updated: 2026-12-03 05:12:28.924973 UTC

- **Claim:** The DJI Mic query stays in the eBay hunt sweep, retargeted to find a similar-but-cheaper microphone rather than a second DJI Mic Mini: Gustavo already owns a DJI Mic Mini (bought at Best Buy South Loop Nov 17 for $87.30), so the query is not stale — it should look for a very similar, cheaper unit. The specific cheaper model to target was not yet chosen in this window.
- **Claim id:** 8c507953f66946ea0d3abf3377bea58b
- **Speaker:** user
- **Updated at:** 2026-12-03T05:12:28.924973Z (UTC)

## [source:229] Event

Updated: 2026-12-03 03:09:55.795092 UTC

- **Claim:** For Thu Dec 3, 2026, Gustavo has Leo's 17:00 pickup, with Chinese tutoring at Bezazian at 17:15 right after pickup; that handoff is tight and cover for it was not confirmed as of the Dec 2 evening sync.
- **Claim id:** 8de4a37c70a341981f376de1d83eed6b
- **Speaker:** user
- **Updated at:** 2026-12-03T03:09:55.795092Z (UTC)
- **Valid until:** 2026-12-03T23:59:59Z (UTC)

## [source:230] Correction

Updated: 2026-12-03 12:19:42.496255 UTC

- **Claim:** The $59 eBay DJI Mic Mini kit (item 377605177132, seller skyflow_6) is USED, not new — seller notes 'Tested, working properly', possibly cosmetic wear / floor model / store return — and as of the Dec 3 live check it showed out of stock (319 sold), so the $59 second-kit route is closed.
- **Claim id:** 92f22b19809b1e6624a54c2f7215c7b8
- **Speaker:** user
- **Updated at:** 2026-12-03T12:19:42.496255Z (UTC)

## [source:231] Event

Updated: 2026-12-03 03:09:55.588390 UTC

- **Claim:** For Thu Dec 3, 2026, if Bob Wernersbach picks the 7 AM St. John meet, Gustavo would leave Uptown around 05:50, which would require cover for Leo's 07:00-08:30 drop-off; as of the Dec 2 evening sync that cover was not confirmed and the Thursday-vs-Friday choice was still open.
- **Claim id:** 96277bcc097704b94fc55f06ebcf9b46
- **Speaker:** user
- **Updated at:** 2026-12-03T03:09:55.588390Z (UTC)
- **Valid until:** 2026-12-03T23:59:59Z (UTC)

## [source:232] Event

Updated: 2026-12-03 03:09:55.436514 UTC

- **Claim:** barradopirai's CMOS battery is dead and its cell type was never identified (likely a CR2032, but possibly a wired-lead variant); Gustavo plans to bring a CR2032 from home to the lab on Dec 3, 2026 and replace it there, because soldering or improvising leads would be easier at the lab than at home and bringing one avoids a stockroom trip.
- **Claim id:** 9f4a19c89824a19f7436bb207b75b687
- **Speaker:** user
- **Updated at:** 2026-12-03T03:09:55.436514Z (UTC)
- **Valid until:** 2026-12-03T23:59:59Z (UTC)

## [source:233] Event

Updated: 2026-12-03 12:19:43.249142 UTC

- **Claim:** A Temu return for a 4-piece pan/pot set uses UPS return code UNPK-1Z0JA1729070489820_5972 (embedded UPS tracking 1Z0JA1729070489820); UPS scans the code and prints the label, with the usual drop at The UPS Store, 5315 N Clark. Gustavo forwarded the Temu return screenshot on Dec 3. No drop-off deadline was visible.
- **Claim id:** b08e5864f0d8dd7199a7e261590e00ef
- **Speaker:** user
- **Updated at:** 2026-12-03T12:19:43.249142Z (UTC)

## [source:234] Fact

Updated: 2026-12-03 03:09:55.309052 UTC

- **Claim:** barradopirai's Wake-on-LAN works from fully powered off (SSH up within about two minutes), and its Seagate internal disk passed SMART with 0 bad sectors, indicating the old Windows blue screen was not caused by the disk.
- **Claim id:** b33c5d30a4fb7439d3ba3fe905611dd9
- **Speaker:** user
- **Updated at:** 2026-12-03T03:09:55.309052Z (UTC)

## [source:235] Correction

Updated: 2026-12-03 12:19:41.565541 UTC

- **Claim:** The 17:00 AMA pickup → 17:15 Bezazian Chinese tutoring handoff is NOT tight: it is tried and tested, AMA (1214 W Carmen) to Bezazian (1226 W Ainslie) is the same west block, about a quarter mile / ~5 minutes. The 'tight' framing came only from the 15-minute clock gap, never from the distance, and it had propagated through the Dec 2 evening sync, the Dec 3 morning card, and to Regis as an open question.
- **Claim id:** c6057a849a2db6840248cfbe6f53fbea
- **Speaker:** user
- **Updated at:** 2026-12-03T12:19:41.565541Z (UTC)

## [source:236] Event

Updated: 2026-12-03 12:19:42.838019 UTC

- **Claim:** LiveIt was fixed on Dec 3: the cloud-status IncompleteRead failures were caused by this VM's egress proxy truncating the tail of responses (~50% per attempt, size-independent — the same phenomenon behind the Nov 27–28 1.36 MB failures), not LiveIt's server or the client. The installed client now requests gzip, reads chunked with Content-Length checks, and retries incomplete bodies up to 6 times; cloud-status verified 3/3. The 'entries add' journal functions were then ported from staging (93 lines added, 0 removed) and verified live with a create→delete round trip on the aylons@gmail.com account, leaving only the tombstone behind — so LiveIt journal writes now work end to end.
- **Claim id:** cb957f8744f5b18b0b7a7dae1bca27d5
- **Speaker:** user
- **Updated at:** 2026-12-03T12:19:42.838019Z (UTC)

## [source:237] Event

Updated: 2026-12-03 04:19:53.369934 UTC

- **Claim:** On the evening of Dec 2, 2026, Gustavo had Felix send Bob Wernersbach a revised TrueZONE meet offer: Thursday Dec 3 or Friday Dec 4 at 7 AM, or Tuesday Dec 8 at 4:30 PM, all at the St. John police station. The Thursday afternoon 4:30 option was dropped because it clashed with Leo's 17:00 pickup; Tuesday afternoon works because Tuesday pickup is Hiển Anh's. Awaiting Bob's reply.
- **Claim id:** e51a2fe9c446fb91c352274d3017475a
- **Speaker:** user
- **Updated at:** 2026-12-03T04:19:53.369934Z (UTC)
- **Valid until:** 2026-12-08T23:59:59Z (UTC)

## [source:238] Event

Updated: 2026-12-03 12:19:43.158076 UTC

- **Claim:** Argonne Child Development Center forms for Leo were due Nov 17 and were flagged overdue Nov 30; the sweep surfaced this as new to the inventory — it was on no list of Félix's.
- **Claim id:** e9502209ec1c958af988581acf931b78
- **Speaker:** observed
- **Updated at:** 2026-12-03T12:19:43.158076Z (UTC)

## [source:239] Preference

Updated: 2026-12-03 06:15:58.620387 UTC

- **Claim:** Gustavo expects Félix to proactively advise him when to fill the 2015 Honda Fit's tank, using Torque/HA fuel readings — he flagged that this advice was missing and asked whether Torque is working.
- **Claim id:** efc704ca7e9e6d78912bec636535260a
- **Speaker:** user
- **Updated at:** 2026-12-03T06:15:58.620387Z (UTC)

## [source:240] Fact

Updated: 2026-12-03 06:15:59.294398 UTC

- **Claim:** In the cheaper-than-DJI-Mic-Mini hunt, the benchmark is a ~$59 eBay import kit of the same Mic Mini (no functional compromise, but slower shipping, thinner return path and seller risk; skyflow_6 was the $59 seller with real feedback). The cheaper alternatives compromise: Hollyland Lark A1 (~$33) is phone-first with a USB-C plug receiver, no camera receiver with 3.5mm out/display and shorter range; Neewer CM28 Pro (~$50) has bulkier transmitters and weaker noise cancellation.
- **Claim id:** f859e8d52155ed2d7314f35fe49e4d5c
- **Speaker:** user
- **Updated at:** 2026-12-03T06:15:59.294398Z (UTC)

