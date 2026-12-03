Beat: web
Angle: the hour's picked lane (tracking) came back with nothing, so the paper's primary lane carries it

## Sonoff's newer PP10 choked on a 76-device network
A Zigbee2MQTT user found [Sonoff's newer PP10 could not load his 76-device backup](https://community.home-assistant.io/t/zigbee-coordinator-replacement/1035004) because its TCLK array caps at 40 entries. Replies today point instead to updated Z-Stack firmware that mitigates the NWK_TABLE_FULL and BUFFER_FULL crashes he hit next.
- https://community.home-assistant.io/t/zigbee-coordinator-replacement/1035004 (published 2026-11-16)
