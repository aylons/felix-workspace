# HA ↔ Google Home / Gemini — prep (checked live 2026-11-11 ~22:46 CST)

## Verified current state (Felix, live via HA API)
- HA 2026.10.4, RUNNING, external_url = https://home.aylons.com/ — valid SSL verified from outside (HTTP 200, cert OK, /api/ returns HA 401 as expected). Manual-route prerequisite MET.
- `cloud` component loaded but NOT signed into Home Assistant Cloud / Nabu Casa (no cloud config entry).
- `google_assistant` NOT configured (no component, no service domain).
- Google Gemini conversation integration NOT configured.
- Already loaded: nest ("Kenmore"), cast, matter.
- House voice hardware is all Alexa/Echo/Fire TV. No Google/Nest speaker or display in HA. Only Cast device: HAKO mini (projector, unavailable).
- Exposable inventory: light 15, switch 187 (!), cover 18, climate 1, script 11, scene 1, vacuum 2, alarm_control_panel 6, camera 7, input_boolean 9, media_player 19.
  => Do NOT expose by default. Use expose_by_default: false or a tight exposed_domains list + entity_config, or Google Home gets flooded with ~187 switches.

## Firefox-profile fact check (2026-11-11, Felix correction)
Felix wrongly told Gustavo his Firefox profile "was never transferred." Record: BOTH sisters were transferred Nov 9 (Capital One 160 MB + main 2.0 GB at /home/aylons/firefox-profiles/ on bruno-home) and clone-verified: Capital One sister → capitaloneshopping.com signed in as Gustavo; main sister → Playwright Firefox clone rendered Amazon signed in (Hiển Anh's session); Nov 11 relay: normally-launched Firefox on a main-profile clone = checkbox-only on the Accelerant gate. NEVER verified until 2026-11-11: a GOOGLE session in a clone. That night's check: main sister holds 188 Google cookies incl. SID/HSID/SSID/APISID/SAPISID/__Secure-1PSID (a live Google session exists in the profile); Render verdict (retrieved 2026-11-12 05:41 CST once SSH paths recovered; the box itself never went down — up 20 days, load 0.24; the overnight failure was Felix's access paths): GOOGLE SESSION DOES NOT TRANSPLANT. The clone rendered SIGNED OUT on both myaccount.google.com (public about page) and console.home.google.com (account chooser, all 4 of his accounts listed as "Signed out"), and Google pruned cookies in the clone on contact (2486→1437 total, 188→147 Google). Clone was disposable/deleted; sister untouched. Conclusion: unlike Amazon/Capital One, a Firefox profile clone does NOT carry a usable Google login — any automated Google-console route still needs a fresh in-browser Google sign-in + 2FA from Gustavo. The manual walkthrough stands.

## The three real paths (Nov 2026)
1. **Home Assistant Cloud (Nabu Casa)** — $6.50/mo or $65/yr, 30-day free trial. Settings → Home Assistant Cloud → sign in → enable Google Assistant → link "Home Assistant Cloud" in Google Home app (Devices → + Add → Works with Google Home). Also covers Alexa + remote access + cloud STT/TTS. Easiest, maintained by Nabu Casa.
2. **Manual Google Assistant (free)** — Google Home Developer Console Cloud-to-Cloud project + HomeGraph API + service account + YAML below. ~30–60 min. Gustavo-only steps: sign in to console.home.google.com / Google Cloud with his Google account, create project, create service account key JSON (deliver via Secure Vault / file drop, never chat), link [test] app in Google Home app on his phone, add Hiển Anh as project Viewer if she should link too.
3. **Matter Hub (local, free, community RiDDiX fork)** — exposes picked entities as a Matter bridge to Google/Alexa/Apple at once, fully local. BLOCKER for Google: needs a physical Google Matter controller on the LAN (Nest Hub / Hub Max / Nest Wifi Pro / Google TV Streamer) — Google Home app alone is not enough. Gustavo has none today. His Matter-capable Echos could use it for Alexa, not Google.

Gemini note: no separate Gemini integration is needed for voice control. Gemini for Home runs on the same cloud-to-cloud Smart Home layer as Assistant — Google: "Gemini for Home will work with the same third party services that worked with Google Assistant." Once HA is linked (path 1 or 2), Gemini on the phone / any future Nest speaker controls the same exposed entities.

Separate optional add-on: **Google Gemini inside HA** (Settings → Devices & Services → Google Gemini, needs a Gemini API key from AI Studio) — makes Gemini HA Assist's conversation agent/STT/TTS. Unrelated to Google Home linking; can be added anytime in ~5 min.

## Manual route — exact values for this instance
- PROJECT (created by Gustavo 2026-11-11): name "Home Assistant Kenmore", Project ID: home-assistant-bruno-503720
- OAuth Client ID: https://oauth-redirect.googleusercontent.com/r/home-assistant-bruno-503720
- Client Secret: any string, no special chars (HA ignores it)
- Authorization URL: https://home.aylons.com/auth/authorize
- Token URL: https://home.aylons.com/auth/token
- Cloud fulfillment URL: https://home.aylons.com/api/google_assistant
- Scopes: email, name
- Service account: role "Service Account Token Creator", JSON key renamed SERVICE_ACCOUNT.json → HA /config folder; enable HomeGraph API in the same Google Cloud project.
- App icon: app-icon-144.png in this folder (144×144, ready to upload).
- Local fulfillment: skip on first pass (can add later; needs the app.js upload + mDNS scan config).

## YAML template (configuration.yaml — add only after project exists)
```yaml
google_assistant:
  project_id: YOUR_PROJECT_ID
  service_account: !include SERVICE_ACCOUNT.json
  report_state: true
  expose_by_default: false
  entity_config:
    # add curated entities here, e.g.:
    # light.living_room:
    #   expose: true
    #   room: LIVING_ROOM
```
Then restart HA, then in Google Home app: Devices → + Add → Works with Google Home → "[test] <project name>" → log into HA → assign rooms. Verify with google_assistant.request_sync and a real command.
