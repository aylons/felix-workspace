/*
 * firefox-bridge.js — replaces Chrome's `externally_connectable` for the
 * Firefox port of Muse from Meta.
 *
 * In Chrome, muse.ai (and the other Meta origins in host_permissions)
 * reach the extension directly with chrome.runtime.connect(<store id>).
 * Firefox does not let web pages message extensions that way, so this
 * content script offers the page a window.postMessage bridge instead:
 *
 *   Page -> bridge:  window.postMessage({ __museBridge: "connect" }, "*")
 *                    opens a runtime port named "__muse_external_bridge";
 *                    firefox-compat.js re-dispatches it to the listeners
 *                    the background script registered on
 *                    chrome.runtime.onConnectExternal.
 *   Page -> port:    window.postMessage({ __museBridge: "message",
 *                                          portId, message }, "*")
 *   Port -> page:    window.postMessage({ __museBridgePort: "message",
 *                                          portId, message }, origin)
 *                    and { __museBridgePort: "disconnect", portId }.
 *   Bridge -> page:  on load it posts
 *                    { __museBridge: "ready", extensionId } so a page that
 *                    knows this protocol can discover the port.
 *
 * NOTE: Meta's current web client only initiates the Chrome-style
 * connection, so it will not use this bridge unless/until Meta's page
 * code opts into it. The bridge is the standard Firefox pattern and is
 * here so the plumbing exists; the sidebar panel (which embeds muse.ai
 * in an extension page) does not depend on it.
 */
(function () {
  "use strict";
  var ports = new Map();
  var nextId = 1;

  function postToPage(data) {
    window.postMessage(data, window.location.origin);
  }

  try {
    postToPage({ __museBridge: "ready", extensionId: chrome.runtime.id });
  } catch (e) {}

  window.addEventListener("message", function (event) {
    if (event.source !== window) return;
    var data = event.data;
    if (!data || typeof data !== "object" || !data.__museBridge) return;

    if (data.__museBridge === "connect") {
      var portId = nextId++;
      var port;
      try {
        port = chrome.runtime.connect({ name: "__muse_external_bridge" });
      } catch (e) {
        postToPage({ __museBridgePort: "error", portId: portId, message: String(e) });
        return;
      }
      ports.set(portId, port);
      port.onMessage.addListener(function (message) {
        postToPage({ __museBridgePort: "message", portId: portId, message: message });
      });
      port.onDisconnect.addListener(function () {
        ports.delete(portId);
        postToPage({ __museBridgePort: "disconnect", portId: portId });
      });
      postToPage({ __museBridgePort: "connected", portId: portId });
      return;
    }

    if (data.__museBridge === "message" && data.portId != null) {
      var p = ports.get(data.portId);
      if (p) {
        try { p.postMessage(data.message); } catch (e) {}
      }
      return;
    }

    if (data.__museBridge === "disconnect" && data.portId != null) {
      var dp = ports.get(data.portId);
      if (dp) {
        try { dp.disconnect(); } catch (e) {}
        ports.delete(data.portId);
      }
    }
  });
})();
