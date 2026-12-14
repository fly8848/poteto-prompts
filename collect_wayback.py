# -*- coding: utf-8 -*-
"""从 Wayback 的 CDX 接口捞她所有被存档的推文地址，解出 ID 和日期。
只输出清单，不发请求给 X，也不改原始层。"""
import json, re, time, urllib.request, urllib.parse, pathlib, datetime, sys

ROOT = pathlib.Path(__file__).resolve().parent
PROXY = "http://127.0.0.1:7890"
opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({"http": PROXY, "https": PROXY}))
opener.addheaders = [("User-Agent", "Mozilla/5.0")]

EPOCH = 1288834974657  # 雪花号纪元


def snowflake_date(sid):
    ms = (int(sid) >> 22) + EPOCH
    return datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc)


def harvest(host, max_pages=8):
    ids, resume = {}, None
    base = ("http://web.archive.org/cdx/search/cdx?url=%s/poteto/status/*"
            "&output=json&fl=original&collapse=urlkey&limit=5000&showResumeKey=true"
            % host)
    for page in range(max_pages):
        url = base + ("&resumeKey=" + urllib.parse.quote(resume) if resume else "")
        try:
            raw = opener.open(url, timeout=90).read().decode("utf-8", "replace")
        except Exception as e:
            print("  第%d页失败 %s" % (page + 1, e))
            break
        try:
            rows = json.loads(raw)
        except Exception:
            # showResumeKey 时尾部会多出空行和 key
            lines = [l for l in raw.strip().splitlines() if l.strip()]
            resume = json.loads(lines[-1]) if lines and lines[-1].startswith('["') else None
            rows = json.loads("\n".join(lines[:-1]) or "[]")
        body = rows[1:] if rows and isinstance(rows[0], list) else rows
        got = 0
        for r in body:
            m = re.search(r"/status/(\d+)", r[0] if isinstance(r, list) else str(r))
            if m:
                ids.setdefault(m.group(1), host)
                got += 1
        print("  第%d页 %d 条（新增 %d）" % (page + 1, len(body), got))
        # resumeKey 在 JSON 模式下是数组末尾的 ["<key>"] 行
        tail = re.findall(r'\["([^"]{8,})"\]\s*$', raw)
        resume = tail[0] if tail else None
        if not resume or got == 0:
            break
        time.sleep(1.5)
    return ids


allids = {}
for h in ("twitter.com", "x.com"):
    print("== %s" % h)
    allids.update(harvest(h))

# 已有的原始层，用来排除重复
have = set()
p = ROOT / "raw" / "poteto.jsonl"
if p.exists():
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.strip():
            try:
                have.add(str(json.loads(line).get("id", "")))
            except Exception:
                pass

rows = []
for sid, host in allids.items():
    try:
        d = snowflake_date(sid)
    except Exception:
        continue
    rows.append((d.strftime("%Y-%m-%d"), sid, host, sid in have))
rows.sort()

(ROOT / "raw").mkdir(exist_ok=True)
with (ROOT / "raw" / "wayback_ids.tsv").open("w", encoding="utf-8") as f:
    for d, sid, host, dup in rows:
        f.write("%s\t%s\t%s\t%s\n" % (d, sid, host, "有" if dup else ""))

print("\n总 ID %d，已在库里 %d，待补 %d" % (len(rows), sum(1 for r in rows if r[3]),
                                        sum(1 for r in rows if not r[3])))
months = {}
for d, sid, host, dup in rows:
    if not dup:
        months[d[:7]] = months.get(d[:7], 0) + 1
print("待补按月份：")
for k in sorted(months):
    print("  %s  %d" % (k, months[k]))
