#!/usr/bin/env python3
"""LiveIt (formerly Journal It!) — first-pass read-only API client.

Built from the public-asset recon in ``recon/RECON.md``:

* Auth is Firebase Authentication. A long-lived Firebase *refresh token*
  (obtained once from a real, logged-in browser session — see CAPTURE.md)
  is exchanged at the Secure Token endpoint for a ~1 h ID token.
* Data lives in Firebase Realtime Database (project
  ``myawesomediary-f0ee7``) under ``/users/<uid>`` and is read with the
  classic RTDB REST interface:
  ``GET https://myawesomediary-f0ee7.firebaseio.com/users/<uid>.json?auth=<id_token>``
* The payload is a polymorphic JSON graph: nodes carry a ``class-name``
  discriminator (the recon also saw the serialised variant ``className_``)
  with values such as ``RDUITaskSingle``, ``RDUIProject`` and
  ``RDUITimelineRecordEntry``. There are no per-entity REST collections.

Scope: read-only, plus ONE verified write command. The POSTs performed
are token exchanges (``securetoken.googleapis.com`` for Firebase, and
LiveIt's own backend ``/api/integration/refresh-token/google`` for
Google), the app's own load-time sync-state read
``POST /getDeviceSyncData`` on LiveIt's backend (``cloud-status``,
proven 2026-11-26 — see SYNC.md), and ``add-task``: a task creation
via ``POST /updateData`` whose request shape was captured from the
app's own genuine write on the wire and verified end-to-end on
2026-11-26 (see SYNC.md, "Write path — verified"). No PUT/PATCH/POST
to the Realtime Database or to Drive is implemented.

Two data routes exist (see recon/RECON.md):

* Firebase RTDB — ``refresh`` / ``status`` / ``dump`` (above).
* Google Drive appData — ``drive-status`` / ``drive-dump``. Gustavo's
  account syncs its media assets to Drive appData; the text bundle
  (``data.json``) is downloaded by ``drive-dump`` when present. As of
  2026-11-26 the appData space held assets only, and the account's text
  data was recovered from the browser-local backup bundle instead.

Stdlib only — no pip installs.

Config (JSON, see CAPTURE.md for how to obtain the values)::

    {
      "firebase_api_key": "...",
      "refresh_token": "...",
      "uid": "...",
      "google_refresh_token": "...",   // for the Drive commands
      "google_access_token": "..."     // cached; refreshed when possible
    }

The ID token is held in memory only. It is never written to disk and never
printed in full (at most its first 8 characters are shown).
"""

from __future__ import annotations

import argparse
import base64
import copy
import gzip
import http.client
import json
import random
import re
import sqlite3
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterator, Optional

# --------------------------------------------------------------------------
# Constants (all from recon/RECON.md — public identifiers, not secrets)
# --------------------------------------------------------------------------

RTDB_BASE = "https://myawesomediary-f0ee7.firebaseio.com"
SECURETOKEN_URL = "https://securetoken.googleapis.com/v1/token"

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_CONFIG = BASE_DIR / "config.local.json"
CAPTURES_DIR = BASE_DIR / "captures"

REQUIRED_FIELDS = ("firebase_api_key", "refresh_token", "uid")

# Keys under which the polymorphic discriminator may appear.
DISCRIMINATOR_KEYS = ("class-name", "className", "class-name_", "className_")

# Field-name candidates, grounded in recon/json-keys.txt.
ID_KEYS = (
    "id", "uid", "entityId", "entryId", "taskId", "habitId", "goalId",
    "projectId", "areaId", "noteId", "trackerId",
)
TITLE_KEYS = (
    "title", "name", "entryTitle", "customTitle", "headerTitle",
    "displayName", "resolvedTitle", "titlePlainText", "briefName",
    "subtaskTitle", "eventName",
)
DATE_KEYS = (
    "date", "dateOnTimeline", "createdAt", "creationDate", "dateCreated",
    "dateStarted", "dateEnded", "startDate", "endDate", "dueDate",
    "earliestDueDate", "nextInstanceDate", "calendarDate", "selectedDate",
    "schedulingDate", "startAt", "start", "end",
)
STAGE_KEYS = ("stage", "state", "taskStage", "status", "goalState", "habitState")

# Entity categories we care about, matched against the class-name value.
# Order matters: more specific patterns are tested first.
CATEGORY_PATTERNS: list[tuple[str, tuple[str, ...]]] = [
    ("journal/timeline", ("TimelineRecord", "TimelineEntry", "JournalEntry")),
    ("tasks", ("RDUITaskSingle", "RDUITaskRepeatable", "RDUITaskInstance",
               "RDUITaskInfo", "RDUITodo")),
    ("projects", ("RDUIProject",)),
    ("areas", ("RDUIArea",)),
    ("goals", ("RDUIGoalSingle", "RDUIGoalRepeatable")),
    ("habits", ("RDUIHabitRecord", "RDUIHabit")),
]

# Fallback: collection key -> category, for graph nodes stored under a
# named collection without (or before) a discriminator is seen.
COLLECTION_KEYS = {
    "entries": "journal/timeline",
    "timelineRecords": "journal/timeline",
    "timeline": "journal/timeline",
    "tasks": "tasks",
    "activeTasks": "tasks",
    "projects": "projects",
    "folders": "projects",      # file-bundle schema: folders are projects
    "areas": "areas",
    "categories": "areas",      # file-bundle schema: categories are areas
    "goals": "goals",
    "activeGoals": "goals",
    "habits": "habits",
    "activeHabits": "habits",
}

CATEGORIES = ("journal/timeline", "tasks", "projects", "areas", "goals", "habits")


# --------------------------------------------------------------------------
# Config
# --------------------------------------------------------------------------

class ConfigError(Exception):
    """Raised when the config file is missing or incomplete."""


def missing_config_message(config_path: Path, missing: list[str],
                           file_exists: bool) -> str:
    lines = []
    if not file_exists:
        lines.append(f"Config file not found: {config_path}")
    else:
        lines.append(f"Config file is incomplete: {config_path}")
    lines.append("")
    lines.append("Missing / empty field(s):")
    for field in missing:
        lines.append(f"  - {field}")
    lines.append("")
    lines.append("How to fill it (full step-by-step in CAPTURE.md, next to this script):")
    lines.append("  1. Sign in at https://app.liveit.me in your browser.")
    lines.append("  2. Open DevTools -> Network, trigger a sync in the app, and")
    lines.append("     export / inspect the requests (a HAR capture works best).")
    lines.append("  3. firebase_api_key: the `key=` query value on any request to")
    lines.append("     securetoken.googleapis.com or identitytoolkit.googleapis.com.")
    lines.append("  4. refresh_token:    the `refresh_token` in the response of the")
    lines.append("     POST to securetoken.googleapis.com/v1/token (or the request")
    lines.append("     body of the following such call).")
    lines.append("  5. uid:              your Firebase user id — the <uid> segment in")
    lines.append("     firebaseio.com request paths (/users/<uid>/...) or `user_id` /")
    lines.append("     `localId` in the auth responses.")
    lines.append("")
    lines.append(f"Create {config_path} as JSON with exactly those three keys, then:")
    lines.append("  chmod 600 " + str(config_path))
    lines.append("Never commit or share that file — the refresh token is a")
    lines.append("long-lived credential for the account.")
    return "\n".join(lines)


def load_config(config_path: Path) -> dict[str, str]:
    """Load and validate the config; raise ConfigError with guidance."""
    if not config_path.is_file():
        raise ConfigError(missing_config_message(
            config_path, list(REQUIRED_FIELDS), file_exists=False))
    try:
        data = json.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ConfigError(
            f"Config file exists but could not be parsed as JSON: {config_path}\n"
            f"  ({exc.__class__.__name__})\n"
            "Fix it so it is a JSON object with the keys: "
            + ", ".join(REQUIRED_FIELDS)
            + "\nSee CAPTURE.md for how to obtain the values."
        ) from exc
    if not isinstance(data, dict):
        raise ConfigError(
            f"Config file must contain a JSON object: {config_path}\n"
            "Expected keys: " + ", ".join(REQUIRED_FIELDS)
            + "\nSee CAPTURE.md for how to obtain the values."
        )
    missing = [f for f in REQUIRED_FIELDS
               if not isinstance(data.get(f), str) or not data.get(f).strip()]
    if missing:
        raise ConfigError(missing_config_message(
            config_path, missing, file_exists=True))
    return {f: data[f].strip() for f in REQUIRED_FIELDS}


# --------------------------------------------------------------------------
# HTTP helpers (stdlib urllib only)
# --------------------------------------------------------------------------

def _redact(text: str) -> str:
    """Scrub credential parameter values out of a URL-bearing string.

    Only real URL query parameters (preceded by '?' or '&') are touched,
    so prose that merely mentions e.g. `key=` is left intact.
    """
    return re.sub(r"([?&](?:auth|key|refresh_token)=)[^&\s\"')]+",
                  r"\1<redacted>", text)


