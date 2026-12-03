#!/usr/bin/env python3
"""Facebook group monitor sweep for Gustavo (Chicago, America/Chicago).

READ-ONLY: pulls recent posts from the active groups in groups.json via
facebook-cli, scores them against fuzzy broad categories, and emits:
  - FAST alerts: clear very-good deals in confirmed categories, or free
    items in those categories. Fresh posts only.
  - DIGEST candidates: fast items + popular items + uncertain matches +
    exploratory near-bucket items, accumulated in digest-pool.json for the
    daily 09:00 digest run.

Usage:
  sweep.py --mode fast     # score fresh posts, print fast alerts, fill pool
  sweep.py --mode digest   # print ranked digest from pool, archive, clear pool

State files (same directory): seen.json, state.json, digest-pool.json,
digest-history.jsonl. Feedback loop: feedback-log.json entries
(date, post_id, title, category, flagged_reason, verdict yes/no, reason)
adjust term weights and category multipliers at runtime; see README.md.

Post content is never reproduced in full in output files: only a short
snippet (<=120 chars) plus the post link, age, price and scores.
"""
import argparse, json, re, subprocess, sys, time
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

BASE = Path(__file__).resolve().parent
CLI = "/opt/hatch/bin/facebook-cli"
CT = ZoneInfo("America/Chicago")
STOP = set(json.loads((BASE / "weights.json").read_text())["stopwords"])

def load(name, default):
    p = BASE / name
    if not p.exists():
        return default
    try:
        return json.loads(p.read_text())
    except Exception:
        return default

def save(name, obj):
    p = BASE / name
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=1, ensure_ascii=False))
    tmp.replace(p)

def tokens(text):
    return [w for w in re.findall(r"[a-z0-9][a-z0-9\-]+", text.lower())
            if w not in STOP and len(w) >= 3]

def feedback_adjustments(feedback):
    """Term deltas and category multipliers derived from Gustavo's replies."""
    w = load("weights.json", {})
    fb = w.get("feedback", {})
    term_delta, cat_yes, cat_no = {}, {}, {}
    for e in feedback:
        # "specific" scope: a veto of one item only (e.g. a toy below Leo's
        # level) — recorded in the log but must NOT move term weights or the
        # category multiplier (Gustavo 2026-10-26: "don't demote on the
        # generics").
        if e.get("scope") == "specific":
            continue
        title = (e.get("title") or "") + " " + (e.get("snippet") or "")
        delta = fb.get("approval_term_delta", 0.4) if e.get("verdict") == "yes" \
            else fb.get("rejection_term_delta", -0.6)
        for t in set(tokens(title)):
            term_delta[t] = term_delta.get(t, 0.0) + delta
        cat = e.get("category")
        if cat:
            if e.get("verdict") == "yes":
                cat_yes[cat] = cat_yes.get(cat, 0) + 1
            else:
                cat_no[cat] = cat_no.get(cat, 0) + 1
    blocked = {t for t, d in term_delta.items()
               if d <= fb.get("block_threshold", -1.2)}
    term_delta = {t: max(fb.get("term_cap_low", -1.5),
                         min(fb.get("term_cap_high", 1.0), d))
                  for t, d in term_delta.items() if t not in blocked}
    cat_mult = {}
    for cat in set(cat_yes) | set(cat_no):
        m = 1 + fb.get("category_per_approval", 0.1) * cat_yes.get(cat, 0) \
            + fb.get("category_per_rejection", -0.15) * cat_no.get(cat, 0)
        cat_mult[cat] = max(fb.get("category_floor", 0.4), m)
    return term_delta, blocked, cat_mult

ASK_RE = re.compile(r"^\s*(iso|wtb|wanted|looking for|in search of|does anyone have|needed|seeking)\b", re.I)
ASK_ANYWHERE = re.compile(
    r"\b(big ask|huge ask|iso|wtb|looking for|in search of|does anyone have|"
    r"does anybody have|anyone (have|has|would be willing|willing)|"
    r"anybody (have|has|willing)|(i|we) need)\b", re.I)
