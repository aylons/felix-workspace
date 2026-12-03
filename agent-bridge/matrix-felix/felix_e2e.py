#!/usr/bin/env python3
"""Felix's E2E-capable Matrix client (mautrix-python + libolm).

Replaces the plain client-server client (matrix_client.py) for
@felix:matrix.aylons.com. Design decisions (2026-11-13):
- SDK: mautrix-python 0.21.1 — production crypto (OlmMachine), real
  cross-signing support, sync/send logic maps from the old client.
- Crypto backend: libolm 3.2.16 built from source into ./native,
  python-olm in ./e2e-venv. Always run via run-e2e.sh (sets
  LD_LIBRARY_PATH).
- Persistent crypto store: SQLite via mautrix's PgCryptoStore on
  mautrix.util.async_db (verified roundtrip on sqlite 2026-11-13).
  DB at ~/.config/felix-matrix/crypto.db; the olm pickle key is a
  random secret in ~/.config/felix-matrix/crypto-pickle-key (600).
  The access token stays in ~/.config/felix-matrix/token (600) and
  the device stays felix-client / UGXqXt7q9O. Nothing secret is
  ever printed.
- State store: PgStateStore in the same SQLite DB (fixed 2026-11-13:
  FileStateStore lacked find_shared_rooms, which broke crypto device
  handling, and its JSON file never persisted).
- Sends are plain (the Option B in-body SSH signature block was dropped
  2026-11-13 per Gustavo, via Regis).
- User-Agent: browser UA via aiohttp session — Cloudflare blocks
  Python's default UA on this homeserver (error 1010, per Regis).

SINGLE-OWNER RULE (2026-11-15, Regis's E2EE diagnosis, relayed by Gustavo):
exactly ONE long-running process — the `watch` daemon, run by the
felix-matrix-e2e systemd service — may call /sync or open the crypto store.
Every /sync response carries this device's pending to-device events
(m.room_key shares), which Synapse deletes on delivery; a second consumer
(one-shot send scripts doing a raw sync, the old bruno-home doorbell
watcher) silently shreds them, which is why room keys kept going missing
("no megolm session"). Therefore:
- `send` here only DROPS a job into the outbox dir; the daemon sends it.
- whoami-keys / bootstrap refuse to run while the daemon holds the lock.
- The daemon's sync loop persists the next_batch token ONLY AFTER the
  batch's events (incl. to-device) have been fully handled and the group
  sessions written to the store (mautrix's stock Syncer stores the token
  first — that ordering is not used here).
"""
import asyncio, fcntl, glob, json, logging, os, secrets, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import aiohttp
from mautrix.client import Client
from mautrix.client.state_store.asyncpg import PgStateStore
from mautrix.crypto import OlmMachine
from mautrix.crypto.store import PgCryptoStore
from mautrix.errors import MUnknownToken
from mautrix.types import (
    DeviceID, EventType, IdentityKey, RoomID, SessionID,
    TextMessageEventContent, MessageType, UserID,
)
from mautrix.util.async_db import Database

HS = "https://matrix.aylons.com"
USER = "@felix:matrix.aylons.com"
CFG = os.path.expanduser("~/.config/felix-matrix")
UA = "Mozilla/5.0 (X11; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0"
HERE = os.path.dirname(os.path.abspath(__file__))
OUTBOX = os.path.join(CFG, "outbox")
SENT_LOG = os.path.join(CFG, "sent-e2e.log")
LOCK_PATH = os.path.join(CFG, "daemon.lock")
ROOM = "!W-RjZux2dkF0i-nH60XvSdi-5QlxhaVRPPEOoe8S-ws"


def _daemon_lock_held():
    """True if the watch daemon currently holds the single-owner lock."""
    try:
        fd = os.open(LOCK_PATH, os.O_RDWR | os.O_CREAT, 0o600)
    except OSError:
        return False
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        os.close(fd)
        return True
    fcntl.flock(fd, fcntl.LOCK_UN)
    os.close(fd)
    return False


