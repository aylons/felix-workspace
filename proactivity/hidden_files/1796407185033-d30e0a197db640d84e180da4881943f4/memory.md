## [source:203] Fact

Updated: 2026-12-04 17:11:37.682878 UTC

- **Claim:** Desk-sensor build parts were selected and priced on Dec 4, 2026 and the full list with links was sent to Regis; Gustavo is buying, with no purchases from Félix. Picks: Seeed XIAO ESP32S3 ($7.49); LD2410C mmWave, chosen over the LD2450 because the 2410C detects a seated, still person and has a native ESPHome component; pre-soldered BH1750 GY-302 ($6.98); RC-33 NC reed contact 5-pack ($11.49); ReSpeaker Lite kit with pre-soldered XIAO ESP32S3 ($29.90), effectively as good as the $64 v2.0 array for one person sitting at the desk.
- **Claim id:** 04ea7513049eb7cd755871a67c89920d
- **Speaker:** user
- **Updated at:** 2026-12-04T17:11:37.682878Z (UTC)

## [source:204] Fact

Updated: 2026-12-04 17:11:37.505938 UTC

- **Claim:** The GL.iNet bench router at 192.168.8.1 only offers the old ssh-rsa host key, which modern OpenSSH refuses by default, so SSH to it requires allowing that algorithm back: ssh -o HostKeyAlgorithms=+ssh-rsa root@192.168.8.1.
- **Claim id:** 5a849514a847cb1cf3cbf925e7a0f432
- **Speaker:** user
- **Updated at:** 2026-12-04T17:11:37.505938Z (UTC)

## [source:205] Event

Updated: 2026-12-04 17:11:37.261517 UTC

- **Claim:** On Dec 4, 2026 the permanent remote-wake fix for barradopirai (the Argonne bench machine) was installed and verified working: etherwake was installed on the GL.iNet bench router with the wake script at /root/wake-barradopirai.sh (etherwake -i br-lan 00:1d:60:48:56:df), the test wake succeeded, and barradopirai was back up since ~10:45 with SSH and Docker active, bench address 192.168.8.132, forwarding on, and the route to the bench live through her again. Any future power-off is now recoverable with the router script, without a site visit. The etherwake package survives router reboots but a firmware upgrade wipes it, requiring reinstall.
- **Claim id:** dd148d762fa88f9ff4d7e8c1a5f7ba0f
- **Speaker:** user
- **Updated at:** 2026-12-04T17:11:37.261517Z (UTC)

## [source:206] Preference

Updated: 2026-12-04 17:11:37.598529 UTC

- **Claim:** When sending Gustavo commands to copy, send one command per message, in a code block so the quotation marks copy as straight ASCII.
- **Claim id:** f786e0d387f4911a4a65f798cc7513b5
- **Speaker:** user
- **Updated at:** 2026-12-04T17:11:37.598529Z (UTC)