ASK_EXCLUDE = re.compile(r"\b(need(s)? (a )?(new|good|loving) home|need(s)? to go|need gone)\b", re.I)
SERVICE_RE = re.compile(
    r"\b(offering (help|services)|for hire|experienced (mover|cleaner|handyman|contractor)|my own box truck)\b", re.I)
FREE_RE = re.compile(r"(?m)^\s*give\b|\b(free|giveaway|giving away|curb alert|free to a good home)\b", re.I)
PRICE_RE = re.compile(r"\$([\d,]+)")
URGENT_RE = re.compile(r"\b(must go|need gone|moving|asap|today only|first come)\b", re.I)

def term_hit(text, term):
    return re.search(r"(?<!\w)" + re.escape(term) + r"s?(?!\w)", text) is not None

def score_post(text, weights, term_delta, blocked, cat_mult):
    text_l = text.lower()
    cat_scores, matched = {}, {}
    for cat, spec in weights["categories"].items():
        s, hits = 0.0, []
        for term, base in spec["terms"].items():
            if term in blocked or not term_hit(text_l, term):
                continue
            adj = base + term_delta.get(term, 0.0)
            if adj <= 0:
                continue
            s += adj
            hits.append(term)
        s = min(s, 6.0) * cat_mult.get(cat, 1.0)
        cat_scores[cat] = round(s, 2)
        matched[cat] = hits
    best = max(cat_scores, key=cat_scores.get)
    expl = 0.0
    for term, base in weights.get("exploratory_terms", {}).items():
        if term not in blocked and term_hit(text_l, term):
            expl += base + term_delta.get(term, 0.0)
    return best, cat_scores[best], matched[best], round(expl, 2)

def fetch_group(gid, min_ts, limit=20):
    cmd = [CLI, "groups", "posts", "--group-id", gid,
           "--sort-by", "NEW_POSTS", "--limit", str(limit)]
    if min_ts:
        cmd += ["--min-timestamp", str(int(min_ts))]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    except Exception as e:
        return [], f"error: {e}"
    if out.returncode != 0:
        return [], (out.stderr or out.stdout)[:200]
    try:
        data = json.loads(out.stdout).get("data", [])
    except Exception:
        return [], "unparseable output"
    return data, None

def fmt_age(created_unix, now):
    h = max(0.0, (now - created_unix) / 3600)
    if h < 1:
        return f"{int((now - created_unix) / 60)} min ago"
    if h < 24:
        return f"{h:.1f} h ago"
    return f"{h / 24:.1f} d ago"

def fmt_time(created_unix):
    return datetime.fromtimestamp(created_unix, tz=timezone.utc) \
        .astimezone(CT).strftime("%Y-%m-%d %H:%M")

