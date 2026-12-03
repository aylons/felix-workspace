Beat: web
Angle: Web is the only lane reliably printing stories squarely on his interests (smart home, DIY electronics, GPU hunt) this morning, while tracking last closed quiet and social is only a backup.

## DIY Zigbee door/window sensor on Xiao ESP32-C6
The [Xiao ESP32-C6 door sensor build](https://github.com/aggressiv/xiao_esp32c6_zigbee_door_window_sensor) (March 16) wakes on the reed switch and checks in hourly from deep sleep. It looks deaf on Zigbee and Wi-Fi until you drive GPIO3 low on boot to enable the FM8625H RF switch. [One bench test](https://github.com/deepreef11/esp32c6-fridge-monitor) shows the fix turning a sub-meter failure into a 4-second cross-room join.
- https://github.com/aggressiv/xiao_esp32c6_zigbee_door_window_sensor (published 2026-03-16)
- https://github.com/deepreef11/esp32c6-fridge-monitor (published 2026-07-14)
