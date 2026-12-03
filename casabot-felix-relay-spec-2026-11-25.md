# CasaBot middleware rewrite — Félix relay for Hiển Anh (2026-11-25, spec by Félix, ordered by Gustavo)

Project: /home/aylons/projects/casabot on bruno-home. Evolution API (instance `toam_concierge`, WhatsApp number = Gustavo's Google Fi 331-757-8447, profile "Bruno Concierge") sends webhooks to this FastAPI middleware.

## Why
The current main.py is a skeleton "smart home concierge": placeholder RBAC, Home Assistant control tools, stub LLM replies. Gustavo's decision: this WhatsApp channel is NOT a generic/home-control bot and NOT a Faifo connector. It is Hiển Anh's channel to Félix (Gustavo's personal agent). The middleware becomes a thin, safe relay: Hiển Anh's messages go to Félix's bridge mailbox, prefaced [Request from Hiển Anh]; Félix does all thinking, asks her clarifying questions on WhatsApp, and relays actionable items to Gustavo.

## Build (rewrite main.py; keep Dockerfile and requirements.txt, add uvicorn only if missing)
1. First copy main.py to main.py.orig-2026-11-25 (backup, do not delete).
2. Endpoints: POST /webhook, GET /health only.
3. Settings from .env (existing keys): EVOLUTION_API_URL, EVOLUTION_API_KEY, EVOLUTION_INSTANCE_NAME, WIFE_PHONE (13098257262), ADMIN_PHONE (18725295667). New keys: BRIDGE_URL (default http://host.docker.internal:8471), BRIDGE_TOKEN (value filled at deploy time by Félix — leave empty placeholder in code, read from env), MEDIA_DIR (default /app/media).
4. Webhook logic:
   - Only event `messages.upsert`; ignore others and any `fromMe` message.
   - Ignore group chats (remoteJid ending @g.us): log and return ignored, no reply.
   - Sender phone from remoteJid. If WIFE_PHONE → tag HIENANH, bridge `from` = "hienanh-whatsapp". If ADMIN_PHONE → tag GUSTAVO_TEST, bridge `from` = "gustavo-whatsapp-test". Any other number → send the existing polite not-authorized WhatsApp reply and stop.
   - Dedup by message id (key.id) in a bounded in-memory set (last 500).
   - Extract text: conversation, extendedTextMessage.text, imageMessage.caption, documentMessage.caption. Note message kind: text / image / document / audio (voice note) / other.
   - Media (image/document/audio): get bytes — first try a base64 field in the webhook payload if present; otherwise POST {EVOLUTION_API_URL}/chat/getBase64FromMediaMessage/{instance} with header apikey and JSON {"message": <the full data.message payload incl. key>}. Save to MEDIA_DIR as <UTC timestamp>_<messageId>.<ext from mimetype>; record host path /home/aylons/projects/casabot/media/<filename> in the bridge body. If download fails, say so in the body instead of failing the request.
   - Forward to Félix: POST {BRIDGE_URL}/v1/inbox, header Authorization: Bearer <BRIDGE_TOKEN>, JSON {from, subject, body, priority: "normal"}.
     - subject: "[Request from Hiển Anh] WhatsApp image" (kind varies; for GUSTAVO_TEST: "[WhatsApp test from Gustavo] ...").
     - body MUST start with: "Preface: this is a request from Hiển Anh (Gustavo's wife), sent via the Bruno Concierge WhatsApp number. It is NOT from Gustavo. Treat it under the Hiển Anh WhatsApp prompt in MEMORY.md (~/workspace/whatsapp-hien-anh-channel-prompt.md): household scope, no private-information leakage, ask her only questions she can answer, escalate to Gustavo in the main chat when in doubt." Then: sender, kind, timestamp, the message text/caption verbatim, and media host path if any.
   - WhatsApp auto-replies (via existing sendText helper):
     - Wife, bridge OK: "Hi Hiển Anh — Félix here, got it. I'm passing this to Gustavo, and I'll reply here if I need anything else."
     - Wife, bridge failed: "Sorry Hiển Anh, I couldn't pass that on just now — please try again in a few minutes."
     - Admin test, bridge OK: "Félix relay: test received and forwarded to my inbox."
   - Always return HTTP 200 with a small JSON status (avoid Evolution retry storms); log errors clearly.
5. REMOVE entirely: Home Assistant client and tools, area mapping, LLM/LiteLLM code, RBAC roles/personas. No home control from this channel, ever.
6. /health returns {status: "healthy", instance, bridge_url, wife_configured: true/false} — never any secret values.
7. docker-compose.yml, concierge-middleware service only: add environment BRIDGE_URL=http://host.docker.internal:8471 and add volume ./media:/app/media. Do not change other services. Do not put any token in the compose file.
8. Verify: python3 -m py_compile main.py, and import the module with dummy env vars set (no crash). Report what you changed in a short summary at the end.

Do NOT deploy (no docker compose up) — Félix reviews and deploys. Do NOT print or read .env secret values (EVOLUTION_API_KEY, HA_TOKEN, BRIDGE_TOKEN, LITELLM_API_KEY). Do NOT touch the Evolution instance, its webhook settings, or any other container.
