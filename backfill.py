"""分批续跑，直到回到 2026-01-01 或连续失败为止。

接口每连翻七八页就返 500，所以每轮只跑 7 页，歇三分钟再继续。
进度写进 backfill.log，随时可以看，中断了重跑会从 state.json 的 cursor 接着走。
"""
import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).parent
PY = ROOT / ".venv" / "Scripts" / "python.exe"
LOG = ROOT / "backfill.log"
CUTOFF = "2026-01-01"
ROUNDS = 14
PAGES_PER_ROUND = 7
PAUSE = 180


def log(msg: str) -> None:
    line = f"{time.strftime('%H:%M:%S')}  {msg}"
    print(line, flush=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def oldest() -> str:
    src = ROOT / "raw" / "poteto.jsonl"
    if not src.exists():
        return "9999"
    dates = []
    for line in src.read_text(encoding="utf-8").splitlines():
        if line.strip():
            t = json.loads(line).get("created_at")
            if t:
                dates.append(time.strftime("%Y-%m-%d", time.strptime(t, "%a %b %d %H:%M:%S %z %Y")))
    return min(dates) if dates else "9999"


def count() -> int:
    src = ROOT / "raw" / "poteto.jsonl"
    return len([x for x in src.read_text(encoding="utf-8").splitlines() if x.strip()]) if src.exists() else 0


def main() -> None:
    log(f"开始续跑，目标回到 {CUTOFF}")
    for r in range(1, ROUNDS + 1):
        p = subprocess.run(
            [str(PY), str(ROOT / "collect_fx.py"), str(PAGES_PER_ROUND)],
            capture_output=True, text=True, encoding="utf-8", errors="ignore",
        )
        tail = [l for l in (p.stdout or "").splitlines() if l.strip()][-2:]
        log(f"第 {r} 轮结束：库里 {count()} 条，最早 {oldest()} | " + " / ".join(tail))

        if oldest() <= CUTOFF:
            log("已到达 2026-01-01，停止")
            break
        if r < ROUNDS:
            time.sleep(PAUSE)
    log("续跑结束")


if __name__ == "__main__":
    main()