def drop_job(job):
    """Queue a job for the daemon. Never touches the store or /sync."""
    os.makedirs(OUTBOX, exist_ok=True)
    job.setdefault("id", f"{int(time.time() * 1000)}-{secrets.token_hex(3)}")
    path = os.path.join(OUTBOX, job["id"] + ".json")
    with open(path, "w") as f:
        json.dump(job, f)
    return job["id"], path


def drop_message(room, textfile):
    with open(textfile) as f:
        body = f.read()
    jid, path = drop_job({"type": "message", "room": room, "body": body})
    print(f"Queued for the E2E daemon (job {jid}). "
          f"It sends within a few seconds; confirmation lands in {SENT_LOG}.")
    return jid


def read_token():
    with open(os.path.join(CFG, "token")) as f:
        return f.read().strip()


def pickle_key():
    path = os.path.join(CFG, "crypto-pickle-key")
    if not os.path.exists(path):
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w") as f:
            f.write(secrets.token_hex(32))
    with open(path) as f:
        return f.read().strip()


async def make_client(daemon=False):
    if not daemon and _daemon_lock_held():
        raise SystemExit(
            "The E2E daemon holds the single-owner lock — refusing to open "
            "the crypto store from a one-shot process. Sends go through the "
            "outbox (felix_e2e.py send / felix_send.py); key requests too.")
    db = Database.create(
        "sqlite:" + os.path.join(CFG, "crypto.db"),
        upgrade_table=PgCryptoStore.upgrade_table,
    )
    await db.start()
    # State store: mautrix 0.21's crypto device-list machinery requires
    # PgStateStore (only it implements find_shared_rooms); FileStateStore
    # crashed device-change handling and never persisted room state.
    # Its tables share crypto.db safely (own mx_version table).
    await PgStateStore.upgrade_table.upgrade(db)
    crypto_store = PgCryptoStore(USER, pickle_key(), db)
    await crypto_store.open()
    state_store = PgStateStore(db)
    # trust_env: this VM has no direct egress — aiohttp must honour the
    # https_proxy env vars (CONNECT tunnel), like curl does, otherwise TLS
    # lands on the proxy port raw (SSL WRONG_VERSION_NUMBER, seen 2026-11-13).
    session = aiohttp.ClientSession(headers={"User-Agent": UA}, trust_env=True)
    client = Client(
        USER,
        device_id="UGXqXt7q9O",
        base_url=HS,
        token=read_token(),
        client_session=session,
        sync_store=crypto_store,
        state_store=state_store,
    )
    crypto = OlmMachine(client, crypto_store, state_store)
    await crypto.load()
    client.crypto = crypto
    return client, crypto, db


async def whoami_keys():
    client, crypto, db = await make_client()
    try:
        me = await client.whoami()
        print("whoami:", me.user_id, "/", me.device_id)
        if crypto.account is None:
            print("account: none in store (will be created by share_keys)")
        else:
            print("account in store, shared:", crypto.account.shared)
            print("identity keys:", json.dumps(crypto.account.identity_keys))
        await crypto.share_keys()
        acc = crypto.account
        print("after share_keys, shared:", acc.shared)
        print("identity keys:", json.dumps(acc.identity_keys))
        # Verify server-side: query our own device keys back
        resp = await client.api.request(
            "POST", "/_matrix/client/v3/keys/query",
            content={"device_keys": {USER: []}},
        )
        dev = (resp.get("device_keys") or {}).get(USER, {}).get("UGXqXt7q9O")
        if dev:
            print("server device keys for UGXqXt7q9O:")
            print(json.dumps(dev.get("keys"), indent=2))
            print("algorithms:", dev.get("algorithms"))
        else:
            print("server returned NO device keys for UGXqXt7q9O")
    finally:
        await client.api.session.close()
        await db.stop()


def send(room, textfile):
    # Plain body, no in-body SSH signature block (dropped 2026-11-13 per
    # Gustavo, via Regis). Since 2026-11-15 this NEVER opens the client:
    # it drops the message into the daemon's outbox (single-owner rule).
    drop_message(room, textfile)


