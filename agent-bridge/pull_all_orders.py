#!/usr/bin/env python3
"""Overnight founding-job pull: ALL years of orders from sister "main" (Hien Anh's account),
in ONE clone + ONE browser session. Reuses make_clone/ORDER_JS/db_counts from
amazon_account_history. Writes per-year JSON to /home/felix/amazon-history-full/
and progress to pull-progress.log. Read-only."""
import json, os, re, shutil, sys, time
sys.path.insert(0, "/home/felix/amazon-tools")
from amazon_account_history import make_clone, SISTERS, ORDER_JS, db_counts
from playwright.sync_api import sync_playwright

OUT = "/home/felix/amazon-history-full"
os.makedirs(OUT, exist_ok=True)
LOG = open(os.path.join(OUT, "pull-progress.log"), "a")

def log(*a):
    print(time.strftime("%H:%M:%S"), *a, file=LOG, flush=True)
    print(*a, flush=True)

root, clone = make_clone(SISTERS["main"])
try:
    log("clone counts before:", db_counts(clone))
    with sync_playwright() as p:
        ctx = p.firefox.launch_persistent_context(
            clone, headless=True, viewport={"width": 1280, "height": 1000})
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto("https://www.amazon.com/", wait_until="domcontentloaded", timeout=90000)
        page.wait_for_timeout(6000)
        m = re.search(r"Hello,?\s*([^<\n]{1,40})", page.content())
        account = m.group(1).strip() if m else None
        log("account:", account)
        if not account or "sign in" in account.lower():
            log("BLOCKED signed_out")
            sys.exit(2)
        for year in range(2026, 2016, -1):
            orders, start = [], 0
            while True:
                url = ("https://www.amazon.com/gp/your-account/order-history"
                       "?startIndex=%d&timeFilter=year-%d" % (start, year))
                page.goto(url, wait_until="domcontentloaded", timeout=90000)
                page.wait_for_timeout(5000)
                batch = page.evaluate(ORDER_JS)
                if not batch:
                    break
                orders.extend(batch)
                start += 10
                if start > 600:
                    log(year, "HIT SAFETY CAP at", start)
                    break
                page.wait_for_timeout(1000)
            with open(os.path.join(OUT, "orders-%d.json" % year), "w") as f:
                json.dump({"account_name": account, "year": year,
                           "orders_found": len(orders), "orders": orders}, f, indent=1)
            log(year, "orders:", len(orders))
        ctx.close()
    log("clone counts after:", db_counts(clone))
    log("PULL_DONE")
finally:
    shutil.rmtree(root, ignore_errors=True)
    LOG.close()
