import pathlib, shutil, time
d = pathlib.Path("/home/aylons/projects/casabot")
ts = time.strftime("%Y%m%d-%H%M%S")
for name in ("main.py", "docker-compose.yml"):
    shutil.copy2(d / name, d / (name + ".bak-whatsapp-doorbell-" + ts))

p = d / "main.py"
s = p.read_text()

old = '    bridge_url: str = "http://host.docker.internal:8471"\n'
assert old in s
s = s.replace(old, old + '    axi_url: str = "http://172.26.0.1:8474"\n', 1)

marker = "# Endpoints: POST /webhook, GET /health"
assert marker in s
func = '''
async def post_whatsapp_doorbell(sender_phone, bridge_from, kind, message_id):
    """Identifiers-only AXI doorbell (felix.whatsapp_doorbell), mirroring
    felix.matrix_doorbell: the woken worker fetches the real message from
    the bridge /v1/inbox itself. No message substance in the doorbell."""
    import json as _json
    payload = {
        "doorbell": "whatsapp",
        "sender": sender_phone,
        "bridge_from": bridge_from,
        "kind": kind,
        "message_id": message_id,
        "synthetic": False,
    }
    body = {
        "caller": "felix",
        "target": "felix",
        "procedure": "felix.whatsapp_doorbell",
        "params": {"query": _json.dumps(payload), "caller": "felix", **payload},
        "priority": "high",
        "ttl_sec": 3600,
    }
    url = settings.axi_url.rstrip("/") + "/v2/axi/submit"
    headers = {"Content-Type": "application/json",
               "Authorization": "Bearer " + settings.bridge_token}
    async with httpx.AsyncClient(timeout=10.0) as client:
        try:
            resp = await client.post(url, headers=headers, json=body)
            if resp.status_code in (200, 201, 202):
                logger.info("WhatsApp doorbell posted for message %s", message_id)
                return True
            logger.error("WhatsApp doorbell failed %d: %s", resp.status_code, resp.text[:200])
            return False
        except Exception as e:
            logger.error("Exception posting WhatsApp doorbell: %s", e)
            return False


'''
# insert func before the Endpoints section comment block start
idx = s.index("# -----------------------------------------------------------------------------\n# Endpoints:")
s = s[:idx] + func.lstrip("\n") + s[idx:]

old2 = "    # WhatsApp Auto-replies\n"
assert old2 in s
call = ("    if bridge_ok:\n"
        "        await post_whatsapp_doorbell(sender_phone=sender_phone, bridge_from=bridge_from, kind=kind, message_id=message_id)\n\n")
s = s.replace(old2, call + old2, 1)
p.write_text(s)
print("main.py patched")

c = d / "docker-compose.yml"
t = c.read_text()
oldt = "      - BRIDGE_URL=http://172.26.0.1:8473\n"
assert oldt in t
t = t.replace(oldt, oldt + "      - AXI_URL=http://172.26.0.1:8474\n", 1)
oldb = "  bridge-fwd:\n"
assert oldb in t
fwd = ("  bridge-axi-fwd:\n"
       "    image: alpine/socat\n"
       "    container_name: casabot_bridge_axi_fwd\n"
       "    restart: unless-stopped\n"
       "    network_mode: host\n"
       "    command: TCP-LISTEN:8474,bind=172.26.0.1,fork,reuseaddr TCP:127.0.0.1:8472\n\n")
t = t.replace(oldb, fwd + oldb, 1)
c.write_text(t)
print("docker-compose.yml patched")