# The managed egress proxy in front of this VM intermittently closes a
# response stream before the body completes (diagnosed 2026-12-03, see
# debug-2026-12-03.md): the same request succeeds from other egress, and
# curl succeeds here, but urllib's one-shot resp.read() hit
# http.client.IncompleteRead roughly half the time, at varying offsets.
# Defence, shared by every helper below: read in chunks, detect a short
# body against Content-Length, ask for gzip (far fewer bytes exposed to
# the flaky path), and retry the whole request with backoff. A truncated
# body whose payload still parses is used as-is.
_READ_ATTEMPTS = 6
_READ_BACKOFF_SECS = (1, 2, 4, 8, 8)


def _read_response_body(resp: Any) -> bytes:
    """Read a whole response body, raising IncompleteRead if it is short.

    ``resp.read(amt)`` returns b"" at premature EOF without raising, so
    completeness is checked against Content-Length here. Gzip bodies are
    decompressed; a truncated gzip stream raises IncompleteRead too.
    """
    chunks = []
    try:
        while True:
            chunk = resp.read(65536)
            if not chunk:
                break
            chunks.append(chunk)
    except http.client.IncompleteRead as exc:
        chunks.append(exc.partial or b"")
    raw = b"".join(chunks)
    length = resp.headers.get("Content-Length")
    if length is not None and len(raw) < int(length):
        raise http.client.IncompleteRead(raw, int(length) - len(raw))
    if resp.headers.get("Content-Encoding") == "gzip" and raw[:2] == b"\x1f\x8b":
        try:
            raw = gzip.decompress(raw)
        except (OSError, EOFError) as exc:
            raise http.client.IncompleteRead(raw, None) from exc
    return raw


def _fetch_bytes(make_req: Any, url: str, timeout: int) -> bytes:
    """One fetch attempt. HTTP errors become RuntimeError, as before;
    transport failures (URLError, IncompleteRead) propagate so the
    caller's retry loop can act on them."""
    req = make_req()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return _read_response_body(resp)
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            detail = exc.read().decode("utf-8", "replace")[:500]
        except Exception:
            pass
        raise RuntimeError(
            f"HTTP {exc.code} from {_redact(url)}\n  {_redact(detail)}"
        ) from exc


def _fetch_json(make_req: Any, url: str, timeout: int) -> Any:
    """Fetch and JSON-parse, retrying truncated bodies with backoff."""
    last_exc: Optional[BaseException] = None
    for attempt in range(_READ_ATTEMPTS):
        if attempt:
            time.sleep(_READ_BACKOFF_SECS[attempt - 1])
        try:
            raw = _fetch_bytes(make_req, url, timeout)
        except http.client.IncompleteRead as exc:
            raw = exc.partial or b""
            last_exc = exc
            if raw[:2] == b"\x1f\x8b":
                # Truncated gzip stream: the partial cannot be parsed,
                # only a fresh attempt helps.
                continue
        except urllib.error.URLError as exc:
            last_exc = exc
            continue
        if not raw:
            return None
        try:
            return json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            last_exc = exc
    if isinstance(last_exc, urllib.error.URLError):
        raise RuntimeError(
            f"Network error contacting {_redact(url)}: {last_exc.reason}"
        ) from last_exc
    if last_exc is not None:
        raise last_exc
    raise RuntimeError(f"No response from {_redact(url)}")


def http_json(method: str, url: str, *, form: Optional[dict[str, str]] = None,
              json_body: Any = None, headers: Optional[dict[str, str]] = None,
              timeout: int = 60) -> Any:
    body = None
    hdrs = {"Accept": "application/json", "Accept-Encoding": "gzip"}
    if form is not None:
        body = urllib.parse.urlencode(form).encode("utf-8")
        hdrs["Content-Type"] = "application/x-www-form-urlencoded"
    if json_body is not None:
        body = json.dumps(json_body).encode("utf-8")
        hdrs["Content-Type"] = "application/json"
    if headers:
        hdrs.update(headers)

    def make_req() -> urllib.request.Request:
        return urllib.request.Request(url, data=body, headers=hdrs,
                                      method=method)

    return _fetch_json(make_req, url, timeout)


def http_post_bytes(url: str, body: bytes, content_type: str,
                    timeout: int = 60) -> Any:
    """POST raw bytes with an explicit Content-Type; parse a JSON reply.

    Used by ``add-task``: the app sends its sync payloads as
    ``application/octet-stream`` even though the bytes are JSON text.
    """
    def make_req() -> urllib.request.Request:
        return urllib.request.Request(
            url, data=body, method="POST",
            headers={"Accept": "application/json",
                     "Accept-Encoding": "gzip",
                     "Content-Type": content_type})

    return _fetch_json(make_req, url, timeout)


def http_bytes(url: str, *, headers: Optional[dict[str, str]] = None,
               timeout: int = 300) -> bytes:
    def make_req() -> urllib.request.Request:
        return urllib.request.Request(url, headers=headers or {},
                                      method="GET")

    last_exc: Optional[BaseException] = None
    for attempt in range(_READ_ATTEMPTS):
        if attempt:
            time.sleep(_READ_BACKOFF_SECS[attempt - 1])
        try:
            return _fetch_bytes(make_req, url, timeout)
        except (urllib.error.URLError, http.client.IncompleteRead) as exc:
            last_exc = exc
    if isinstance(last_exc, urllib.error.URLError):
        raise RuntimeError(
            f"Network error contacting {_redact(url)}: {last_exc.reason}"
        ) from last_exc
    if last_exc is not None:
        raise last_exc
    raise RuntimeError(f"No response from {_redact(url)}")


# --------------------------------------------------------------------------
# Auth: refresh-token exchange (the only POST this client performs)
# --------------------------------------------------------------------------

class Session:
    """Holds a fresh ID token in memory only."""

    def __init__(self, config: dict[str, str]):
        self.config = config
        self.id_token: Optional[str] = None
        self.expires_at: Optional[datetime] = None
        self.uid: str = config["uid"]
        self.refresh_token_rotated = False

    def refresh(self) -> None:
        url = (SECURETOKEN_URL + "?key="
               + urllib.parse.quote(self.config["firebase_api_key"], safe=""))
        result = http_json("POST", url, form={
            "grant_type": "refresh_token",
            "refresh_token": self.config["refresh_token"],
        })
        if not isinstance(result, dict) or not result.get("id_token"):
            raise RuntimeError(
                "Secure Token endpoint did not return an id_token. "
                "The refresh token in the config may be stale — re-capture "
                "it following CAPTURE.md."
            )
        self.id_token = str(result["id_token"])
        # Prefer the JWT's own exp claim; fall back to expires_in.
        exp = _jwt_exp(self.id_token)
        if exp is not None:
            self.expires_at = datetime.fromtimestamp(exp, tz=timezone.utc)
        else:
            try:
                seconds = int(result.get("expires_in", 3600))
            except (TypeError, ValueError):
                seconds = 3600
            self.expires_at = datetime.now(timezone.utc) + timedelta(seconds=seconds)
        if result.get("user_id"):
            self.uid = str(result["user_id"])
        rotated = result.get("refresh_token")
        if rotated and rotated != self.config["refresh_token"]:
            # Noted, but deliberately NOT written to disk: tokens live in
            # memory only in this pass. See the note printed by `refresh`.
            self.refresh_token_rotated = True

    def describe(self) -> str:
        token_preview = (self.id_token or "")[:8]
        expiry = (self.expires_at.astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
                  if self.expires_at else "unknown")
        return (f"id_token: {token_preview}… (truncated, full token never printed)\n"
                f"expires:  {expiry}\n"
                f"uid:      {self.uid}")


def _jwt_exp(token: str) -> Optional[int]:
    """Read the exp claim from a JWT without verifying it (display only)."""
    try:
        parts = token.split(".")
        if len(parts) != 3:
            return None
        payload = parts[1] + "=" * (-len(parts[1]) % 4)
        claims = json.loads(base64.urlsafe_b64decode(payload.encode("ascii")))
        exp = claims.get("exp")
        return int(exp) if exp is not None else None
    except Exception:
        return None


def authed_session(config_path: Path) -> Session:
    session = Session(load_config(config_path))
    session.refresh()
    return session


# --------------------------------------------------------------------------
# Google Drive route (appDataFolder sync)
# --------------------------------------------------------------------------

DRIVE_BASE = "https://www.googleapis.com/drive/v3"
BACKEND_BASE = "https://myawesomediary-f0ee7.appspot.com"
BUNDLE_NAMES = ("data.json", "firebase.json", "bundle.json")


def load_raw_config(config_path: Path) -> dict[str, Any]:
    """Load the config JSON without imposing the Firebase field set."""
    if not config_path.is_file():
        raise ConfigError(missing_config_message(
            config_path, list(REQUIRED_FIELDS), file_exists=False))
    try:
        data = json.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ConfigError(
            f"Config file exists but could not be parsed as JSON: "
            f"{config_path} ({exc.__class__.__name__})") from exc
    if not isinstance(data, dict):
        raise ConfigError(f"Config file must contain a JSON object: {config_path}")
    return data


