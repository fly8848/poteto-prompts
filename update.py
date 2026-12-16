"""增量更新。每次从时间线顶部拉几页，和库里已有的 ID 去重后追加。

不复用 state.json 里的 cursor，因为那个 cursor 已经到底了。每次都从头拉，
靠 ID 去重保证幂等，跑几次结果都一样。
"""
import json
import pathlib
import sys
import time
import urllib.parse

import collect_fx as cf

ROOT = pathlib.Path(__file__).parent
PAGES = int(sys.argv[1]) if len(sys.argv) > 1 else 4


def main() -> None:
    seen = cf.load_seen()
    fresh = {}
    cursor = None
    stale_pages = 0
    ok_pages = 0

    for page in range(1, PAGES + 1):
        url = cf.BASE + ("&cursor=" + urllib.parse.quote(cursor) if cursor else "")
        try:
            data = cf.fetch(url)
        except Exception as e:
            print("第 %d 页失败：%s" % (page, e))
            break

        ok_pages += 1
        items = data.get("results") or []
        hers = cf.keep_only_hers(items)
        added = 0
        for rec in hers:
            if rec["id"] not in seen:
                fresh[rec["id"]] = rec
                added += 1
        print("第 %d 页：%d 条，她的 %d 条，新 %d 条" % (page, len(items), len(hers), added))

        # 连续两页全是旧的，说明已经追平，不必再翻
        stale_pages = stale_pages + 1 if added == 0 else 0
        if stale_pages >= 2 or not items:
            break

        cursor = (data.get("cursor") or {}).get("bottom")
        if not cursor:
            break
        time.sleep(2.5)

    if fresh:
        cf.OUT.parent.mkdir(parents=True, exist_ok=True)
        with cf.OUT.open("a", encoding="utf-8") as f:
            for rec in sorted(fresh.values(), key=lambda r: r.get("created_at") or ""):
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # 一页都没成功 = 上游不可用，必须非零退出：否则夜间任务会安静地"正常"结束。
    if ok_pages == 0:
        print("\n采集失败：0 页成功，上游接口不可用")
        sys.exit(3)

    print("\n新增 %d 条，库里累计 %d 条" % (len(fresh), len(seen) + len(fresh)))
    for rec in sorted(fresh.values(), key=lambda r: r.get("created_at") or ""):
        print("  %s  %s" % (rec.get("created_at", "")[:16], (rec.get("text") or "")[:70].replace("\n", " ")))


if __name__ == "__main__":
    main()
