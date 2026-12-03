# Muse from Meta — Firefox conversion (unofficial port)

Source: "Muse from Meta" Chrome Web Store listing, v2.1.3
(`jnakhhjmpmoohbjgfccbccfoifnmbdjd`, offered by Meta). Converted
2026-11-18 by Félix at Gustavo's request, for personal use. This is not a
Meta product and is not signed by Mozilla.

## Install

Requires Firefox 139 or newer (tab groups + current sidebar APIs).

Temporary (any Firefox, lasts until Firefox quits):
1. Open `about:debugging#/runtime/this-firefox`
2. "Load Temporary Add-on…" and pick `muse-from-meta-firefox-2.1.3.xpi`

Permanent (Developer Edition / Nightly / ESR only — release Firefox
refuses unsigned extensions):
1. `about:config` → set `xpinstall.signatures.required` to `false`
2. `about:addons` → gear menu → "Install Add-on From File…" → pick the .xpi

Then use the Muse button in the toolbar / sidebar button to open the
panel and sign in with your Meta account as in Chrome.

## What was changed

- `manifest.json` rewritten for Firefox MV3:
  - `side_panel` → `sidebar_action` (panel page unchanged)
  - background `service_worker` → `scripts: [firefox-compat.js, background.js]`
    (event page, still an ES module)
  - added `browser_specific_settings.gecko` — id
    `muse-from-meta@firefox-port.invalid`, `strict_min_version: 139.0`
  - removed `update_url` (Chrome Web Store) and `minimum_chrome_version`
  - removed `externally_connectable`; replaced by the bridge below
  - permissions: dropped `debugger` and `sidePanel` (no Firefox
    equivalent); everything else kept
- `firefox-compat.js` (new, loaded before the original background code):
  - `chrome.sidePanel` backed by `browser.sidebarAction`, including
    emulating `openPanelOnActionClick`
  - `chrome.runtime.onConnectExternal` / `onMessageExternal` as in-memory
    events that bridge ports are dispatched to
  - `chrome.debugger` stub that rejects with a clear error instead of
    throwing TypeErrors that would kill the background script
  - `tabGroups` / `tabs.group` / `action.openPopup` stubs for older Firefox
- `firefox-bridge.js` (new content script on the six Meta/Muse origins):
  the standard Firefox replacement for `externally_connectable` — a
  `window.postMessage` bridge (`{__museBridge: "connect"}` → runtime port
  named `__muse_external_bridge`). Meta's web client currently only
  initiates the Chrome-style connection, so it won't use this bridge
  unless Meta opts in; the sidebar panel doesn't depend on it.
- `native-host-manifest-firefox.json` (template): to link the desktop
  app, register Meta's native host `com.meta.muse.endo` for Firefox —
  copy it to `~/.mozilla/native-messaging-hosts/` (Linux),
  `~/Library/Application Support/Mozilla/NativeMessagingHosts/` (macOS)
  or the Mozilla registry key (Windows), and replace the `path` with the
  host binary Meta's app installs for Chrome. Without this, the
  extension simply runs unlinked, as it does before sign-in on Chrome.

All other files (panel, confirm and microphone pages, locales, icons,
the WASM browser core, overlay) are byte-identical to the Chrome build.

## What works / what can't

Works (verified by install + runtime probe in Firefox 159):
sidebar panel with the Muse chat iframe, sign-in flow plumbing,
storage, tabs/windows management, tab groups (Firefox 139+), context
menus, alarms, declarativeNetRequest rules, keyboard command
(Alt+Shift+C), microphone page.

Cannot work in Firefox, for anyone: Muse's tab-driving uses
`chrome.debugger` (Chrome DevTools Protocol) — attach, sendCommand,
getTargets — and Firefox extensions have no CDP API. Those calls fail
cleanly in this port; the agent cannot drive Firefox tabs the way it
drives Chrome tabs. Likewise, a muse.ai tab cannot silently connect to
the extension (no `externally_connectable` in Firefox).

## Verification performed

- `web-ext lint`: 0 errors (17 warnings, all static references to the
  shimmed `debugger`/`sidePanel` APIs inside the original minified code)
- Temporary install of the shipped .xpi in Firefox 159 (geckodriver):
  installed under the gecko id above
- Runtime probe build (same package + a probe script): confirmed the
  original background script runs to completion under the shim —
  `chrome.sidePanel.open` present, background registered its
  `onConnectExternal` listener, `sidebarAction.open` present,
  `chrome.debugger` stub rejects as designed, `setPanelBehavior` OK

## Layout of this project folder

- `original/muse-chrome.zip` — the Chrome package as downloaded
- `unpacked/Muse_from_Meta/` — pristine unpacked Chrome extension
- `firefox/` — the converted extension source (this is what the .xpi is)
- `muse-from-meta-firefox-2.1.3.xpi` / `.zip` — the deliverable