def run_fast(window_hours):
    weights = load("weights.json", {})
    groups = load("groups.json", {}).get("active", [])
    feedback = load("feedback-log.json", [])
    term_delta, blocked, cat_mult = feedback_adjustments(feedback)
    now = time.time()
    seen = load("seen.json", {})
    # Prune seen entries older than 30 days so the file stays bounded.
    seen = {k: v for k, v in seen.items()
            if now - v.get("ts", 0) < 30 * 86400}
    state = load("state.json", {})
    pool = load("digest-pool.json", [])
    pool_ids = {c["post_id"] for c in pool}
    watermark = state.get("last_run_unix") or (now - window_hours * 3600)
    fast, popular, uncertain, exploratory = [], [], [], []
    stats = {"groups_ok": 0, "groups_failed": [], "posts_seen": 0,
             "fresh": 0, "asks_skipped": 0, "already_seen": 0}
    bands = weights.get("deal_bands", {})
    ft = weights.get("fast_tier", {})
    for g in groups:
        posts, err = fetch_group(g["id"], watermark)
        if err:
            stats["groups_failed"].append(f"{g['name']}: {err}")
            continue
        stats["groups_ok"] += 1
        for p in posts:
            stats["posts_seen"] += 1
            pid = str(p.get("id"))
            created = p.get("creation_time") or 0
            if pid in seen or created <= watermark:
                stats["already_seen"] += 1
                continue
            stats["fresh"] += 1
            content = p.get("content") or ""
            head = content.strip()[:300]
            is_ask = bool(ASK_RE.search(content.strip())) or (
                bool(ASK_ANYWHERE.search(head))
                and not bool(ASK_EXCLUDE.search(head)))
            if is_ask:
                stats["asks_skipped"] += 1
                seen[pid] = {"group": g["name"], "tier": "ask", "ts": now}
                continue
            if SERVICE_RE.search(head):
                stats.setdefault("services_skipped", 0)
                stats["services_skipped"] += 1
                seen[pid] = {"group": g["name"], "tier": "service", "ts": now}
                continue
            group_free = g.get("kind") == "free"
            m = PRICE_RE.search(content)
            _raw_price = m.group(1).replace(",", "") if m else ""
            price = int(_raw_price) if _raw_price.isdigit() else None
            # A nonzero price overrides incidental "free" wording (free
            # shipping/play) in buy/sell groups; free groups stay free.
            is_free = bool(FREE_RE.search(content)) or group_free
            if price and group_free is False:
                is_free = False
            if is_free:
                price = 0
            cat, cat_score, hits, expl = score_post(content, weights,
                                                    term_delta, blocked, cat_mult)
            reacts = p.get("react_count") or 0
            comments = p.get("comment_count") or 0
            engagement = reacts + comments
            url = p.get("post_url") or \
                f"https://facebook.com/groups/{g['id']}/permalink/{pid}/"
            item = {
                "post_id": pid, "group": g["name"], "url": url,
                "posted": fmt_time(created), "age": fmt_age(created, now),
                "price": price, "is_free": is_free,
                "category": cat if cat_score > 0 else None,
                "category_score": cat_score, "matched_terms": hits[:8],
                "engagement": engagement,
                "snippet": content.replace("\n", " ")[:120],
            }
            seen[pid] = {"group": g["name"], "ts": now}
            is_fast = False
            why = []
            if cat_score >= ft.get("min_category_score", 2) and \
                    (is_free or (price is not None and
                                 price <= bands.get("good", 50))):
                is_fast, why = True, ["very good deal in category" if not is_free
                                      else "free item in category"]
            elif cat_score >= ft.get("strong_match_score", 4) and \
                    price is not None and price <= bands.get("moderate", 150):
                is_fast, why = True, ["strong category match, low price"]
            if URGENT_RE.search(content) and cat_score >= 2:
                why.append("urgent wording")
            if is_fast:
                item["tier"] = "fast"
                item["why"] = why or ["very good deal in category"]
                fast.append(item)
                seen[pid]["tier"] = "fast"
            elif engagement >= weights.get("popularity_threshold", 10):
                item["tier"] = "popular"
                item["why"] = [f"high engagement ({reacts} reacts, {comments} comments)"]
                popular.append(item)
                seen[pid]["tier"] = "popular"
            elif cat_score == weights.get("thresholds", {}).get("uncertain_score", 1):
                item["tier"] = "uncertain"
                item["why"] = ["weak/ambiguous category match"]
                uncertain.append(item)
                seen[pid]["tier"] = "uncertain"
            elif expl >= 1 and cat_score == 0:
                item["tier"] = "exploratory"
                item["why"] = ["just outside the confirmed buckets"]
                exploratory.append(item)
                seen[pid]["tier"] = "exploratory"
            else:
                seen[pid]["tier"] = "below_threshold"
                continue
            if pid not in pool_ids:
                pool.append(item)
                pool_ids.add(pid)
    state["last_run_unix"] = now
    save("seen.json", seen)
    save("state.json", state)
    save("digest-pool.json", pool)
    return fast, popular, uncertain, exploratory, stats, \
        {"term_deltas": term_delta, "blocked": sorted(blocked),
         "cat_mult": cat_mult, "pool_size": len(pool)}

