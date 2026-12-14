"""抓取 @poteto 的最新推文，按 id 去重后追加到 raw/all.jsonl。

两段式：Playwright 只负责拿到时间线上有哪些推文 id，正文和时间戳交给 FxTwitter 复核。
Playwright 启动的浏览器不继承系统代理，所以代理要显式传。
"""
import json
import pathlib
import re
import sys
import time
import urllib.request

from playwright.sync_api import sync_playwright

HANDLE = "poteto"
PROXY = "http://127.0.0.1:7890"
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0"
)
OUT = pathlib.Path(__file__).parent / "raw" / "all.jsonl"
LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 15


def load_seen() -> set[str]:
    if not OUT.exists():
        return set()
    return {
        json.loads(line)["id"]
        for line in OUT.read_text(encoding="utf-8").splitlines()
        if line.strip()
    }


def enrich(tweet_id: str) -> dict | None:
    url = f"https://api.fxtwitter.com/{HANDLE}/status/{tweet_id}"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            t = json.loads(r.read().decode())["tweet"]
    except Exception as e:  # 单个失败不影响整批
        print(f"  取正文失败 {tweet_id}: {e}")
        return None
    media = [
        m.get("url")
        for m in (t.get("media") or {}).get("all") or []
        if m.get("url")
    ]
    return {
        "id": t["id"],
        "url": t.get("url"),
        "created_at": t.get("created_at"),
        "lang": t.get("lang"),
        "text": t.get("text"),
        "author": (t.get("author") or {}).get("screen_name"),
        "media": media,
        "quote": ((t.get("quote") or {}).get("url")),
        "metrics": {
            k: t.get(k) for k in ("likes", "replies", "reposts", "quotes", "views")
        },
        "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
    }


def timeline_ids(limit: int) -> list[str]:
    ids: list[str] = []
    with sync_playwright() as p:
        browser = p.chromium.launch(
            channel="msedge", headless=True, proxy={"server": PROXY}
        )
        ctx = browser.new_context(
            locale="en-US",
            viewport={"width": 1280, "height": 900},
            user_agent=UA,
        )
        page = ctx.new_page()
        page.goto(f"https://x.com/{HANDLE}", timeout=45000, wait_until="domcontentloaded")
        page.wait_for_timeout(5000)

        stale = 0
        for _ in range(10):
            hrefs = page.locator('a[href*="/status/"]').evaluate_all(
                "els => els.map(e => e.getAttribute('href'))"
            )
            for h in hrefs:
                m = re.match(rf"/{HANDLE}/status/(\d+)", h or "", re.I)
                if m and m.group(1) not in ids:
                    ids.append(m.group(1))
            if len(ids) >= limit:
                break
            before = len(ids)
            page.mouse.wheel(0, 2400)
            page.wait_for_timeout(1800)
            stale = stale + 1 if len(ids) == before else 0
            if stale >= 3:
                break
        browser.close()
    return ids[:limit]


def main() -> None:
    seen = load_seen()
    fresh = []
    for tweet_id in timeline_ids(LIMIT):
        if tweet_id in seen:
            continue
        rec = enrich(tweet_id)
        if rec:
            fresh.append(rec)
        time.sleep(0.6)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("a", encoding="utf-8") as f:
        for rec in fresh:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    print(f"时间线上取到 {len(fresh) + 0} 条新推文，入库 {len(fresh)} 条，累计 {len(seen) + len(fresh)} 条")
    for rec in fresh:
        head = (rec["text"] or "").replace("\n", " / ")[:66]
        print(f'{(rec["created_at"] or "")[:22]:24} {rec["id"]}  {head}')


if __name__ == "__main__":
    main()
