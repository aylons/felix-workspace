#!/usr/bin/env python3
"""amazon_account_history — pull Amazon account history (orders / returns / transactions)
from a Firefox sister profile on bruno-home, via a disposable clone + Playwright Firefox.

Authored by Felix 2026-11-09/10 for Gustavo Bruno (Amazon Return Policy settlement founding job).
Design rules (hard):
  - NEVER open a sister profile directly. Always: sister -> disposable clone -> run -> delete clone.
  - NEVER use stock VPS Firefox 159 on these profiles (140-ESR profiles; 159 wipes their DBs).
    Renderer = Playwright's Firefox build in /home/felix/tools-venv.
  - Verify clone DB counts (cookies/places) BEFORE and AFTER the run; report both.
  - Read-only: no carts, purchases, returns initiated, or account changes.
  - If the profile has no Amazon session, emit {"blocked": true, "reason": "signed_out"}.

Usage (run ON bruno-home as felix):
  amazon_account_history.py session      [--sister main]
  amazon_account_history.py orders       [--sister main] [--year 2025] [--max-pages 30] [--out DIR]
  amazon_account_history.py returns      [--sister main] [--out DIR]
  amazon_account_history.py transactions [--sister main] [--max-pages 6] [--out DIR]
Outputs JSON on stdout and (with --out) writes <cmd>.json into DIR.
Verified live 2026-11-10 against sister "main" (account: Hien-Anh).
"""
import argparse, json, os, re, shutil, sqlite3, subprocess, time

SISTERS = {
    "main": "/home/aylons/firefox-profiles/main",
    "capitalone": "/home/aylons/firefox-profiles/capitalone",
}

def db_counts(profile):
    out = {}
    for name, db, table in (("cookies", "cookies.sqlite", "moz_cookies"),
                            ("places", "places.sqlite", "moz_places")):
        try:
            con = sqlite3.connect("file:%s?mode=ro" % os.path.join(profile, db), uri=True)
            out[name] = con.execute("SELECT COUNT(*) FROM %s" % table).fetchone()[0]
            con.close()
        except Exception as e:
            out[name] = "error:%s" % e
    return out

def make_clone(sister_path):
    import tempfile
    clone_root = tempfile.mkdtemp(prefix="aah-clone-", dir="/home/felix/firefox-clones")
    clone = os.path.join(clone_root, "profile")
    subprocess.run(["sudo", "-n", "cp", "-a", sister_path, clone], check=True)
    subprocess.run(["sudo", "-n", "chown", "-R", "felix:felix", clone], check=True)
    for f in ("lock", ".parentlock"):
        p = os.path.join(clone, f)
        if os.path.exists(p):
            os.remove(p)
    return clone_root, clone

ORDER_JS = """
() => {
  const cards = [...document.querySelectorAll('.order-card, .a-box-group.order')];
  return cards.map(c => {
    const t = c.innerText || '';
    const idm = t.match(/\\d{3}-\\d{7}-\\d{7}/);
    const dm = t.match(/ORDER PLACED\\n([A-Z][a-z]+ \\d{1,2}, \\d{4})/);
    const tm = t.match(/\\nTOTAL\\n\\$([\\d,]+\\.\\d{2})/);
    const sm = t.match(/\\n(Delivered [A-Z][a-z]+ \\d{1,2}|Arriving [^\\n]{1,30}|Shipped[^\\n]{0,30}|Cancelled|Refund issued[^\\n]{0,30})/);
    const titles = [...c.querySelectorAll('a[href*="/dp/"], a[href*="/gp/product/"]')]
      .map(a => (a.innerText || '').trim()).filter(x => x.length > 3);
    return {order_id: idm ? idm[0] : null, placed: dm ? dm[1] : null,
            total: tm ? tm[1] : null, status: sm ? sm[1] : null,
            titles: [...new Set(titles)], text: t.slice(0, 900)};
  }).filter(o => o.order_id);
}
"""

