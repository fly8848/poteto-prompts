# -*- coding: utf-8 -*-
"""粗筛：从原始层里挑出可能值得收录的条目，写进 inbox/。

只输出链接和信号分，不输出原文。原文留在本地 raw/，公开仓库里不进正文。
已经写进 inbox 的不再重复写，所以这个脚本是幂等的。
"""
import datetime
import email.utils
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
RAW = ROOT / "raw" / "poteto.jsonl"
INBOX = ROOT / "inbox"
SKILLS = ROOT / "skills"
PRINCIPLES = ROOT / "principles"

SIGNALS = [
    (re.compile(r"\bprompt", re.I), "prompt", 2),
    (re.compile(r"^\s*•", re.M), "bullet", 2),
    (re.compile(r"^\s*\d\.\s", re.M), "numbered", 1),
    (re.compile(r"```"), "code", 1),
    (re.compile(r"\b(agents?|bots?|skills?)\b", re.I), "agent", 1),
    (re.compile(r"\s/[a-z][a-z-]{2,}"), "slashcmd", 1),
]

HEAD = ("# {m} 待筛选\n\n"
        "粗筛候选，按信号分排序。分数只表示「像不像提示词」，不是结论。\n"
        "原文在本地 `raw/`，不入库。\n\n"
        "| 日期 | 原帖 | 字数 | 分 | 信号 |\n|---|---|---|---|---|\n")


def load_jsonl(path):
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            try:
                out.append(json.loads(line))
            except Exception:
                pass
    return out


def known_links():
    links = set()
    for p in list(SKILLS.glob("*/SKILL.md")) + list(PRINCIPLES.glob("*.md")):
        links.update(re.findall(r"x\.com/poteto/status/(\d+)",
                                p.read_text(encoding="utf-8")))
    return links


def screened():
    ids = set()
    if INBOX.exists():
        for p in INBOX.glob("*.md"):
            ids.update(re.findall(r"status/(\d+)", p.read_text(encoding="utf-8")))
    return ids


def score(text):
    t = text or ""
    hit, total = [], 0
    for pat, name, w in SIGNALS:
        if pat.search(t):
            hit.append(name)
            total += w
    if len(re.sub(r"https?://\S+", "", t).strip()) < 60:
        total -= 3
    if len(t) >= 280:
        total += 1
    return total, hit


def when(rec):
    try:
        return email.utils.parsedate_to_datetime(rec.get("created_at") or "")
    except Exception:
        return None


def main():
    rows = load_jsonl(RAW)
    skip = known_links() | screened()
    groups = {}
    for r in rows:
        sid = str(r.get("id", ""))
        if not sid or sid in skip:
            continue
        s, hit = score(r.get("text") or "")
        if s < 3:
            continue
        d = when(r)
        key = "%04d-%02d" % (d.year, d.month) if d else "unknown"
        groups.setdefault(key, []).append(
            (s, sid, len(r.get("text") or ""), hit, d.strftime("%m-%d") if d else ""))

    if not groups:
        print("无新候选")
        return

    INBOX.mkdir(exist_ok=True)
    total = 0
    for key, items in sorted(groups.items()):
        path = INBOX / (key + ".md")
        head = path.read_text(encoding="utf-8") if path.exists() else HEAD.format(m=key)
        items.sort(key=lambda x: (-x[0], x[1]))
        lines = ["| %s | [%s](https://x.com/poteto/status/%s) | %d | %d | %s |"
                 % (d, sid, sid, ln, s, " ".join(hit))
                 for s, sid, ln, hit, d in items]
        path.write_text(head.rstrip("\n") + "\n" + "\n".join(lines) + "\n",
                        encoding="utf-8")
        total += len(items)
        print("%s：%d 条" % (key, len(items)))
    print("写入候选 %d 条" % total)


if __name__ == "__main__":
    main()
