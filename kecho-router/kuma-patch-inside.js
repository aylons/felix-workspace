// Patch inside-Kuma monitors after live diagnosis (runs inside the kuma container)
const { io } = require("/app/node_modules/socket.io-client");
const fs = require("fs");
function emit(socket, ...args) {
    return new Promise((resolve, reject) => {
        const t = setTimeout(() => reject(new Error("timeout: " + args[0])), 20000);
        socket.emit(...args, (res) => { clearTimeout(t); resolve(res); });
    });
}
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
(async () => {
    const socket = io("http://127.0.0.1:3001", { transports: ["websocket", "polling"] });
    let list = null;
    socket.on("monitorList", (l) => { list = l; });
    await new Promise((res, rej) => { socket.on("connect", res); socket.on("connect_error", rej); });
    const creds = JSON.parse(fs.readFileSync("/app/data/.felix-admin.json", "utf8"));
    const login = await emit(socket, "login", { username: creds.username, password: creds.password, token: "" });
    if (!login.ok) throw new Error("login failed");
    for (let i = 0; i < 20 && !list; i++) await sleep(500);
    const byName = {};
    for (const m of Object.values(list)) byName[m.name] = m;

    const patches = [
        { name: "DNS via kecho", changes: { dns_resolve_server: "172.16.68.1" } },
        { name: "Home Assistant", changes: { url: "http://100.90.175.98:8123/", name: "Home Assistant (via tailnet)" } },
        { name: "bruno-vps tailnet ping", changes: { hostname: "100.114.116.23", name: "kecho tailnet IP" } },
    ];
    for (const p of patches) {
        const m = byName[p.name];
        if (!m) { console.log("NOT FOUND", p.name); continue; }
        Object.assign(m, p.changes);
        m.accepted_statuscodes_json = JSON.stringify(m.accepted_statuscodes || ["200-299"]);
        const r = await emit(socket, "editMonitor", m);
        console.log("patched", p.name, "->", JSON.stringify(p.changes), JSON.stringify(r));
    }
    socket.close();
    process.exit(0);
})().catch(e => { console.error("FATAL", e.message || e); process.exit(1); });