def save_config_fields(config_path: Path, updates: dict[str, str]) -> None:
    """Merge fields into the config file, preserving the rest; mode 600."""
    data = load_raw_config(config_path)
    data.update(updates)
    config_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    try:
        config_path.chmod(0o600)
    except OSError:
        pass


def _drive_about(access_token: str) -> dict[str, Any]:
    return http_json(
        "GET", f"{DRIVE_BASE}/about?fields=user(displayName,emailAddress),storageQuota",
        headers={"Authorization": f"Bearer {access_token}"})


def google_access_token(config_path: Path) -> str:
    """Return a working Google access token for Drive.

    Order: (1) the cached ``google_access_token`` if Drive accepts it;
    (2) a refresh through LiveIt's backend broker
    (``POST /api/integration/refresh-token/google`` with the Google
    refresh token, authorised with a fresh Firebase ID token — the
    shape constructed in the app bundle). If the broker refuses (it
    answered 401 "Missing uid or auth" in the 2026-11-26 session), the
    reliable renewal is to re-extract ``googleAccountAuthInfo`` from
    the signed-in browser's IndexedDB — the app refreshes it in place
    on every use — and update the config. Tokens are never printed.
    """
    cfg = load_raw_config(config_path)
    cached = cfg.get("google_access_token")
    if isinstance(cached, str) and cached.strip():
        try:
            _drive_about(cached.strip())
            return cached.strip()
        except RuntimeError:
            pass  # fall through to refresh

    refresh_token = cfg.get("google_refresh_token")
    if not isinstance(refresh_token, str) or not refresh_token.strip():
        raise ConfigError(
            "Config has no usable google_access_token and no "
            "google_refresh_token to renew it with.\n"
            "Re-extract `googleAccountAuthInfo` from the signed-in "
            "app's IndexedDB (database `preference_files`) and store "
            "its refreshToken / access_token in the config as "
            "google_refresh_token / google_access_token.")

    headers: dict[str, str] = {}
    try:  # best effort: authorise the broker call with a Firebase token
        session = Session(load_config(config_path))
        session.refresh()
        if session.id_token:
            headers["Authorization"] = f"Bearer {session.id_token}"
    except Exception:
        pass
    result = http_json(
        "POST", f"{BACKEND_BASE}/api/integration/refresh-token/google",
        json_body={"refresh_token": refresh_token.strip(),
                   "uid": cfg.get("uid", "")},
        headers=headers)
    if not isinstance(result, dict) or not result.get("access_token"):
        raise RuntimeError(
            "LiveIt backend refresh did not return an access_token. "
            "Re-extract `googleAccountAuthInfo` from the signed-in "
            "browser's IndexedDB and update the config instead.")
    updates = {"google_access_token": str(result["access_token"])}
    rotated = result.get("refresh_token")
    if rotated and rotated != refresh_token:
        updates["google_refresh_token"] = str(rotated)
    save_config_fields(config_path, updates)
    return str(result["access_token"])


def drive_list_appdata(access_token: str) -> list[dict[str, Any]]:
    """Full paginated inventory of the appDataFolder space."""
    files: list[dict[str, Any]] = []
    page: Optional[str] = None
    while True:
        params: dict[str, str] = {
            "spaces": "appDataFolder",
            "pageSize": "1000",
            "fields": "nextPageToken,files(id,name,mimeType,size,"
                      "modifiedTime,parents,trashed)",
        }
        if page:
            params["pageToken"] = page
        data = http_json("GET", f"{DRIVE_BASE}/files?"
                         + urllib.parse.urlencode(params),
                         headers={"Authorization": f"Bearer {access_token}"})
        if isinstance(data, dict):
            files.extend(data.get("files") or [])
            page = data.get("nextPageToken")
        else:
            page = None
        if not page:
            return files


def drive_download(access_token: str, file_id: str) -> bytes:
    return http_bytes(
        f"{DRIVE_BASE}/files/{urllib.parse.quote(file_id, safe='')}?alt=media",
        headers={"Authorization": f"Bearer {access_token}"})


# --------------------------------------------------------------------------
# Graph summarisation (shared by `dump` and offline `list`)
# --------------------------------------------------------------------------

def discriminator(node: dict) -> Optional[str]:
    for key in DISCRIMINATOR_KEYS:
        value = node.get(key)
        if isinstance(value, str) and value:
            return value
    return None


def category_for(class_name: Optional[str]) -> Optional[str]:
    if not class_name:
        return None
    for category, patterns in CATEGORY_PATTERNS:
        if any(p in class_name for p in patterns):
            return category
    return None


def _short(value: Any, limit: int = 80) -> str:
    if isinstance(value, (dict, list)):
        inner = value.get("class-name") or value.get("className") \
            or value.get("className_") if isinstance(value, dict) else None
        text = str(inner) if inner else json.dumps(value, ensure_ascii=False)
    else:
        text = str(value)
    text = " ".join(text.split())
    return text if len(text) <= limit else text[: limit - 1] + "…"


def first_present(node: dict, keys: tuple[str, ...]) -> Optional[Any]:
    for key in keys:
        value = node.get(key)
        if value is not None and value != "":
            return value
    return None


def walk(node: Any, parent_key: Optional[str] = None,
         node_key: Optional[str] = None) -> Iterator[tuple[dict, Optional[str], Optional[str]]]:
    """Yield (dict_node, parent_key, node_key) for every dict in the graph."""
    if isinstance(node, dict):
        yield node, parent_key, node_key
        for key, value in node.items():
            yield from walk(value, parent_key=key, node_key=key)
    elif isinstance(node, list):
        for item in node:
            yield from walk(item, parent_key=parent_key, node_key=node_key)


def summarise(data: Any) -> dict[str, Any]:
    class_counts: Counter[str] = Counter()
    entities: dict[str, list[dict[str, Any]]] = {c: [] for c in CATEGORIES}
    seen: set[tuple[str, str]] = set()

    for node, parent_key, node_key in walk(data):
        class_name = discriminator(node)
        if class_name:
            class_counts[class_name] += 1

        category = category_for(class_name)
        if category is None and parent_key in COLLECTION_KEYS:
            # A bare entity stored directly under a named collection.
            if any(k in node for k in TITLE_KEYS + DATE_KEYS) or class_name:
                category = COLLECTION_KEYS[parent_key]
        if category is None:
            continue

        entity_id = first_present(node, ID_KEYS)
        if entity_id is None and node_key and parent_key in COLLECTION_KEYS:
            entity_id = node_key  # RTDB child key is the entity id
        title = first_present(node, TITLE_KEYS)
        dedup_key = (category, str(entity_id) if entity_id is not None
                     else f"{title}|{id(node)}")
        if dedup_key in seen:
            continue
        seen.add(dedup_key)

        entry: dict[str, Any] = {"id": entity_id, "title": title,
                                 "class-name": class_name}
        stage = first_present(node, STAGE_KEYS)
        if stage is not None:
            entry["stage"] = _short(stage, 60)
        elif class_name and "Stage" in class_name:
            entry["stage"] = class_name
        dates = {}
        for key in DATE_KEYS:
            if node.get(key) is not None and node.get(key) != "":
                dates[key] = _short(node[key], 40)
        if dates:
            entry["dates"] = dates
        entities[category].append(entry)

    return {"class_counts": class_counts, "entities": entities}


def print_summary(summary: dict[str, Any]) -> None:
    class_counts: Counter = summary["class_counts"]
    entities: dict[str, list[dict[str, Any]]] = summary["entities"]

    print("Nodes by class-name discriminator:")
    if class_counts:
        for name, count in class_counts.most_common():
            print(f"  {count:>6}  {name}")
    else:
        print("  (none found — payload has no class-name discriminators;")
        print("   it may be end-to-end encrypted ciphertext, or use a")
        print("   different bundle layout. See RECON.md §6.)")
    print(f"  total discriminated nodes: {sum(class_counts.values())}")
    print()

    headings = {
        "journal/timeline": "Journal entries / timeline records",
        "tasks": "Tasks",
        "projects": "Projects",
        "areas": "Areas",
        "goals": "Goals",
        "habits": "Habits",
    }
    for category in CATEGORIES:
        items = entities[category]
        print(f"{headings[category]}: {len(items)}")
        for item in items:
            parts = [f"  - id={item['id'] if item['id'] is not None else '?'}"]
            if item.get("title"):
                parts.append(f"title={_short(item['title'], 70)!r}")
            elif item.get("class-name"):
                parts.append(f"({item['class-name']})")
            if item.get("stage"):
                parts.append(f"stage={item['stage']}")
            if item.get("dates"):
                rendered = ", ".join(f"{k}={v}" for k, v in item["dates"].items())
                parts.append(f"dates: {rendered}")
            print("  ".join(parts) if len(parts) > 1 else parts[0])
        print()


# --------------------------------------------------------------------------
# Commands
# --------------------------------------------------------------------------

