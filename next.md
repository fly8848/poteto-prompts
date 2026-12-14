# 下一步

## 定下来的事

只做增量，不再往前回溯。日期覆盖已经够用：原始层 489 条，2026-05 到 2026-12。

## 已完成

- 采集链路：时间线接口免登录，按作者过滤，主贴和她的回复都收
- 增量命令 `python update.py`，幂等，重复跑不重复入库，连续两页没新的就停
- 成品 16 条：9 条提示词在 `skills/`，7 条心法在 `principles/`
- 结构对齐 pstack：一条一目录，`SKILL.md` 带 name/description 前言
- 仓库可公开，相对链接全部可达

## 待办

1. 每月过一遍新增原始条目，该收的收。判断标准还是那三条：对 AI 说、可执行、可迁移
2. 加 `review/` 月度页：本月新增加一条待复习。这是唯一的消费入口，别当附属品
3. 加同主题去重：一个主题一条主条目，其余记为变体，只留日期和链接
4. 脚本迁到 `tools/`。`collect.py`、`split_library.py`、`backfill.py` 已经用不上，可以删；`collect_wayback.py` 和 `fetch_wayback.py` 留着，以后想补历史还能跑
5. 原始层明年一月切成 `raw/2026.jsonl`
6. 补 `docs/guide/` 第二篇：自己收集。写接口、去重、为什么不能靠 URL 判作者
7. 如果哪天要自动跑，加一个计划任务调 `update.py` 就行，脚本本身已经幂等

## 夜间作业

Paseo schedule `poteto-prompts-nightly`（`c9a2b5a3`），每天 21:30（Asia/Shanghai），脚本在 `C:\Users\flyzh\Project\paseo-jobs\poteto-prompts\poteto-prompts.mjs`。

流程：`update.py` 采集 → `screen.py` 粗筛 → 写 `inbox/` → 有变化才提交并推送。已实跑验证通过（run `9b45319e`）。

约束：provider 用 `doubao` + `bypass_permissions`，因为 `claude` 当前是 disabled。没有远端时报「已提交，未推送」，不报错。手动跑 `node ...poteto-prompts.mjs --dry-run`。

## 已知边界

- 时间线接口的 cursor 有底，大概三百多条就到头。所以历史只能靠存档站补，新内容不受影响
- 存档站的地址里混着她转发的别人推文，URL 的 handle 不等于作者，必须单条核 `author.screen_name`
- 她转发的、引用的别人内容一律不收，引用目标只记 URL