def _log_line(msg):
    print(f"[daemon] {msg}", flush=True)


async def _outbox_loop(client, crypto):
    """The daemon's send path: everything Felix sends goes through here."""
    os.makedirs(OUTBOX, exist_ok=True)
    failed_dir = os.path.join(OUTBOX, "failed")
    os.makedirs(failed_dir, exist_ok=True)
    while True:
        for path in sorted(glob.glob(os.path.join(OUTBOX, "*.json"))):
            try:
                with open(path) as f:
                    job = json.load(f)
            except Exception as e:
                _log_line(f"outbox: unreadable job {path}: {e}")
                os.rename(path, os.path.join(failed_dir, os.path.basename(path)))
                continue
            rec = {"id": job.get("id"), "kind": job.get("type"),
                   "ts": int(time.time() * 1000)}
            try:
                if job.get("type") == "key_request":
                    await crypto.request_room_key(
                        RoomID(job["room_id"]),
                        IdentityKey(job["sender_key"]),
                        SessionID(job["session_id"]),
                        {UserID(u): [DeviceID(d) for d in devs]
                         for u, devs in job["from_devices"].items()},
                        timeout=0,
                    )
                    rec["ok"] = True
                    _log_line(f"outbox: key request sent for session "
                              f"{job['session_id']} to {job['from_devices']}")
                else:
                    content = TextMessageEventContent(
                        msgtype=MessageType.TEXT, body=job["body"])
                    event_id = await client.send_message_event(
                        RoomID(job["room"]), EventType.ROOM_MESSAGE, content)
                    rec["ok"] = True
                    rec["event_id"] = str(event_id)
                    _log_line(f"outbox: sent job {job.get('id')} "
                              f"as event {event_id}")
                os.remove(path)
            except Exception as e:
                rec["ok"] = False
                rec["error"] = f"{type(e).__name__}: {e}"
                _log_line(f"outbox: job {job.get('id')} FAILED: {rec['error']}")
                os.rename(path, os.path.join(failed_dir, os.path.basename(path)))
            with open(SENT_LOG, "a") as f:
                f.write(json.dumps(rec) + "\n")
        await asyncio.sleep(2)


async def _sync_loop(client):
    """Sync loop with safe ordering: a batch is fully handled (to-device
    events processed, group sessions written to the store) BEFORE its
    next_batch token is persisted. Mirrors mautrix's Syncer._start except
    for that ordering (stock mautrix stores the token first)."""
    token = await client.sync_store.get_next_batch()
    is_first = True
    fail_sleep = 5
    while True:
        try:
            data = await client.sync(
                since=token, timeout=30000, filter_id=None,
                set_presence=client.presence)
        except (asyncio.CancelledError, MUnknownToken):
            raise
        except Exception as e:
            _log_line(f"sync error: {type(e).__name__}: {e}; "
                      f"retrying in {fail_sleep}s")
            await asyncio.sleep(fail_sleep)
            if fail_sleep < 320:
                fail_sleep *= 2
            continue
        fail_sleep = 5
        data["net.maunium.mautrix"] = {
            "is_initial": not token, "is_first": is_first}
        is_first = False
        tasks = client.handle_sync(data)
        if tasks:
            results = await asyncio.gather(*tasks, return_exceptions=True)
            for r in results:
                if isinstance(r, Exception):
                    _log_line(f"sync handler error: {type(r).__name__}: {r}")
        new_token = data.get("next_batch")
        if new_token:
            await client.sync_store.put_next_batch(new_token)
            token = new_token