def cmd_refresh(args: argparse.Namespace) -> int:
    session = authed_session(Path(args.config).expanduser())
    print("Refresh OK — new ID token obtained (held in memory only):")
    print(session.describe())
    if session.refresh_token_rotated:
        print("note: the endpoint returned a rotated refresh_token. It was")
        print("      NOT written to disk (in-memory-only policy for this pass);")
        print("      if sign-in later fails, re-capture the refresh token")
        print("      following CAPTURE.md and update the config by hand.")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    session = authed_session(Path(args.config).expanduser())
    url = (f"{RTDB_BASE}/users/{urllib.parse.quote(session.uid, safe='')}.json"
           f"?auth={urllib.parse.quote(session.id_token or '', safe='')}&shallow=true")
    data = http_json("GET", url)
    print(f"Top level of /users/{session.uid} (shallow):")
    if data is None:
        print("  (empty — no data at this path)")
    elif isinstance(data, dict):
        print(f"  {len(data)} top-level key(s):")
        for key in sorted(data):
            print(f"    - {key}")
    elif isinstance(data, list):
        print(f"  a list with {len(data)} element(s)")
    else:
        print(f"  a scalar value of type {type(data).__name__} "
              "(unexpected at the user root — the account may sync via a "
              "storage provider instead of Firebase; see CAPTURE.md)")
    return 0


def cmd_dump(args: argparse.Namespace) -> int:
    session = authed_session(Path(args.config).expanduser())
    url = (f"{RTDB_BASE}/users/{urllib.parse.quote(session.uid, safe='')}.json"
           f"?auth={urllib.parse.quote(session.id_token or '', safe='')}")
    data = http_json("GET", url, timeout=300)

    CAPTURES_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    out_path = CAPTURES_DIR / f"dump-{stamp}.json"
    out_path.write_text(json.dumps(data, ensure_ascii=False, indent=2),
                        encoding="utf-8")
    print(f"Saved raw dump: {out_path}")
    print()
    print_summary(summarise(data))
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    if args.file:
        path = Path(args.file).expanduser()
    else:
        candidates = sorted(CAPTURES_DIR.glob("dump-*.json")) \
            if CAPTURES_DIR.is_dir() else []
        if not candidates:
            print(f"No dump files found in {CAPTURES_DIR}.")
            print("Run `dump` first (needs a valid config), or pass --file.")
            return 1
        path = candidates[-1]
    if not path.is_file():
        print(f"Dump file not found: {path}")
        return 1
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Could not parse dump file {path}: {exc.__class__.__name__}")
        return 1
    print(f"Offline summary of: {path}")
    print("(no network call was made)")
    print()
    print_summary(summarise(data))
    return 0


def cmd_cloud_status(args: argparse.Namespace) -> int:
    """Proven cloud read path (2026-11-26, see SYNC.md).

    Text data does NOT live in RTDB for this account — it syncs through
    LiveIt's own backend. On every load the app POSTs its device info to
    ``POST {BACKEND_BASE}/getDeviceSyncData?uid=<uid>&auth=<Firebase ID
    token>`` and receives the server-side sync state: pending entity
    changes (paged), downloadable backup files, user info and schema
    versions. This command performs exactly that read and summarises
    it. It sends no entity data and changes nothing server-side beyond
    what the app's own load-time call does.
    """
    config_path = Path(args.config).expanduser()
    session = authed_session(config_path)
    cfg = load_raw_config(config_path)
    body = {
        "id": str(cfg.get("device_id") or ""),
        "databaseSchema": 31,
        "model": "liveit_client.py",
        "manufacturer": "liveit_client.py",
        "platform": {"type": 2},
        "os": "Linux-undefined",
        "appVersion": "10.5.36",
        "appVersionInt": 712,
    }
    url = (f"{BACKEND_BASE}/getDeviceSyncData"
           f"?uid={urllib.parse.quote(session.uid, safe='')}"
           f"&auth={urllib.parse.quote(session.id_token or '', safe='')}")
    data = http_json("POST", url, json_body=body)
    if not isinstance(data, dict):
        print(f"Unexpected getDeviceSyncData response: {type(data).__name__}")
        return 1
    print("LiveIt backend sync state (getDeviceSyncData):")
    server_time = data.get("serverTime") or {}
    millis = server_time.get("withTzMillis") or server_time.get("noTzMillis")
    if millis:
        when = datetime.fromtimestamp(int(millis) / 1000, tz=timezone.utc)
        print(f"  serverTime:          {when.isoformat()}")
    print(f"  remoteDatabaseSchema: {data.get('remoteDatabaseSchema')}")
    print(f"  maxSchema:            {data.get('maxSchema')}")
    print(f"  latestSchema:         {data.get('latestSchema')}")
    changes = data.get("changes") or {}
    entities = changes.get("entities") or []
    print(f"  pending server changes: {len(entities)} entit(ies), "
          f"nextPage={'yes' if changes.get('nextPage') else 'no'}")
    backups = data.get("backupFiles") or []
    print(f"  downloadable backup files: {len(backups)}")
    for bf in backups[:10]:
        if isinstance(bf, dict):
            print(f"    - {bf.get('name', '?')} "
                  f"(device={bf.get('deviceId', '?')}, "
                  f"schema={bf.get('databaseSchema', '?')})")
    user_info = data.get("userInfo") or {}
    if user_info:
        print(f"  userInfo: email={user_info.get('email')}, "
              f"provider={user_info.get('provider')}, "
              f"encryptionEnabled={user_info.get('encryptionEnabled')}, "
              f"subscriptionExpiredDate={user_info.get('subscriptionExpiredDate')}")
    return 0


# --------------------------------------------------------------------------
# Verified write path: POST /updateData (wire-captured 2026-11-26)
# --------------------------------------------------------------------------

PUSH_ALPHABET = "-0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ_abcdefghijklmnopqrstuvwxyz"

# Task stage name -> TaskStageSerializable wire object. `todo` ({"type": 4})
# and `active` ({"type": 0, "dateStarted": {...}}) follow the app's own
# serialisation observed on the wire / in its local store; null fields are
# omitted, as the app's serializer omits them. A ToDo due date rides in the
# stage object as "dueDate": {"day", "month", "year"} (modeled from the
# local state column — not separately wire-captured).
TASK_STAGES = ("todo", "active", "idea", "pending")
_STAGE_TYPE = {"idea": 3, "todo": 4, "pending": 5}


def gen_push_id(millis: int, rng: random.Random) -> str:
    """Firebase-style push id: 8 chars encoding the millis + 12 random."""
    chars = []
    t = millis
    for _ in range(8):
        chars.append(PUSH_ALPHABET[t % 64])
        t //= 64
    chars.reverse()
    return "".join(chars) + "".join(rng.choice(PUSH_ALPHABET) for _ in range(12))


def build_task_entity(task_id: str, title: str, stage: str,
                      due: Optional[str], now_ms: int,
                      rng: random.Random,
                      progress_id: Optional[str] = None) -> dict[str, Any]:
    """A task entity in the exact shape the web app itself writes.

    ``progress_id`` optionally assigns the task to a project (a
    ``progresses`` entity): real project tasks carry
    ``"progresses": {"<project id>": true}`` immediately after the
    title — e.g. the "Brasil trip" tasks in Gustavo's account.
    """
    today = datetime.fromtimestamp(now_ms / 1000).date()
    if stage == "active":
        state: dict[str, Any] = {"type": 0, "dateStarted": {
            "day": today.day, "month": today.month, "year": today.year}}
    else:
        state = {"type": _STAGE_TYPE[stage]}
        if due:
            d = datetime.strptime(due, "%Y-%m-%d").date()
            state["dueDate"] = {"day": d.day, "month": d.month, "year": d.year}
    refl_id = gen_push_id(now_ms, rng)
    entity: dict[str, Any] = {
        "id": task_id,
        "dateCreated": now_ms,
        "dateCreatedNoTz": now_ms,
        "dateLastChanged": now_ms,
        "dateLastChangedNoTz": now_ms,
        "schema": 7,
        "title": title,
    }
    if progress_id:
        entity["progresses"] = {progress_id: True}
    entity.update({
        "subTasks": [],
        "timeOfDay": {"schema": 3},
        "isDone": True,
        "infoMedias": [],
        "reflection": [{
            "schema": 3, "type": 3, "id": refl_id,
            "seDoc": {"nodes": [{
                "type": 0, "id": f"{refl_id}-0",
                "text": {"text": "", "attributes": []}}]},
        }],
        "state": state,
        "type": 0,
        "commentTopMedias": [],
        "draftSessions": "[]",
        "kpiInfos": "[]",
    })
    return entity


