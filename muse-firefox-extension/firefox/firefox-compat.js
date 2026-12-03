/*
 * firefox-compat.js — Firefox compatibility shim for the Muse from Meta
 * Chrome extension (unofficial port). Loaded BEFORE background.js
 * (see manifest.json -> background.scripts). It only fills in Chrome APIs
 * that Firefox does not provide; everything Firefox already implements
 * (tabs, windows, storage, alarms, contextMenus, declarativeNetRequest,
 * webNavigation, nativeMessaging, i18n, runtime messaging inside the
 * extension) is left untouched.
 *
 * What it provides:
 *  1. chrome.sidePanel        -> backed by browser.sidebarAction
 *  2. chrome.runtime.onConnectExternal / onMessageExternal
 *                             -> in-memory events; ports from the
 *                                firefox-bridge.js content script are
 *                                re-dispatched here (Firefox has no
 *                                externally_connectable).
 *  3. chrome.debugger         -> stub that fails cleanly. Firefox
 *                                extensions have NO Chrome DevTools
 *                                Protocol API, so Muse's CDP tab-driving
 *                                cannot work in Firefox. The stub keeps
 *                                `chrome.debugger.sendCommand.bind(...)`
 *                                etc. from throwing TypeErrors that would
 *                                kill the background script; calls reject
 *                                with a descriptive error instead, which
 *                                the extension's own try/catch paths
 *                                already handle.
 *  4. chrome.tabGroups / tabs.group stubs for Firefox < 139.
 *  5. chrome.action.openPopup stub where missing.
 */
(function () {
  "use strict";
  var g = globalThis;
  if (typeof g.chrome === "undefined" && typeof g.browser !== "undefined") {
    g.chrome = g.browser;
  }
  var chromeApi = g.chrome;
  if (!chromeApi || !chromeApi.runtime) return;
  var browserApi = g.browser || chromeApi;

  function fakeEvent() {
    var listeners = new Set();
    return {
      addListener: function (fn) { listeners.add(fn); },
      removeListener: function (fn) { listeners.delete(fn); },
      hasListener: function (fn) { return listeners.has(fn); },
      hasListeners: function () { return listeners.size > 0; },
      _emit: function () {
        var args = Array.prototype.slice.call(arguments);
        listeners.forEach(function (fn) {
          try { fn.apply(null, args); } catch (e) { /* listener errors stay local */ }
        });
      },
    };
  }

  /* ---- 1. sidePanel -> sidebarAction ------------------------------- */
  if (!chromeApi.sidePanel) {
    var openOnActionClick = false;
    var sidebar = browserApi.sidebarAction || null;
    chromeApi.sidePanel = {
      open: function (opts) {
        opts = opts || {};
        if (!sidebar || !sidebar.open) {
          return Promise.reject(new Error("Firefox sidebarAction is unavailable"));
        }
        var arg = opts.windowId != null ? { windowId: opts.windowId } : undefined;
        try {
          var p = sidebar.open(arg);
          return Promise.resolve(p).catch(function () { return sidebar.open(); });
        } catch (e) {
          try { return Promise.resolve(sidebar.open()); } catch (e2) { return Promise.reject(e2); }
        }
      },
      setPanelBehavior: function (behavior) {
        openOnActionClick = !!(behavior && behavior.openPanelOnActionClick);
        return Promise.resolve();
      },
      getPanelBehavior: function () {
        return Promise.resolve({ openPanelOnActionClick: openOnActionClick });
      },
      setOptions: function () { return Promise.resolve(); },
      getOptions: function () { return Promise.resolve({}); },
    };
    // Emulate Chrome's openPanelOnActionClick: clicking the Muse toolbar
    // button opens the sidebar panel. (Firefox also shows a dedicated
    // sidebar button for sidebar_action, which works independently.)
    try {
      var actionApi = chromeApi.action || chromeApi.browserAction;
      if (actionApi && actionApi.onClicked) {
        actionApi.onClicked.addListener(function () {
          if (openOnActionClick && sidebar && sidebar.open) {
            try { Promise.resolve(sidebar.open()).catch(function () {}); } catch (e) {}
          }
        });
      }
    } catch (e) {}
  }

  /* ---- 2. External messaging --------------------------------------- */
  // Firefox defines runtime.onConnectExternal but it can never fire from a
  // web page (no externally_connectable). Replace it with an in-memory
  // event and forward both (a) any real external connection attempts and
  // (b) bridge ports opened by firefox-bridge.js into it.
  var externalConnect = fakeEvent();
  try {
    var realOnConnectExternal = chromeApi.runtime.onConnectExternal;
    if (realOnConnectExternal && realOnConnectExternal.addListener) {
      realOnConnectExternal.addListener(function (port) { externalConnect._emit(port); });
    }
  } catch (e) {}
  try { chromeApi.runtime.onConnectExternal = externalConnect; } catch (e) {}

  var externalMessage = fakeEvent();
  try {
    var realOnMessageExternal = chromeApi.runtime.onMessageExternal;
    if (realOnMessageExternal && realOnMessageExternal.addListener) {
      realOnMessageExternal.addListener(function (msg, sender, sendResponse) {
        externalMessage._emit(msg, sender, sendResponse);
      });
    }
  } catch (e) {}
  try { chromeApi.runtime.onMessageExternal = externalMessage; } catch (e) {}

  try {
    chromeApi.runtime.onConnect.addListener(function (port) {
      if (port && port.name === "__muse_external_bridge") {
        externalConnect._emit(port);
      }
    });
  } catch (e) {}

  /* ---- 3. debugger stub -------------------------------------------- */
  if (!chromeApi.debugger) {
    var unavailable = function () {
      return Promise.reject(new Error(
        "chrome.debugger is not available in Firefox: CDP tab automation is unsupported in this port"
      ));
    };
    chromeApi.debugger = {
      attach: unavailable,
      detach: function () { return Promise.resolve(); },
      sendCommand: unavailable,
      getTargets: function () { return Promise.resolve([]); },
      onEvent: fakeEvent(),
      onDetach: fakeEvent(),
    };
  }

  /* ---- 4. tabGroups stubs (Firefox >= 139 has the real API) -------- */
  if (!chromeApi.tabGroups) {
    var noGroups = function () {
      return Promise.reject(new Error("chrome.tabGroups is unavailable in this Firefox version"));
    };
    chromeApi.tabGroups = {
      get: noGroups,
      query: function () { return Promise.resolve([]); },
      update: noGroups,
      move: noGroups,
      onCreated: fakeEvent(),
      onRemoved: fakeEvent(),
      onUpdated: fakeEvent(),
      onMoved: fakeEvent(),
      TAB_GROUP_ID_NONE: -1,
    };
  }
  if (chromeApi.tabs && !chromeApi.tabs.group) {
    chromeApi.tabs.group = function () {
      return Promise.reject(new Error("chrome.tabs.group is unavailable in this Firefox version"));
    };
  }
  if (chromeApi.tabs && !chromeApi.tabs.ungroup) {
    chromeApi.tabs.ungroup = function () { return Promise.resolve(); };
  }

  /* ---- 5. action.openPopup stub ------------------------------------- */
  if (chromeApi.action && !chromeApi.action.openPopup) {
    chromeApi.action.openPopup = function () {
      return Promise.reject(new Error("chrome.action.openPopup is unavailable in this Firefox version"));
    };
  }
})();