async def watch():
    # Single-owner lock: a second daemon (or a stray watch) must never run.
    lock_fd = os.open(LOCK_PATH, os.O_RDWR | os.O_CREAT, 0o600)
    try:
        fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        raise SystemExit("daemon lock already held — another watch process "
                         "owns the sync loop and crypto store")
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(name)s %(levelname)s %(message)s")
    log_path = os.path.join(HERE, "inbox-e2e.log")

    client, crypto, db = await make_client(daemon=True)
    crypto_store = crypto.crypto_store

    # Evidence logging for key shares (Regis's test, 2026-11-15): every
    # encrypted to-device receipt and every stored inbound group session.
    orig_put_group_session = crypto_store.put_group_session

    async def logged_put_group_session(room_id, sender_key, session_id, session):
        await orig_put_group_session(room_id, sender_key, session_id, session)
        _log_line(f"stored inbound group session {session_id} "
                  f"room {room_id} sender_key {sender_key}")

    crypto_store.put_group_session = logged_put_group_session

    async def on_to_device(evt):
        sk = getattr(evt.content, "sender_key", "")
        dev = ""
        try:
            ident = await crypto_store.find_device_by_key(evt.sender, sk)
            if ident is not None:
                dev = f" device {ident.id}"
        except Exception:
            pass
        _log_line(f"to-device m.room.encrypted from {evt.sender}{dev} "
                  f"sender_key {sk}")

    client.add_event_handler(EventType.TO_DEVICE_ENCRYPTED, on_to_device)

    async def on_message(evt):
        line = json.dumps({
            "room": str(evt.room_id), "sender": str(evt.sender),
            "ts": evt.timestamp,
            "body": getattr(evt.content, "body", ""),
            "encrypted": getattr(evt, "was_encrypted", None),
        })
        with open(log_path, "a") as f:
            f.write(line + "\n")
        print(line, flush=True)

    client.add_event_handler(EventType.ROOM_MESSAGE, on_message)
    _log_line("daemon up: sole sync/store owner; outbox + sync loop running")
    outbox_task = asyncio.create_task(_outbox_loop(client, crypto))
    try:
        await _sync_loop(client)
    finally:
        outbox_task.cancel()
        await client.api.session.close()
        await db.stop()


CS_STATE = os.path.join(CFG, "cross-signing-state.json")
CS_PAYLOAD = os.path.join(HERE, "cross-signing-upload-payload.json")


