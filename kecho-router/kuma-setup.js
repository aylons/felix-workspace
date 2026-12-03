// Uptime Kuma first-time setup + monitor loader (runs INSIDE the kuma container)
// Env: KUMA_PORT, NTFY_URL, NTFY_TOPIC, NTFY_NAME, MONITORS_FILE, CRED_FILE, STATUS_SLUG, STATUS_TITLE
const { io } = require("/app/node_modules/socket.io-client");
const fs = require("fs");
const crypto = require("crypto");

const PORT = process.env.KUMA_PORT || "3001";
const CRED_FILE = process.env.CRED_FILE || "/app/data/.felix-admin.json";
const monitors = JSON.parse(fs.readFileSync(process.env.MONITORS_FILE, "utf8"));

const defaults = {
    type: "http", url: "https://", method: "GET", interval: 60, retryInterval: 30,
    resendInterval: 0, maxretries: 2, timeout: 20, notificationIDList: {},
    ignoreTls: false, upsideDown: false, packetSize: 56, expiryNotification: false,
    maxredirects: 10, accepted_statuscodes: ["200-299"], dns_resolve_type: "A",
    dns_resolve_server: "1.1.1.1", docker_container: "", docker_host: null, proxyId: null,
    mqttUsername: "", mqttPassword: "", mqttTopic: "", mqttSuccessMessage: "",
    authMethod: null, oauth_auth_method: "client_secret_basic", httpBodyEncoding: "json",
    kafkaProducerBrokers: [], kafkaProducerSaslOptions: { mechanism: "None" },
    kafkaProducerSsl: false, kafkaProducerAllowAutoTopicCreation: false, gamedigGivenPortOnly: true,
    parent: null, name: "",
};

function emit(socket, ...args) {
    return new Promise((resolve, reject) => {
        const t = setTimeout(() => reject(new Error("timeout: " + args[0])), 20000);
        socket.emit(...args, (res) => { clearTimeout(t); resolve(res); });
    });
}
const sleep = (ms) => new Promise(r => setTimeout(r, ms));

