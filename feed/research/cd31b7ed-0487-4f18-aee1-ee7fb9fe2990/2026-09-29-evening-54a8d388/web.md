Beat: web
Angle: Web fits the reader's open "my interests" prompt via his live deal, smart-home, and DIY electronics threads and holds the strongest story odds tonight after a long run of printed units while tracking and schedule show no clearer signal.

## ESPHome's September release encrypts OTA updates with your HA key
[September's release](https://esphome.io/blog/2026/09/16/esphome-2026-9/) finally encrypts the ESPHome update path: OTA updates now run Noise (ChaCha20-Poly1305) off the same key that secures your Home Assistant link. If your configs still carry an `ota:` password, update in two steps: the password stays for the first flash, then the encryption key replaces it, since unencrypted OTA stops working in 2027.3.0. Today's 2026.9.1 is the install target, with safe-mode upload fixes on top, and builds got faster too: the package phase dropped from 36% to 25% of build time.
- https://esphome.io/blog/2026/09/16/esphome-2026-9/ (published 2026-09-16)