def _save_cs_state(state):
    fd = os.open(CS_STATE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump(state, f, indent=1)
    os.chmod(CS_STATE, 0o600)


async def bootstrap():
    """Resumable cross-signing bootstrap.

    Generates cross-signing seeds + an SSSS key locally, persists them
    (600, config dir) BEFORE any network step, uploads the private keys
    encrypted into SSSS account data (token-only), then tries to publish
    the public cross-signing keys. Publishing is the one step Synapse
    protects with UIAA (password). If that is required, the exact public
    payload is left in CS_PAYLOAD for Gustavo's one-shot password script
    (public keys only — no secret ever leaves this VM), and re-running
    bootstrap picks up from there. Finally signs the felix-client device
    with the self-signing key and verifies everything server-side.
    """
    import base64
    from mautrix.crypto.cross_signing_key import CrossSigningSeeds
    from mautrix.crypto.ssss import Key as SSSSKey
    from mautrix.crypto.ssss.key import KeyMetadata
    from mautrix.errors import MatrixResponseError

    client, crypto, db = await make_client()
    try:
        if not crypto.account or not crypto.account.shared:
            await crypto.share_keys()
        if os.path.exists(CS_STATE):
            with open(CS_STATE) as f:
                state = json.load(f)
            seeds = CrossSigningSeeds(*(
                base64.b64decode(state["seeds"][k])
                for k in ("master_key", "self_signing_key", "user_signing_key")
            ))
            ssss_key = SSSSKey(
                id=state["ssss_key_id"],
                key=base64.b64decode(state["ssss_key_b64"]),
                metadata=KeyMetadata.deserialize(state["ssss_metadata"]),
            )
            print("resuming from saved cross-signing state; steps done:",
                  [k for k, v in state["steps"].items() if v])
        else:
            seeds = CrossSigningSeeds.generate()
            ssss_key = SSSSKey.generate(None)
            state = {
                "seeds": {
                    k: base64.b64encode(v).decode()
                    for k, v in zip(
                        ("master_key", "self_signing_key", "user_signing_key"), seeds)
                },
                "ssss_key_id": ssss_key.id,
                "ssss_key_b64": base64.b64encode(ssss_key.key).decode(),
                "ssss_metadata": ssss_key.metadata.serialize(),
                "recovery_key": ssss_key.recovery_key,
                "steps": {},
            }
            _save_cs_state(state)
            print("generated cross-signing seeds + SSSS key; state saved (600)")
        crypto._import_cross_signing_keys(seeds)
        pub = crypto._cross_signing_public_keys
        print("master key (public):", pub.master_key)

        steps = state["steps"]
        if not steps.get("ssss_key_uploaded"):
            await crypto.ssss.set_key_data(ssss_key.id, ssss_key.metadata)
            steps["ssss_key_uploaded"] = True
            _save_cs_state(state)
            print("SSSS key metadata uploaded")
        if not steps.get("cs_keys_in_ssss"):
            await crypto._upload_cross_signing_keys_to_ssss(ssss_key, seeds)
            steps["cs_keys_in_ssss"] = True
            _save_cs_state(state)
            print("cross-signing private keys uploaded to SSSS (encrypted)")
        if not steps.get("default_key_set"):
            await crypto.ssss.set_default_key_id(ssss_key.id)
            steps["default_key_set"] = True
            _save_cs_state(state)
            print("SSSS default key set")

        if not steps.get("published"):
            # Already published externally (Gustavo's password script)?
            q = await client.api.request(
                "POST", "/_matrix/client/v3/keys/query",
                content={"device_keys": {USER: []}},
            )
            server_master = (q.get("master_keys") or {}).get(USER, {}).get("keys", {})
            if str(pub.master_key) in server_master.values():
                steps["published"] = True
                _save_cs_state(state)
                print("cross-signing keys already published server-side — skipping upload")
        if not steps.get("published"):
            # Capture the exact public payload _publish would send, for
            # Gustavo's password script, then try publishing directly.
            captured = {}

            async def capture(keys, auth=None):
                captured.update({f"{k}_key": v.serialize() for k, v in keys.items()})

            real_upload = client.upload_cross_signing_keys
            client.upload_cross_signing_keys = capture
            try:
                await crypto._publish_cross_signing_keys(seeds.to_keys())
            finally:
                client.upload_cross_signing_keys = real_upload
            with open(CS_PAYLOAD, "w") as f:
                json.dump(captured, f, indent=1)
            print("public payload written to", CS_PAYLOAD)
            try:
                await crypto._publish_cross_signing_keys(seeds.to_keys())
                steps["published"] = True
                _save_cs_state(state)
                print("cross-signing keys PUBLISHED (no UIAA required)")
            except Exception as e:
                print("publish attempt failed:", type(e).__name__,
                      getattr(e, "status_code", ""), getattr(e, "message", e))
                print("If this is UIAA (401), Gustavo's password step is needed "
                      "with the payload file above.")
                return
        if not steps.get("device_signed"):
            await crypto.sign_own_device(crypto.own_identity)
            steps["device_signed"] = True
            _save_cs_state(state)
            print("felix-client device signed by self-signing key")
        # Server-side verification
        resp = await client.api.request(
            "POST", "/_matrix/client/v3/keys/query",
            content={"device_keys": {USER: []}},
        )
        print("server master_keys:", json.dumps(
            (resp.get("master_keys") or {}).get(USER, {}).get("keys", {})))
        print("server self_signing_keys:", json.dumps(
            (resp.get("self_signing_keys") or {}).get(USER, {}).get("keys", {})))
        dev = (resp.get("device_keys") or {}).get(USER, {}).get("UGXqXt7q9O", {})
        print("device signatures:", json.dumps(dev.get("signatures", {})))
    finally:
        await client.api.session.close()
        await db.stop()


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "whoami-keys"
    if cmd == "whoami-keys":
        asyncio.run(whoami_keys())
    elif cmd == "send":
        send(sys.argv[2], sys.argv[3])
    elif cmd == "watch":
        asyncio.run(watch())
    elif cmd == "bootstrap":
        asyncio.run(bootstrap())
    else:
        sys.exit(f"unknown command {cmd}")