(async () => {
    const socket = io(`http://127.0.0.1:${PORT}`, { transports: ["websocket", "polling"] });
    const pushed = { monitors: null, notifications: null };
    socket.on("monitorList", (list) => { pushed.monitors = list; });
    socket.on("notificationList", (list) => { pushed.notifications = list; });
    await new Promise((res, rej) => { socket.on("connect", res); socket.on("connect_error", rej); setTimeout(() => rej(new Error("connect timeout")), 15000); });
    console.log("connected");

    let creds;
    const needSetup = await emit(socket, "needSetup");
    console.log("needSetup:", needSetup);
    if (needSetup) {
        const password = crypto.randomBytes(24).toString("base64url");
        creds = { username: "felix", password };
        const r = await emit(socket, "setup", creds.username, creds.password);
        if (!r || !r.ok) throw new Error("setup failed: " + JSON.stringify(r));
        fs.writeFileSync(CRED_FILE, JSON.stringify(creds), { mode: 0o600 });
        console.log("setup done, credentials stored in container data volume");
    } else {
        creds = JSON.parse(fs.readFileSync(CRED_FILE, "utf8"));
        console.log("already set up, using stored credentials");
    }

    const login = await emit(socket, "login", { username: creds.username, password: creds.password, token: "" });
    if (!login || !login.ok) throw new Error("login failed: " + JSON.stringify(login));
    console.log("login ok");
    await sleep(1000);

    // Server pushes monitorList / notificationList events after login
    for (let i = 0; i < 20 && (!pushed.monitors || !pushed.notifications); i++) await sleep(500);

    // Dedupe monitors + notifications (keep lowest id per name)
    if (pushed.monitors) {
        const byName = {};
        for (const m of Object.values(pushed.monitors)) { (byName[m.name] = byName[m.name] || []).push(m.id); }
        for (const [name, ids] of Object.entries(byName)) {
            ids.sort((a, b) => a - b);
            for (const dup of ids.slice(1)) {
                const r = await emit(socket, "deleteMonitor", dup);
                console.log("deleted duplicate monitor", name, dup, JSON.stringify(r));
            }
        }
        pushed.monitors = null;
        for (let i = 0; i < 20 && !pushed.monitors; i++) await sleep(500);
    }
    if (Array.isArray(pushed.notifications)) {
        const byName = {};
        for (const n of pushed.notifications) { (byName[n.name] = byName[n.name] || []).push(n.id); }
        for (const [name, ids] of Object.entries(byName)) {
            ids.sort((a, b) => a - b);
            for (const dup of ids.slice(1)) {
                const r = await emit(socket, "deleteNotification", dup);
                console.log("deleted duplicate notification", name, dup, JSON.stringify(r));
            }
        }
    }

    // Notification (ntfy)
    const notifList = pushed.notifications;
    let notifId = null;
    if (Array.isArray(notifList)) {
        const found = notifList.find(n => n.name === process.env.NTFY_NAME);
        if (found) notifId = found.id;
    }
    if (!notifId) {
        const notif = {
            name: process.env.NTFY_NAME, type: "ntfy", isDefault: false, applyExisting: false,
            ntfyserverurl: process.env.NTFY_URL, ntfytopic: process.env.NTFY_TOPIC,
            ntfyPriority: 4, ntfyAuthenticationMethod: "none", ntfyIcon: "",
        };
        const r = await emit(socket, "addNotification", notif, null);
        if (!r || !r.ok) throw new Error("addNotification failed: " + JSON.stringify(r));
        notifId = r.id;
        console.log("notification added id", notifId);
        const test = await emit(socket, "testNotification", notif).catch(e => ({ ok: false, msg: String(e) }));
        console.log("notification test:", JSON.stringify(test));
    } else {
        console.log("notification exists id", notifId);
    }

    // Monitors
    const existing = pushed.monitors || {};
    const existingNames = new Set(Object.values(existing || {}).map(m => m.name));
    let added = 0, skipped = 0;
    const addedIds = [];
    for (const m of monitors) {
        if (existingNames.has(m.name)) { skipped++; const em = Object.values(existing).find(x => x.name === m.name); if (em) addedIds.push(em.id); continue; }
        const mon = { ...defaults, ...m, notificationIDList: { [notifId]: true } };
        if (!mon.url && mon.type !== "http" && mon.type !== "keyword") delete mon.url;
        const r = await emit(socket, "add", mon);
        if (!r || !r.ok) { console.log("ADD FAILED", m.name, JSON.stringify(r)); continue; }
        added++; addedIds.push(r.monitorID);
        console.log("added", m.name, "id", r.monitorID);
    }
    console.log(`monitors: added=${added} skipped(existing)=${skipped} total=${monitors.length}`);

    // Status page (best effort)
    if (process.env.STATUS_SLUG && addedIds.length) {
        try {
            const existingPage = await emit(socket, "getStatusPage", process.env.STATUS_SLUG).catch(() => null);
            if (!existingPage || !existingPage.ok) {
                const sp = await emit(socket, "addStatusPage", process.env.STATUS_TITLE, process.env.STATUS_SLUG);
                console.log("addStatusPage:", JSON.stringify(sp));
            }
            const allIds = [...new Set(addedIds)].sort((a, b) => a - b);
            const config = {
                slug: process.env.STATUS_SLUG, title: process.env.STATUS_TITLE,
                description: process.env.STATUS_TITLE, theme: "auto",
                showTags: false, domainNameList: [], googleAnalyticsId: null,
                customCSS: "", footerText: null, showPoweredBy: true, showCertificateExpiry: false,
            };
            const groups = [{ name: "Monitors", monitorList: allIds.map(id => ({ id })) }];
            const save = await emit(socket, "saveStatusPage", process.env.STATUS_SLUG, config, "/icon.svg", groups);
            console.log("saveStatusPage:", JSON.stringify(save).slice(0, 300));
        } catch (e) { console.log("status page failed (non-fatal):", String(e)); }
    }

    socket.close();
    process.exit(0);
})().catch(e => { console.error("FATAL", e.message || e); process.exit(1); });
