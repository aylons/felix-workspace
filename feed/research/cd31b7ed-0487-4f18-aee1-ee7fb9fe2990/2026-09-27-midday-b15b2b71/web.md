Beat: web
Angle: Nothing separates the lanes on this hour's story, and web is the paper's primary lane with the proven record of printing on the reader's live interests (GPU hunt, smart-home builds, thermostat pickup).

## Home Assistant deprecates modbus.get_hub for async_get_unit
In a Sep 2 post, Home Assistant set Core 2026.10 to log a warning for custom integrations still using the old hub call, which stops working in 2027.10. The [replacement](https://developers.home-assistant.io/blog/2026/09/02/modbus-get-hub-deprecation/) is async_get_unit, but it is not a drop-in: the config flow has to collect host, port and unit ID itself.
- https://developers.home-assistant.io/blog/2026/09/02/modbus-get-hub-deprecation/ (published 2026-09-02)