def print_item(it):
    price = "FREE" if it["is_free"] else (
        f"${it['price']}" if it["price"] is not None else "no price listed")
    print(f"- [{it['group']}] {price} | {it['age']} ({it['posted']}) | "
          f"cat: {it['category']} ({it['category_score']}) | "
          f"engagement: {it['engagement']} | why: {'; '.join(it['why'])}")
    print(f"  {it['snippet']}")
    print(f"  {it['url']}")

def run_digest():
    weights = load("weights.json", {})
    pool = load("digest-pool.json", [])
    th = weights.get("thresholds", {})
    by_id = {}
    for it in pool:
        by_id[it["post_id"]] = it
    items = list(by_id.values())
    # Dedupe near-identical listings (same item cross-posted under different
    # post IDs / ZIPs) by normalized title — added 2026-11-03 at Gustavo's
    # request after the same 30 lb dumbbell appeared twice in one digest.
    import re as _re
    seen_titles = set()
    deduped = []
    for it in items:
        key = _re.sub(r"[^a-z0-9]+", " ", (it.get("title") or "").lower()).strip()
        if key and key in seen_titles:
            continue
        if key:
            seen_titles.add(key)
        deduped.append(it)
    items = deduped
    fast = [i for i in items if i["tier"] == "fast"]
    popular = [i for i in items if i["tier"] == "popular"][:th.get("digest_popular_cap", 10)]
    uncertain = [i for i in items if i["tier"] == "uncertain"][:th.get("digest_uncertain_cap", 10)]
    exploratory = [i for i in items if i["tier"] == "exploratory"][:th.get("digest_exploratory_cap", 5)]
    print("=== FACEBOOK GROUPS DAILY DIGEST ===")
    print(f"{len(items)} candidates accumulated since the last digest.\n")
    for title, lst in [("VERY GOOD DEALS / FAST ALERTS", fast),
                       ("POPULAR ITEMS", popular),
                       ("UNCERTAIN MATCHES (tell me yes/no + why)", uncertain),
                       ("EXPLORATORY (just outside your buckets)", exploratory)]:
        print(f"--- {title} ({len(lst)}) ---")
        if not lst:
            print("(none)")
        for it in lst:
            print_item(it)
        print()
    print("Reply yes/no + a short reason per item and I will refine the "
          "fuzzy matcher from your answers.")
    with open(BASE / "digest-history.jsonl", "a") as f:
        f.write(json.dumps({"date": datetime.now(CT).isoformat(),
                            "items": items}) + "\n")
    save("digest-pool.json", [])
    return len(items)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["fast", "digest"], required=True)
    ap.add_argument("--window-hours", type=float, default=24)
    args = ap.parse_args()
    if args.mode == "digest":
        run_digest()
        return
    fast, popular, uncertain, exploratory, stats, fb = run_fast(args.window_hours)
    print("=== FACEBOOK GROUPS FAST SWEEP ===")
    print(f"Groups OK: {stats['groups_ok']}, failed: {stats['groups_failed']}")
    print(f"Posts scanned: {stats['posts_seen']}, fresh: {stats['fresh']}, "
          f"asks skipped: {stats['asks_skipped']}, "
          f"services skipped: {stats.get('services_skipped', 0)}, "
          f"already seen: {stats['already_seen']}")
    print(f"Feedback adjustments active: term deltas={fb['term_deltas']}, "
          f"blocked={fb['blocked']}, category multipliers={fb['cat_mult']}, "
          f"digest pool size={fb['pool_size']}")
    print(f"\n--- FAST ALERTS ({len(fast)}) ---")
    if not fast:
        print("(none — nothing to send)")
    for it in fast:
        print_item(it)
    print(f"\n--- DIGEST CANDIDATES this run: popular {len(popular)}, "
          f"uncertain {len(uncertain)}, exploratory {len(exploratory)} "
          f"(added to the pool for the 09:00 digest) ---")
    for it in popular + uncertain + exploratory:
        print_item(it)

if __name__ == "__main__":
    main()
