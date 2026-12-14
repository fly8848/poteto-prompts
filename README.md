# Poteto 提示词库

收集 Lauren Tan（X 上的 [@poteto](https://x.com/poteto)，Grok Bot 团队首席工程师）发布的提示词，逐条保留英文原文，配中文翻译和使用分析。

A curated, annotated Chinese edition of the prompts Lauren Tan publishes on X.

这不是收藏夹。每条都要回答三个问题：它对准哪种失效、为什么有效、换到你的场景怎么改。

## 里面有什么

**9 条提示词**，一条一个目录，路径 `skills/<name>/SKILL.md`，固定四段：原文、译文、它解决什么、怎么迁移。

| 编号 | 条目 | 用途 |
|---|---|---|
| [A01](skills/delusional-goals/SKILL.md) | 目标要带点妄想 | 把 agent 顶出局部修补 |
| [A02](skills/trust-pyramid/SKILL.md) | 信任倒金字塔 | 决定力气花在哪 |
| [A03](skills/audit-unstructured-text/SKILL.md) | 审计无结构文本 | 清理越堆越多的规则文档 |
| [A04](skills/rageprompt/SKILL.md) | rageprompt | 压测与并发任务的话术模板 |
| [A05](skills/music-spec/SKILL.md) | 音乐生成规格 | 把细节定死，写规格而非许愿 |
| [A06](skills/learn-new-words/SKILL.md) | 学新词 | 词量决定需求上限 |
| [A07](skills/reframe/SKILL.md) | 教术语，然后重写 | 说不清想要什么时用 |
| [A08](skills/no-useless-comments/SKILL.md) | 清理无用注释 | 断掉坏例子的传播链 |
| [A09](skills/build-your-team/SKILL.md) | 搭你的团队 | 像带新人一样配 bot |

**7 条心法**，在 [`principles/`](principles/)。不是成品提示词，是判断依据，要用时自己扩写成指令。

全部条目见 [索引](index.md)。

## 怎么读

先看 [怎么读一条](docs/guide/01-怎么读.md)：四段各管什么，什么算值得抄。

## 收录标准

三条同时满足才收：

1. 对 AI 说 — 主语是 AI，不是读者
2. 可执行 — 能直接粘进对话框，或能写成 skill
3. 可迁移 — 换掉领域之后仍然成立

只收她本人写的，主贴和她的回复都算。转发、引用里别人的话一律不收。

## 仓库结构

```
skills/<name>/SKILL.md   一条提示词一个目录，带 name/description 前言
principles/<name>.md     心法，纯阅读
docs/guide/              上手说明
index.md                 全部条目一览
.claude-plugin/          插件清单，装上即可让 agent 检索到这些条目
collect_fx.py            采集：公开时间线接口，按作者过滤
backfill.py              历史回溯，分轮续跑
split_library.py         早期的单文件拆分脚本
NOTICE.md                版权与归属
LICENSE                  脚本与译文的许可
```

原始时间线存档在本地 `raw/`，不随仓库公开。

## 数据从哪来

X 的公开时间线接口，不需要登录，也不保存任何账号凭据。采集只保留作者是她本人的内容。筛选由人判断，脚本只负责预筛。

## 版权

原文版权归 Lauren Tan 所有。本仓库只做逐段引用、翻译和批注，每条附原帖链接，不替代原帖。详见 [NOTICE.md](NOTICE.md)。

权利人要求下架的条目会立即删除。

## 状态

- 已整理 16 条，覆盖 2026-10-09 至 2026-12-14
- 历史回溯进行中，目标回到 2026-01-01
- 计划每月追加一次

## 贡献

发现漏掉的帖子，开 issue 附原帖链接。不接受没有链接的转述。