def build_progress_entity(progress_id: str, title: str,
                          now_ms: int) -> dict[str, Any]:
    """A project entity (modelType ``progresses``) as the app writes it.

    In LiveIt's current data model (schema 31) there is no ``projects``
    table: the app's Projects are ``progresses`` entities — titled
    efforts with a start date, an optional end date, a colour swatch
    and an archived flag, to which tasks link via their ``progresses``
    organiser map. Modeled on the sparsest real record in Gustavo's
    account ("House maintenance", schema 1: id, the four timestamps,
    schema, title, dateStarted/dateStartedNoTz), with the web app's
    equal withTz/noTz twins. ``dateStarted`` is the UTC midnight of
    the creation day, as in every real record.
    """
    day_start = (now_ms // 86_400_000) * 86_400_000
    return {
        "id": progress_id,
        "dateCreated": now_ms,
        "dateCreatedNoTz": now_ms,
        "dateLastChanged": now_ms,
        "dateLastChangedNoTz": now_ms,
        "schema": 1,
        "title": title,
        "dateStartedNoTz": day_start,
        "dateStarted": day_start,
    }


def build_journal_entry_entity(entry_id: str, text: str,
                               now_ms: int,
                               rng: random.Random) -> dict[str, Any]:
    """Build a journal entry (modelType ``entries``, type 0) in LiveIt's
    sync-data representation.

    Grounded in ``recon/bundles/core.js`` (``TimelineRecordFB`` / ``FHi``),
    synced type-0 rows in ``captures/drive-backup-20261126-052156.txt`` and
    ``captures/drive-data-20261126-052156.json``, and local template row
    ``-P6aSuNebh-7YovwrMCp`` in ``captures/liveit_new_local.sqlite``.
    Note: in local SQLite ``body`` is a TEXT column containing JSON, while
    in ``TimelineRecordFB`` (field 27, ``ArrayListSerializer`` of
    ``BodyItemStoringDataSerializable``) ``body`` is a JSON array — matching
    ``tasks.reflection`` in ``build_task_entity``. ``text`` is stored
    verbatim without modification.
    """
    block_id = gen_push_id(now_ms, rng)
    node_id = gen_push_id(now_ms, rng)
    return {
        "id": entry_id,
        "dateCreated": now_ms,
        "dateCreatedNoTz": now_ms,
        "dateLastChanged": now_ms,
        "dateLastChangedNoTz": now_ms,
        "schema": 7,
        "title": "",
        "type": 0,
        "body": [{
            "schema": 3,
            "type": 3,
            "id": block_id,
            "seDoc": {
                "nodes": [{
                    "type": 0,
                    "id": node_id,
                    "text": {
                        "text": text,
                        "attributes": [],
                    },
                }],
            },
        }],
        "attachments": "[]",
    }


def create_via_update_data(session: Session, config_path: Path,
                           model_type: str, entity_id: str,
                           entity: dict[str, Any], now_ms: int,
                           label: str) -> int:
    """POST one new entity to /updateData and verify it both ways the
    client can: the server's acceptance map and the getDeviceSyncData
    echo. Returns 0 on full success, 1 otherwise."""
    body = {
        "updated": [{
            "type": 0,
            "item": {"model": {"modelType": model_type}, "id": entity_id},
            "dateLastChanged": {"withTzMillis": now_ms, "noTzMillis": now_ms},
            "data": json.dumps(entity, ensure_ascii=False,
                               separators=(",", ":")),
        }],
        "userInfo": None,
    }
    url = (f"{BACKEND_BASE}/updateData"
           f"?uid={urllib.parse.quote(session.uid, safe='')}"
           f"&auth={urllib.parse.quote(session.id_token or '', safe='')}")
    payload = json.dumps(body, ensure_ascii=False).encode("utf-8")
    result = http_post_bytes(url, payload, "application/octet-stream")
    accepted = (isinstance(result, dict)
                and (result.get("entities") or {}).get(
                    f"{model_type}/{entity_id}") == now_ms)
    print(f"updateData response: {json.dumps(result, ensure_ascii=False)}")
    if not accepted:
        print(f"Server did not confirm acceptance of the new {label}.")
        return 1
    print(f"{label} created: id={entity_id}")

    cfg = load_raw_config(config_path)
    sync_body = {
        "id": str(cfg.get("device_id") or ""),
        "databaseSchema": 31,
        "model": "liveit_client.py",
        "manufacturer": "liveit_client.py",
        "platform": {"type": 2},
        "os": "Linux-undefined",
        "appVersion": "10.5.36",
        "appVersionInt": 712,
    }
    sync_url = (f"{BACKEND_BASE}/getDeviceSyncData"
                f"?uid={urllib.parse.quote(session.uid, safe='')}"
                f"&auth={urllib.parse.quote(session.id_token or '', safe='')}")
    sync = http_json("POST", sync_url, json_body=sync_body)
    echoed = False
    if isinstance(sync, dict):
        for ent in (sync.get("changes") or {}).get("entities") or []:
            if isinstance(ent, dict) and ent.get("item") == f"{model_type}/{entity_id}":
                echoed = True
    print(f"getDeviceSyncData echo: {'FOUND' if echoed else 'not present'} "
          f"for {model_type}/{entity_id}")
    return 0 if echoed else 1


def delete_via_update_data(session: Session, config_path: Path,
                           model_type: str, entity_id: str,
                           now_ms: int, label: str) -> int:
    """POST one entity deletion (type 1, data omitted) to /updateData and
    verify both the server's acceptance map and the getDeviceSyncData echo.
    Returns 0 on full success, 1 otherwise."""
    body = {
        "updated": [{
            "type": 1,
            "item": {"model": {"modelType": model_type}, "id": entity_id},
            "dateLastChanged": {"withTzMillis": now_ms, "noTzMillis": now_ms},
        }],
        "userInfo": None,
    }
    url = (f"{BACKEND_BASE}/updateData"
           f"?uid={urllib.parse.quote(session.uid, safe='')}"
           f"&auth={urllib.parse.quote(session.id_token or '', safe='')}")
    payload = json.dumps(body, ensure_ascii=False).encode("utf-8")
    result = http_post_bytes(url, payload, "application/octet-stream")
    accepted = (isinstance(result, dict)
                and (result.get("entities") or {}).get(
                    f"{model_type}/{entity_id}") == now_ms)
    print(f"updateData response: {json.dumps(result, ensure_ascii=False)}")
    if not accepted:
        print(f"Server did not confirm deletion of the {label}.")
        return 1
    print(f"{label} deleted: id={entity_id}")

    cfg = load_raw_config(config_path)
    sync_body = {
        "id": str(cfg.get("device_id") or ""),
        "databaseSchema": 31,
        "model": "liveit_client.py",
        "manufacturer": "liveit_client.py",
        "platform": {"type": 2},
        "os": "Linux-undefined",
        "appVersion": "10.5.36",
        "appVersionInt": 712,
    }
    sync_url = (f"{BACKEND_BASE}/getDeviceSyncData"
                f"?uid={urllib.parse.quote(session.uid, safe='')}"
                f"&auth={urllib.parse.quote(session.id_token or '', safe='')}")
    sync = http_json("POST", sync_url, json_body=sync_body)
    echoed = False
    if isinstance(sync, dict):
        for ent in (sync.get("changes") or {}).get("entities") or []:
            if isinstance(ent, dict) and ent.get("item") == f"{model_type}/{entity_id}":
                echoed = True
    print(f"getDeviceSyncData echo: {'FOUND' if echoed else 'not present'} "
          f"for {model_type}/{entity_id}")
    return 0 if echoed else 1


def cmd_add_task(args: argparse.Namespace) -> int:
    """Create a task via the app's own sync write (verified 2026-11-26).

    The request replicates, byte for byte in shape, a genuine write the
    app made for a UI-created task (CDP Fetch-domain capture, see
    SYNC.md "Write path — verified"):

        POST {BACKEND_BASE}/updateData?uid=<uid>&auth=<Firebase ID token>
        Content-Type: application/octet-stream

        {"updated": [{"type": 0,
                       "item": {"model": {"modelType": "tasks"},
                                "id": "<push id>"},
                       "dateLastChanged": {"withTzMillis": T,
                                           "noTzMillis": T},
                       "data": "<entity JSON, stringified>"}],
         "userInfo": null}

    The server answers {"entities": {"tasks/<id>": T}, "userInfo": null};
    a follow-up getDeviceSyncData echoes the entity back in
    changes.entities, which this command checks as proof of acceptance.
    """
    config_path = Path(args.config).expanduser()
    rng = random.SystemRandom()
    now_ms = int(time.time() * 1000)
    task_id = gen_push_id(now_ms, rng)
    entity = build_task_entity(task_id, args.title, args.stage,
                               args.due, now_ms, rng,
                               progress_id=args.progress)
    if args.dry_run:
        body = {
            "updated": [{
                "type": 0,
                "item": {"model": {"modelType": "tasks"}, "id": task_id},
                "dateLastChanged": {"withTzMillis": now_ms,
                                    "noTzMillis": now_ms},
                "data": json.dumps(entity, ensure_ascii=False,
                                   separators=(",", ":")),
            }],
            "userInfo": None,
        }
        print(json.dumps(body, ensure_ascii=False, indent=2))
        print("\n(dry run — nothing was sent)")
        return 0

    session = authed_session(config_path)
    rc = create_via_update_data(session, config_path, "tasks", task_id,
                                entity, now_ms, "Task")
    if rc == 0:
        print(f"  title={args.title!r} stage={args.stage}"
              + (f" project={args.progress}" if args.progress else ""))
    return rc


def cmd_add_project(args: argparse.Namespace) -> int:
    """Create a project (a ``progresses`` entity) via /updateData.

    Same verified envelope as add-task, with
    ``item.model.modelType == "progresses"``; the entity shape is
    modeled on the sparsest real project record in the account (see
    build_progress_entity). Acceptance + echo are verified exactly as
    for tasks.
    """
    config_path = Path(args.config).expanduser()
    rng = random.SystemRandom()
    now_ms = int(time.time() * 1000)
    progress_id = gen_push_id(now_ms, rng)
    entity = build_progress_entity(progress_id, args.title, now_ms)
    if args.dry_run:
        body = {
            "updated": [{
                "type": 0,
                "item": {"model": {"modelType": "progresses"},
                         "id": progress_id},
                "dateLastChanged": {"withTzMillis": now_ms,
                                    "noTzMillis": now_ms},
                "data": json.dumps(entity, ensure_ascii=False,
                                   separators=(",", ":")),
            }],
            "userInfo": None,
        }
        print(json.dumps(body, ensure_ascii=False, indent=2))
        print("\n(dry run — nothing was sent)")
        return 0

    session = authed_session(config_path)
    rc = create_via_update_data(session, config_path, "progresses",
                                progress_id, entity, now_ms, "Project")
    if rc == 0:
        print(f"  title={args.title!r}")
    return rc


def cmd_entries_add(args: argparse.Namespace) -> int:
    """Create a journal entry (``entries``, type 0) via POST /updateData.

    Takes ``--text`` verbatim (never trims, rewords, or prepends text),
    refusing empty or whitespace-only input.
    """
    if not args.text or not args.text.strip():
        print("Error: --text must be non-empty.", file=sys.stderr)
        return 1
    rng = random.SystemRandom()
    now_ms = int(time.time() * 1000)
    entry_id = gen_push_id(now_ms, rng)
    entity = build_journal_entry_entity(entry_id, args.text, now_ms, rng)
    if args.dry_run:
        body = {
            "updated": [{
                "type": 0,
                "item": {"model": {"modelType": "entries"}, "id": entry_id},
                "dateLastChanged": {"withTzMillis": now_ms,
                                    "noTzMillis": now_ms},
                "data": json.dumps(entity, ensure_ascii=False,
                                   separators=(",", ":")),
            }],
            "userInfo": None,
        }
        print(json.dumps(body, ensure_ascii=False, indent=2))
        print("\n(dry run — nothing was sent)")
        return 0

    config_path = Path(args.config).expanduser()
    session = authed_session(config_path)
    return create_via_update_data(session, config_path, "entries", entry_id,
                                  entity, now_ms, "Journal entry")


def cmd_drive_status(args: argparse.Namespace) -> int:
    config_path = Path(args.config).expanduser()
    token = google_access_token(config_path)
    about = _drive_about(token)
    user = (about or {}).get("user") or {}
    quota = (about or {}).get("storageQuota") or {}
    print("Google Drive (appDataFolder route):")
    print(f"  account: {user.get('displayName', '?')} "
          f"<{user.get('emailAddress', '?')}>")
    if quota.get("usage") is not None:
        print(f"  drive usage: {quota.get('usage')} bytes "
              f"(limit {quota.get('limit', 'unlimited')})")
    files = drive_list_appdata(token)
    total_size = sum(int(f.get("size") or 0) for f in files)
    by_mime: Counter[str] = Counter(f.get("mimeType", "?") for f in files)
    print(f"  appDataFolder: {len(files)} file(s), {total_size} bytes total")
    for mime, count in by_mime.most_common():
        print(f"    - {mime}: {count}")
    names = {f.get("name") for f in files}
    for bundle in BUNDLE_NAMES:
        print(f"    bundle {bundle}: {'FOUND' if bundle in names else 'absent'}")
    if files:
        newest = max(files, key=lambda f: f.get("modifiedTime", ""))
        print(f"  newest file: {newest.get('name')} "
              f"({newest.get('modifiedTime')})")
    return 0


def cmd_drive_dump(args: argparse.Namespace) -> int:
    config_path = Path(args.config).expanduser()
    token = google_access_token(config_path)
    files = drive_list_appdata(token)

    CAPTURES_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    inv_path = CAPTURES_DIR / f"drive-inventory-{stamp}.json"
    inv_path.write_text(json.dumps(files, ensure_ascii=False, indent=2),
                        encoding="utf-8")
    print(f"Saved Drive appData inventory ({len(files)} file(s)): {inv_path}")
    for f in sorted(files, key=lambda x: x.get("name", "")):
        print(f"  - {f.get('name')} | {f.get('mimeType')} | "
              f"size={f.get('size')} | modified={f.get('modifiedTime')}")

    bundle = next((f for f in files if f.get("name") == "data.json"), None)
    if bundle is None:
        print()
        print("No data.json bundle exists in the Drive appDataFolder —")
        print("this account's Drive space holds media assets only. The")
        print("text data lives in the app's local store (SQLite) and its")
        print("backup bundle; see the captures/ drive-backup-*.txt and")
        print("local-db-*.sqlite files. Nothing was downloaded.")
        return 1

    raw = drive_download(token, str(bundle["id"]))
    out_path = CAPTURES_DIR / f"drive-data-{stamp}.json"
    out_path.write_bytes(raw)
    print(f"\nSaved data.json bundle: {out_path} ({len(raw)} bytes)")
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        print("Bundle is not plain JSON (possibly compressed or "
              "encrypted); summarisation skipped.")
        return 0
    print()
    print_summary(summarise(data))
    return 0


# --------------------------------------------------------------------------
# External Google Calendars (`dateSchedulers` entities)
# --------------------------------------------------------------------------

CALENDAR_API_BASE = "https://www.googleapis.com/calendar/v3"
_ACCESS_ROLE_MAP = {
    "freeBusyReader": 0,
    "reader": 1,
    "writer": 2,
    "owner": 3,
}


def encode_scheduler_id(calendar_id: str) -> str:
    """Encode a Google calendarId into LiveIt's dateSchedulers id."""
    return (calendar_id
            .replace(".", "dot")
            .replace("@", "at")
            .replace("#", "hash"))


def _resolve_calendars_db(db_arg: Optional[str]) -> Path:
    """Return the local SQLite database path, verifying it exists."""
    if db_arg:
        db_path = Path(db_arg).expanduser()
        if not db_path.is_file():
            raise RuntimeError(f"SQLite file not found: {db_path}")
        return db_path

    candidates = sorted(
        CAPTURES_DIR.glob("liveit*_local*.sqlite"),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    if candidates:
        return candidates[0]
    default_db = CAPTURES_DIR / "liveit_new_local.sqlite"
    if default_db.is_file():
        return default_db
    raise RuntimeError(
        f"No liveit*_local*.sqlite file found in {CAPTURES_DIR}; pass --db.")


def _open_calendars_db(db_path: Path) -> sqlite3.Connection:
    """Open the SQLite DB read-only and verify dateSchedulers exists."""
    try:
        conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    except sqlite3.Error as exc:
        raise RuntimeError(f"Could not open SQLite DB {db_path}: {exc}") from exc
    conn.row_factory = sqlite3.Row
    tbl = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='dateSchedulers'"
    ).fetchone()
    if tbl is None:
        conn.close()
        raise RuntimeError(f"Table 'dateSchedulers' missing in {db_path}")
    return conn


def _load_calendar_schedulers(db_path: Path) -> list[dict[str, Any]]:
    """Read dateSchedulers rows with sync set from the local SQLite DB."""
    conn = _open_calendars_db(db_path)
    try:
        rows = conn.execute(
            "SELECT id, calendar_id, title, sync, item_info1 "
            "FROM dateSchedulers "
            "WHERE sync IS NOT NULL AND sync != 0 "
            "ORDER BY id"
        ).fetchall()
    except sqlite3.Error as exc:
        raise RuntimeError(f"Failed querying dateSchedulers: {exc}") from exc
    finally:
        conn.close()

    results: list[dict[str, Any]] = []
    for row in rows:
        item_info: dict[str, Any] = {}
        raw_ii = row["item_info1"]
        if isinstance(raw_ii, str) and raw_ii.strip():
            try:
                parsed = json.loads(raw_ii)
                if isinstance(parsed, dict):
                    item_info = parsed
            except json.JSONDecodeError:
                pass
        cal_id = item_info.get("calendarId") or row["calendar_id"] or ""
        title = item_info.get("title") or row["title"] or ""
        results.append({
            "id": row["id"],
            "calendarId": cal_id,
            "title": title,
            "sync": row["sync"],
            "item_info1": item_info,
        })
    return results


def _load_template_item_info1(db_path: Path) -> dict[str, Any]:
    """Load a real dateSchedulers row's item_info1 JSON as a template."""
    conn = _open_calendars_db(db_path)
    try:
        rows = conn.execute(
            "SELECT item_info1 FROM dateSchedulers "
            "WHERE sync IS NOT NULL AND sync != 0 AND item_info1 IS NOT NULL"
        ).fetchall()
    finally:
        conn.close()
    for row in rows:
        try:
            parsed = json.loads(row["item_info1"])
            if isinstance(parsed, dict) and parsed.get("type") == 4:
                return parsed
        except (TypeError, json.JSONDecodeError):
            continue
    raise RuntimeError(f"No valid item_info1 template row found in {db_path}")


def calendar_access_token(config_path: Path, db_path: Path) -> str:
    """Return a working Google Calendar OAuth access token.

    Uses the ``google-calendar`` integration row from the local SQLite DB
    (never the Drive-only ``google_access_token`` in config), or a cached
    refreshed ``calendar_access_token`` in config. Refreshes via LiveIt's
    backend broker if expired. Never prints any token value.
    """
    now_ms = int(time.time() * 1000)
    cfg = load_raw_config(config_path)
    cached_tok = cfg.get("calendar_access_token")
    cached_exp = cfg.get("calendar_expires_at")
    if (isinstance(cached_tok, str) and cached_tok.strip()
            and isinstance(cached_exp, (int, float))
            and cached_exp > now_ms + 60_000):
        return cached_tok.strip()

    conn = _open_calendars_db(db_path)
    try:
        row = conn.execute(
            "SELECT info FROM integrations WHERE id = ?", ("google-calendar",)
        ).fetchone()
    except sqlite3.Error as exc:
        raise RuntimeError(f"Failed reading integrations table: {exc}") from exc
    finally:
        conn.close()

    if row is None or not row["info"]:
        raise RuntimeError(
            "No 'google-calendar' row in integrations table; cannot obtain "
            "Google Calendar token.")
    try:
        info = json.loads(row["info"])
    except json.JSONDecodeError as exc:
        raise RuntimeError("Invalid JSON in google-calendar integration row") from exc

    tok = info.get("accessToken")
    exp = info.get("expiresAt") or 0
    if isinstance(tok, str) and tok.strip() and exp > now_ms + 60_000:
        return tok.strip()

    refresh_tok = cfg.get("calendar_refresh_token") or info.get("refreshToken")
    if not isinstance(refresh_tok, str) or not refresh_tok.strip():
        raise RuntimeError(
            "Google Calendar access token is expired and no refreshToken is "
            "available in the integration row.")

    session = authed_session(config_path)
    # Broker shape proven 2026-11-27 (core.js Rfi.bxz + live probes):
    # provider segment is "google-calendar" (not "google"), auth rides in
    # ?uid=...&auth=... query params like updateData (a Bearer header +
    # JSON body without them 401s "Missing uid or auth"), body is JSON
    # {"refresh_token": ...}. Returns 200 {access_token, expires_in: 3599}.
    url = (f"{BACKEND_BASE}/api/integration/refresh-token/google-calendar"
           f"?uid={urllib.parse.quote(session.uid, safe='')}"
           f"&auth={urllib.parse.quote(session.id_token or '', safe='')}")
    result = http_json(
        "POST", url,
        json_body={"refresh_token": refresh_tok.strip()},
    )
    if not isinstance(result, dict) or not result.get("access_token"):
        raise RuntimeError(
            "Failed to refresh Google Calendar token via LiveIt broker.")
    new_tok = str(result["access_token"])
    expires_in = int(result.get("expires_in") or 3600)
    updates: dict[str, Any] = {
        "calendar_access_token": new_tok,
        "calendar_expires_at": now_ms + expires_in * 1000,
    }
    if result.get("refresh_token") and result["refresh_token"] != refresh_tok:
        updates["calendar_refresh_token"] = str(result["refresh_token"])
    save_config_fields(config_path, updates)
    return new_tok


def fetch_google_calendar_list(access_token: str) -> list[dict[str, Any]]:
    """Fetch the full Google calendarList (including hidden and deleted)."""
    items: list[dict[str, Any]] = []
    page_token: Optional[str] = None
    while True:
        params: dict[str, str] = {
            "showHidden": "true",
            "showDeleted": "true",
        }
        if page_token:
            params["pageToken"] = page_token
        url = (f"{CALENDAR_API_BASE}/users/me/calendarList?"
               + urllib.parse.urlencode(params))
        data = http_json("GET", url,
                         headers={"Authorization": f"Bearer {access_token}"})
        if isinstance(data, dict):
            items.extend(data.get("items") or [])
            page_token = data.get("nextPageToken")
        else:
            page_token = None
        if not page_token:
            return items


def build_calendar_scheduler_entity(
    cal_entry: dict[str, Any],
    template_item_info1: dict[str, Any],
    now_ms: int,
) -> dict[str, Any]:
    """Build a dateSchedulers entity in LiveIt's sync-data representation."""
    cal_id = str(cal_entry["id"])
    scheduler_id = encode_scheduler_id(cal_id)
    today = datetime.fromtimestamp(now_ms / 1000).date()
    starting_date_obj = {
        "type": 0,
        "date": {"day": today.day, "month": today.month, "year": today.year},
        "theme": None,
        "block": None,
        "after": None,
        "target": None,
        "days": None,
        "nonOrDates": None,
    }
    access_role_str = str(cal_entry.get("accessRole") or "reader")
    role_num = _ACCESS_ROLE_MAP.get(access_role_str, 1)
    bg = str(cal_entry.get("backgroundColor") or "#cabdbf").lstrip("#").upper()
    title = str(cal_entry.get("summaryOverride")
                or cal_entry.get("summary") or cal_id)
    is_primary = bool(cal_entry.get("primary", False))
    is_deleted = bool(cal_entry.get("deleted", False))

    item_info = copy.deepcopy(template_item_info1)
    item_info["type"] = 4
    item_info["priority"] = {"type": 1}
    item_info["title"] = title
    item_info["calendarId"] = cal_id
    item_info["calendarDescription"] = str(cal_entry.get("description") or "")
    item_info["calendarAccessRole"] = {"type": role_num}
    item_info["calendarIsPrimary"] = is_primary
    item_info["calendarIsDeleted"] = is_deleted
    item_info["calendarOriginalApiData"] = json.dumps(
        cal_entry, ensure_ascii=False, separators=(",", ":"))
    item_info["swatch"] = {"color": {"value": f"#FF{bg}"}}
    item_info["sync"] = True

    return {
        "id": scheduler_id,
        "dateCreated": now_ms,
        "dateCreatedNoTz": now_ms,
        "dateLastChanged": now_ms,
        "dateLastChangedNoTz": now_ms,
        "schema": 7,
        "state": {
            "schema": 3,
            "type": 1,
            "nextInstanceDate": None,
            "nextInstanceDate1": None,
            "span": None,
        },
        "itemInfo1": json.dumps(item_info, ensure_ascii=False,
                                separators=(",", ":")),
        "itemInfo_intValue": 4,
        "type": 4,
        "source": 1,
        "calendarId": cal_id,
        "calendarAccessRole": role_num,
        "calendarIsPrimary": is_primary,
        "sync": True,
        "startingDate": json.dumps(starting_date_obj, ensure_ascii=False,
                                   separators=(",", ":")),
    }


def cmd_calendars_list(args: argparse.Namespace) -> int:
    db_path = _resolve_calendars_db(args.db)
    schedulers = _load_calendar_schedulers(db_path)
    print(f"Calendar schedulers in {db_path} ({len(schedulers)} with sync set):")
    for row in schedulers:
        print(f"  {row['id']} | {row['calendarId']} | {row['title']!r} | sync={row['sync']}")
    return 0


def cmd_calendars_check(args: argparse.Namespace) -> int:
    config_path = Path(args.config).expanduser()
    db_path = _resolve_calendars_db(args.db)
    schedulers = _load_calendar_schedulers(db_path)
    token = calendar_access_token(config_path, db_path)
    live_entries = fetch_google_calendar_list(token)
    live_by_id = {str(e["id"]): e for e in live_entries if e.get("id")}
    stored_cal_ids = {row["calendarId"] for row in schedulers}
    missing_titles = set()

    print(f"Checking {len(schedulers)} stored scheduler(s) against live "
          f"Google calendarList ({len(live_entries)} entries):")
    for row in schedulers:
        cal_id = row["calendarId"]
        live = live_by_id.get(cal_id)
        if live is not None:
            summary = live.get("summaryOverride") or live.get("summary") or ""
            role = live.get("accessRole") or "?"
            print(f"  FOUND   | {row['id']} | {cal_id} | "
                  f"summary={summary!r} | accessRole={role}")
        else:
            missing_titles.add(row["title"])
            print(f"  MISSING | {row['id']} | {cal_id} | "
                  f"stored_title={row['title']!r} (Google 404 / not shared)")

    untracked = [e for e in live_entries
                 if e.get("id") and e["id"] not in stored_cal_ids]
    print(f"\nLive Google calendars without a scheduler ({len(untracked)}):")
    for entry in untracked:
        summary = entry.get("summaryOverride") or entry.get("summary") or ""
        role = entry.get("accessRole") or "?"
        match_note = " [matches MISSING title]" if summary in missing_titles else ""
        print(f"  CANDIDATE | {entry['id']} | summary={summary!r} | "
              f"accessRole={role}{match_note}")
    return 0


def cmd_calendars_remove(args: argparse.Namespace) -> int:
    config_path = Path(args.config).expanduser()
    db_path = _resolve_calendars_db(args.db)
    schedulers = _load_calendar_schedulers(db_path)
    query = args.target
    matches = [
        row for row in schedulers
        if query in (row["id"], row["calendarId"], row["title"])
    ]
    if not matches:
        print(f"Error: no calendar scheduler matched {query!r} in {db_path}.",
              file=sys.stderr)
        return 1
    if len(matches) > 1:
        print(f"Error: ambiguous target {query!r} matched {len(matches)} "
              f"schedulers:", file=sys.stderr)
        for m in matches:
            print(f"  {m['id']} | {m['calendarId']} | {m['title']!r}",
                  file=sys.stderr)
        return 1

    target = matches[0]
    now_ms = int(time.time() * 1000)
    if args.dry_run:
        body = {
            "updated": [{
                "type": 1,
                "item": {"model": {"modelType": "dateSchedulers"},
                         "id": target["id"]},
                "dateLastChanged": {"withTzMillis": now_ms,
                                    "noTzMillis": now_ms},
            }],
            "userInfo": None,
        }
        print(json.dumps(body, ensure_ascii=False, indent=2))
        print("\n(dry run — nothing was sent)")
        return 0

    session = authed_session(config_path)
    return delete_via_update_data(
        session, config_path, "dateSchedulers", target["id"],
        now_ms, "Calendar scheduler")


def cmd_calendars_add(args: argparse.Namespace) -> int:
    config_path = Path(args.config).expanduser()
    db_path = _resolve_calendars_db(args.db)
    schedulers = _load_calendar_schedulers(db_path)
    token = calendar_access_token(config_path, db_path)
    live_entries = fetch_google_calendar_list(token)

    query = args.target
    matches = [e for e in live_entries if e.get("id") == query]
    if not matches:
        matches = [
            e for e in live_entries
            if query in (e.get("summary"), e.get("summaryOverride"))
        ]
    if not matches:
        print(f"Refusing to add: {query!r} is MISSING from live Google "
              f"calendarList (would 404).", file=sys.stderr)
        return 1
    if len(matches) > 1:
        print(f"Error: ambiguous calendar {query!r} matched {len(matches)} "
              f"live entries:", file=sys.stderr)
        for e in matches:
            print(f"  {e.get('id')} | {e.get('summary')!r}", file=sys.stderr)
        return 1

    cal_entry = matches[0]
    cal_id = str(cal_entry["id"])
    existing = [r for r in schedulers if r["calendarId"] == cal_id]
    if existing:
        print(f"Refusing to add duplicate: scheduler already exists for "
              f"calendarId={cal_id} (id={existing[0]['id']}).",
              file=sys.stderr)
        return 1

    template = _load_template_item_info1(db_path)
    now_ms = int(time.time() * 1000)
    entity = build_calendar_scheduler_entity(cal_entry, template, now_ms)
    scheduler_id = entity["id"]

    if args.dry_run:
        print(json.dumps(entity, ensure_ascii=False, indent=2))
        print("\n(dry run — nothing was sent)")
        return 0

    session = authed_session(config_path)
    return create_via_update_data(
        session, config_path, "dateSchedulers", scheduler_id,
        entity, now_ms, "Calendar scheduler")


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="liveit_client.py",
        description="LiveIt client: Firebase RTDB route plus Google "
                    "Drive appData route (read-only), and the verified "
                    "backend write command add-task.")
    parser.add_argument(
        "--config", default=str(DEFAULT_CONFIG),
        help=f"Path to the JSON config (default: {DEFAULT_CONFIG})")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("refresh", help="Exchange the refresh token for a "
                                       "fresh ID token and report its expiry")
    p.add_argument("--config", default=argparse.SUPPRESS)
    p.set_defaults(func=cmd_refresh)

    p = sub.add_parser("status", help="Shallow GET of /users/<uid>; list "
                                      "top-level keys")
    p.add_argument("--config", default=argparse.SUPPRESS)
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("dump", help="Full GET of /users/<uid>; save the raw "
                                    "JSON under captures/ and summarise it")
    p.add_argument("--config", default=argparse.SUPPRESS)
    p.set_defaults(func=cmd_dump)

    p = sub.add_parser("list", help="Offline: summarise the most recent "
                                    "dump (or --file) with no network call")
    p.add_argument("--config", default=argparse.SUPPRESS)
    p.add_argument("--file", help="Specific dump JSON file to read")
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("cloud-status", help="Backend route (proven): POST "
                                            "getDeviceSyncData to LiveIt's "
                                            "backend and summarise the "
                                            "server sync state")
    p.add_argument("--config", default=argparse.SUPPRESS)
    p.set_defaults(func=cmd_cloud_status)

    p = sub.add_parser("add-task", help="Backend route (verified write): "
                                        "create a task via POST /updateData, "
                                        "replicating the app's own wire "
                                        "format, and verify the server echo")
    p.add_argument("--config", default=argparse.SUPPRESS)
    p.add_argument("title", help="Task title")
    p.add_argument("--stage", choices=TASK_STAGES, default="todo",
                   help="Task stage (default: todo)")
    p.add_argument("--due", metavar="YYYY-MM-DD",
                   help="Optional due date (rides in the stage object)")
    p.add_argument("--progress", metavar="PROJECT_ID",
                   help="Assign the task to a project (a progresses "
                        "entity id, as printed by add-project)")
    p.add_argument("--dry-run", action="store_true",
                   help="Print the exact request body and send nothing")
    p.set_defaults(func=cmd_add_task)

    p = sub.add_parser("add-project", help="Backend route (write): create "
                                           "a project — a progresses "
                                           "entity — via POST /updateData, "
                                           "and verify the server echo")
    p.add_argument("--config", default=argparse.SUPPRESS)
    p.add_argument("title", help="Project title")
    p.add_argument("--dry-run", action="store_true",
                   help="Print the exact request body and send nothing")
    p.set_defaults(func=cmd_add_project)

    p = sub.add_parser("drive-status", help="Google route: account info "
                                            "plus appDataFolder inventory "
                                            "summary")
    p.add_argument("--config", default=argparse.SUPPRESS)
    p.set_defaults(func=cmd_drive_status)

    p = sub.add_parser("drive-dump", help="Google route: save the full "
                                          "appDataFolder inventory and "
                                          "download + summarise data.json "
                                          "when present")
    p.add_argument("--config", default=argparse.SUPPRESS)
    p.set_defaults(func=cmd_drive_dump)

    p_cal = sub.add_parser("calendars", help="External Google calendar "
                                             "(dateSchedulers) commands")
    p_cal.add_argument("--config", default=argparse.SUPPRESS)
    cal_sub = p_cal.add_subparsers(dest="calendars_command", required=True)

    pc = cal_sub.add_parser("list", help="List dateSchedulers with sync set "
                                         "from local SQLite")
    pc.add_argument("--config", default=argparse.SUPPRESS)
    pc.add_argument("--db", help="Path to local SQLite capture")
    pc.set_defaults(func=cmd_calendars_list)

    pc = cal_sub.add_parser("check", help="Check stored calendars against "
                                          "live Google calendarList")
    pc.add_argument("--config", default=argparse.SUPPRESS)
    pc.add_argument("--db", help="Path to local SQLite capture")
    pc.set_defaults(func=cmd_calendars_check)

    pc = cal_sub.add_parser("remove", help="Delete one dateSchedulers entity "
                                           "via /updateData (type 1)")
    pc.add_argument("--config", default=argparse.SUPPRESS)
    pc.add_argument("target", metavar="id-or-title",
                    help="Scheduler id, calendarId, or exact title")
    pc.add_argument("--db", help="Path to local SQLite capture")
    pc.add_argument("--dry-run", action="store_true",
                    help="Print the exact request body and send nothing")
    pc.set_defaults(func=cmd_calendars_remove)

    pc = cal_sub.add_parser("add", help="Create one dateSchedulers entity "
                                        "from live Google calendarList")
    pc.add_argument("--config", default=argparse.SUPPRESS)
    pc.add_argument("target", metavar="calendarId-or-summary",
                    help="Live Google calendarId or summary")
    pc.add_argument("--db", help="Path to local SQLite capture")
    pc.add_argument("--dry-run", action="store_true",
                    help="Print the full entity JSON and send nothing")
    pc.set_defaults(func=cmd_calendars_add)

    p_ent = sub.add_parser("entries", help="Journal entry (entries) commands")
    p_ent.add_argument("--config", default=argparse.SUPPRESS)
    ent_sub = p_ent.add_subparsers(dest="entries_command", required=True)

    pe = ent_sub.add_parser("add", help="Create a journal entry via POST /updateData")
    pe.add_argument("--config", default=argparse.SUPPRESS)
    pe.add_argument("--text", required=True,
                    help="Full entry text (stored verbatim; must be non-empty)")
    pe.add_argument("--dry-run", action="store_true",
                    help="Print the exact request body and send nothing")
    pe.set_defaults(func=cmd_entries_add)

    return parser


def main(argv: Optional[list[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except ConfigError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    except RuntimeError as exc:
        print(f"Error: {_redact(str(exc))}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
