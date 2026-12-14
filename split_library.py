"""把单文件提示词库拆成分主题文件，并生成索引。

只做搬运，不改写正文。原文块按 ### 编号切分，按映射表落到对应文件。
"""
import json
import pathlib
import re

ROOT = pathlib.Path(r"C:\Users\flyzh\Project\poteto-prompts")
SRC = ROOT / "提示词库.md"

GROUPS = {
    "01-目标与验证.md": ["A01", "A02", "A03"],
    "02-表达与规格.md": ["A05", "A06", "A07"],
    "03-代码库与与团队.md": ["A04", "A08", "A09"],
    "04-心法.md": ["B01", "B02", "B03", "B04", "B05", "B06", "B07"],
}

HEADERS = {
    "01-目标与验证.md": "# 01 目标与验证\n\n怎么定目标，怎么验收结果。\n",
    "02-表达与规格.md": "# 02 表达与规格\n\n怎么把想要的东西说清楚，包括术语和长规格。\n",
    "03-代码库与与团队.md": "# 03 代码库与团队\n\n怎么治理代码库本⾝，怎么把活派给多个 agent。\n",
    "04-心法.md": "# 04 心法\n\n不是成品提示词，是判断依据。要用时自己扩写成指令。\n",
}


def blocks(text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    parts = re.split(r"\n(?=### )", text)
    for p in parts:
        m = re.match(r"### ([AB]\d{2}) ", p)
        if m:
            out[m.group(1)] = p.split("\n---")[0].rstrip()
    return out


def meta(block: str) -> tuple[str, str]:
    title = block.splitlines()[0][4:].strip()
    date = ""
    m = re.search(r"- 日期：(\S+)", block)
    if m:
        date = m.group(1)
    else:
        m2 = re.search(r"- (20\d\d-\d\d-\d\d) ·", block)
        date = m2.group(1) if m2 else ""
    return title, date


def main() -> None:
    text = SRC.read_text(encoding="utf-8")
    bs = blocks(text)
    print("切出条目:", sorted(bs))

    (ROOT / "archive").mkdir(exist_ok=True)
    idx_rows = []

    for fname, ids in GROUPS.items():
        body = [HEADERS[fname]]
        for i in ids:
            if i not in bs:
                print("  缺:", i)
                continue
            body.append("\n" + bs[i] + "\n\n---\n")
            title, date = meta(bs[i])
            idx_rows.append((i, title, date, fname.replace(".md", "")))
        (ROOT / "prompts").mkdir(exist_ok=True)
        (ROOT / "prompts" / fname).write_text("\n".join(body).rstrip() + "\n", encoding="utf-8")
        print("写入", fname, len(ids), "条")

    idx = ["# 索引\n", "| 编号 | 标题 | 日期 | 所在 |", "|---|---|---|---|"]
    for i, t, d, f in sorted(idx_rows):
        idx.append(f"| {i} | {t} | {d} | {f} |")
    (ROOT / "prompts" / "index.md").write_text("\n".join(idx) + "\n", encoding="utf-8")

    SRC.rename(ROOT / "archive" / "提示词库-v1-单文件.md")
    print("单文件已归档，索引 %d 行" % len(idx_rows))


if __name__ == "__main__":
    main()