TXN_RE = re.compile(
    r"([A-Z][a-z]{2} \d{1,2}, \d{4})\u00b7([^\n]+)\n([^\n]+)\nOrder #(\S+)\n([+-]\$[\d,]+\.\d{2})\n(\w+)")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["session", "orders", "returns", "transactions"])
    ap.add_argument("--sister", default="main", choices=list(SISTERS))
    ap.add_argument("--year", type=int)
    ap.add_argument("--max-pages", type=int, default=30)
    ap.add_argument("--out")
    args = ap.parse_args()

    from playwright.sync_api import sync_playwright

    result = {"cmd": args.cmd, "sister": args.sister,
              "started": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    clone_root, clone = make_clone(SISTERS[args.sister])
    try:
        result["clone_counts_before"] = db_counts(clone)
        with sync_playwright() as p:
            ctx = p.firefox.launch_persistent_context(
                clone, headless=True, viewport={"width": 1280, "height": 1000})
            page = ctx.pages[0] if ctx.pages else ctx.new_page()

            def goto(url, wait=6000):
                page.goto(url, wait_until="domcontentloaded", timeout=90000)
                page.wait_for_timeout(wait)

            goto("https://www.amazon.com/")
            m = re.search(r"Hello,?\s*([^<\n]{1,40})", page.content())
            account = (m.group(1).strip() if m else None)
            result["account_name"] = account
            if not account or "sign in" in account.lower():
                result["blocked"] = True
                result["reason"] = "signed_out"
                ctx.close()
                result["clone_counts_after"] = db_counts(clone)
                result["finished"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
                print(json.dumps(result, indent=1))
                return

            if args.cmd == "session":
                result["signed_in"] = True

            elif args.cmd == "orders":
                orders, pages, start = [], 0, 0
                while pages < args.max_pages:
                    url = "https://www.amazon.com/gp/your-account/order-history?startIndex=%d" % start
                    if args.year:
                        url += "&timeFilter=year-%d" % args.year
                    goto(url)
                    batch = page.evaluate(ORDER_JS)
                    if not batch:
                        break
                    orders.extend(batch)
                    pages += 1
                    start += 10
                    page.wait_for_timeout(1200)
                result["orders"] = orders
                result["coverage"] = {"year": args.year, "pages_walked": pages,
                                      "orders_found": len(orders),
                                      "complete": pages < args.max_pages}

            elif args.cmd == "returns":
                goto("https://www.amazon.com/gp/orc/returns", wait=8000)
                result["final_url"] = page.url
                text = page.inner_text("body")
                result["page_text"] = text[:20000]
                result["order_ids_on_page"] = sorted(
                    set(re.findall(r"\d{3}-\d{7}-\d{7}", text)) - {"123-1234567-1234567"})

            elif args.cmd == "transactions":
                rows, seen, rounds = [], set(), 0
                goto("https://www.amazon.com/cpe/yourpayments/transactions", wait=8000)
                while rounds < args.max_pages:
                    text = page.inner_text("body")
                    for mm in TXN_RE.finditer(text):
                        key = (mm.group(1), mm.group(4), mm.group(5), mm.group(6))
                        if key in seen:
                            continue
                        seen.add(key)
                        rows.append({"date": mm.group(1), "merchant": mm.group(2).strip(),
                                     "payment_method": mm.group(3).strip(),
                                     "order_id": mm.group(4), "amount": mm.group(5),
                                     "status": mm.group(6)})
                    rounds += 1
                    before = len(rows)
                    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    page.wait_for_timeout(4000)
                    if len(rows) == before and rounds > 1:
                        break
                result["transactions"] = rows
                result["coverage"] = {"scroll_rounds": rounds, "rows_found": len(rows),
                                      "complete": rounds < args.max_pages}
            ctx.close()
        result["clone_counts_after"] = db_counts(clone)
    finally:
        shutil.rmtree(clone_root, ignore_errors=True)
    result["finished"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    if args.out:
        os.makedirs(args.out, exist_ok=True)
        with open(os.path.join(args.out, args.cmd + ".json"), "w") as f:
            json.dump(result, f, indent=1)
    print(json.dumps(result, indent=1)[:6000])

if __name__ == "__main__":
    main()
