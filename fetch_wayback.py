"""按 ID 逐条回补。存档站给的是地址清单，里面混着她转发的别人的推文，
所以每条都要单独查作者，只留 screen_name 是她本人的。
已处理过的 ID 记在 raw/wayback_done.txt，中断可续。
"""
import json
import pathlib
import sys
import time
import urllib.request

HANDLE = "poteto"
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0"
)
ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "raw" / "poteto.jsonl"
IDS = ROOT / "raw" / "wayback_ids.tsv"
DONE = ROOT / "raw" / "wayback_done.txt"
LOG = ROOT / "wayback_fetch.log"
PROXY = "http://127.0.0.1:7890"
MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 100000


def say(msg):
    line = time.strftime("%H:%M:%S") + "  " + msg
    print(line, flush=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def fetch(url, tries=3):
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({"https": PROXY, "http": PROXY}))
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            return json.loads(opener.open(req, timeout=30).read())
        except Exception as e:
            last = e
            if "404" in str(e):
                raise
            time.sleep(2 * (i + 1))
    raise last


def to_rec(it):
    return {
        "id": it["id"],
        "created_at": it.get("created_at"),
        "text": it.get("text"),
        "url": it.get("url"),
        "is_reply": bool(it.get("replying_to")),
        "replying_to": it.get("replying_to"),
        "media": [m.get("url") for m in (it.get("media") or {}).get("all") or []],
        "quote": (it.get("quote") or {}).get("url"),
        "metrics": {k: it.get(k) for k in
                    ("likes", "replies", "reposts", "quotes", "views")},
        "lang": it.get("lang"),
    }


def load_ids(path):
    if not path.exists():
        return set()
    return {l.strip() for l in path.read_text(encoding="utf-8").splitlines() if l.strip()}


def main():
    have = set()
    if OUT.exists():
        for line in OUT.read_text(encoding="utf-8").splitlines():
            if line.strip():
                have.add(json.loads(line)["id"])
    done = load_ids(DONE)

    cand = []
    for line in IDS.read_text(encoding="utf-8").splitlines():
        parts = line.split("\t")
        if len(parts) < 2:
            continue
        date, sid = parts[0], parts[1]
        if sid in have or sid in done:
            continue
        cand.append((date, sid))
    cand.sort()

    say("待查 %d 条，库里已有 %d 条" % (len(cand), len(have)))
    kept, gone, other, fail_run = 0, 0, 0, 0
    buf = []

    for n, (date, sid) in enumerate(cand[:MAX], 1):
        try:
            data = fetch("https://api.fxtwitter.com/%s/status/%s" % (HANDLE, sid))
            tw = data.get("tweet") or {}
            author = (tw.get("author") or {}).get("screen_name", "").lower()
            if author == HANDLE and not tw.get("reposted_by"):
                buf.append(to_rec(tw))
                kept += 1
            else:
                other += 1
            fail_run = 0
        except Exception as e:
            if "404" in str(e):
                gone += 1
                fail_run = 0
            else:
                fail_run += 1
                if fail_run >= 6:
                    say("连续失败，停在第 %d 条：%s" % (n, e))
                    break
                time.sleep(10)
                continue
        done.add(sid)
        if n % 40 == 0:
            say("第 %d/%d 条：她的 %d，别人的 %d，已删 %d"
                % (n, len(cand), kept, other, gone))
            with OUT.open("a", encoding="utf-8") as f:
                for r in sorted(buf, key=lambda r: r["created_at"] or ""):
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
            buf = []
            DONE.write_text("\n".join(sorted(done)), encoding="utf-8")
        time.sleep(0.45)

    if buf:
        with OUT.open("a", encoding="utf-8") as f:
            for r in sorted(buf, key=lambda r: r["created_at"] or ""):
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    DONE.write_text("\n".join(sorted(done)), encoding="utf-8")
    total = len(have) + kept
    say("本轮结束：新增她本人 %d 条，别人 %d 条，已删 %d 条 | 库里 %d 条"
        % (kept, other, gone, total))


if __name__ == "__main__":
    main()
