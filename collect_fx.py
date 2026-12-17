"""只采集 @poteto 本人写的内容，主贴和她的回复都收，别人的一概不收。

数据源是不需要登录的 FxTwitter 时间线接口，带 cursor 翻页。
每条过滤 author.screen_name，转发（reposted_by 非空）直接丢，因为它们属于原作者。
翻页状态存 state.json，接口报错就停，下次从断点续跑。
"""
import json
import os
import pathlib
import sys
import time
import urllib.parse
import urllib.request

HANDLE = "poteto"
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0"
)
ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "raw" / "poteto.jsonl"
STATE = ROOT / "state.json"
BASE = f"https://api.fxtwitter.com/2/profile/{HANDLE}/statuses?with_replies=true"
PROXY = os.environ.get("POTETO_PROXY", "http://127.0.0.1:7890")  # 空字符串 = 直连（服务器无本机代理）
MAX_PAGES = int(sys.argv[1]) if len(sys.argv) > 1 else 6


def fetch(url: str, tries: int = 3) -> dict:
    handler = urllib.request.ProxyHandler({"https": PROXY, "http": PROXY}) if PROXY else urllib.request.ProxyHandler({})
    opener = urllib.request.build_opener(handler)
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            return json.loads(opener.open(req, timeout=30).read())
        except Exception as e:
            last = e
            time.sleep(3 * (i + 1))
    raise last


def load_seen() -> set[str]:
    if not OUT.exists():
        return set()
    return {
        json.loads(line)["id"]
        for line in OUT.read_text(encoding="utf-8").splitlines()
        if line.strip()
    }


def keep_only_hers(items: list[dict]) -> list[dict]:
    kept = []
    for it in items:
        author = (it.get("author") or {}).get("screen_name", "").lower()
        if author != HANDLE:          # 转发、引用里的别人，全部丢掉
            continue
        if it.get("reposted_by"):     # 她转的别人的东西
            continue
        kept.append(
            {
                "id": it["id"],
                "created_at": it.get("created_at"),
                "text": it.get("text"),
                "url": it.get("url"),
                "is_reply": bool(it.get("replying_to")),
                "replying_to": it.get("replying_to"),
                "media": [m.get("url") for m in (it.get("media") or {}).get("all") or []],
                "quote": (it.get("quote") or {}).get("url"),
                "metrics": {
                    k: it.get(k)
                    for k in ("likes", "replies", "reposts", "quotes", "views")
                },
                "lang": it.get("lang"),
            }
        )
    return kept


def main() -> None:
    seen = load_seen()
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    cursor = state.get("cursor")
    fresh: dict[str, dict] = {}
    pages = 0
    fails = 0
    total_seen = 0

    while pages < MAX_PAGES:
        pages += 1
        url = BASE + ("&cursor=" + urllib.parse.quote(cursor) if cursor else "")
        try:
            data = fetch(url)
        except Exception as e:
            fails += 1
            print(f"第 {pages} 页失败（{fails}）：{e}")
            if fails >= 3:
                break
            continue

        items = data.get("results") or []
        total_seen += len(items)
        for rec in keep_only_hers(items):
            if rec["id"] not in seen and rec["id"] not in fresh:
                fresh[rec["id"]] = rec

        cursor = (data.get("cursor") or {}).get("bottom")
        STATE.write_text(json.dumps({"cursor": cursor}), encoding="utf-8")
        print(f"第 {pages} 页：接口给 {len(items)} 条，留下 {len(fresh)} 条累计")
        if not cursor or not items:
            break
        time.sleep(2.5)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("a", encoding="utf-8") as f:
        for rec in sorted(fresh.values(), key=lambda r: r["created_at"] or ""):
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    all_rows = load_seen() | set(fresh)
    print(f"\n接口共给 {total_seen} 条，其中她的 {len(fresh)} 条新增，库里累计 {len(all_rows)} 条")


if __name__ == "__main__":
    main()
