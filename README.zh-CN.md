# Poteto 提示词库

[English](README.md) | 中文

收集 Lauren Tan（X 上的 [@poteto](https://x.com/poteto)，Grok Bot 团队首席工程师）发布的提示词，逐条保留英文原文，配中文翻译和使用分析。

A curated, annotated Chinese edition of the prompts Lauren Tan publishes on X.

这不是收藏夹。每条都要回答三个问题：它对准哪种失效、为什么有效、换到你的场景怎么改。

这是一个人的阅读库：收集她发布的有用提示词和信息。脚本只负责采集和粗筛，收不收、怎么用由人看，不是必经流水线。

## 里面有什么

**11 条提示词**，一条一个文件，路径 `prompts/<name>.md`，固定四段：原文、译文、它解决什么、怎么迁移。

| 编号 | 条目 | 用途 |
|---|---|---|
| [A01](prompts/delusional-goals.md) | 目标要带点妄想 | 把 agent 顶出局部修补 |
| [A02](prompts/trust-pyramid.md) | 信任倒金字塔 | 决定力气花在哪 |
| [A03](prompts/audit-unstructured-text.md) | 审计无结构文本 | 清理越堆越多的规则文档 |
| [A04](prompts/rageprompt.md) | rageprompt | 压测与并发任务的话术模板 |
| [A05](prompts/music-spec.md) | 音乐生成规格 | 把细节定死，写规格而非许愿 |
| [A06](prompts/learn-new-words.md) | 学新词 | 词量决定需求上限 |
| [A07](prompts/reframe.md) | 教术语，然后重写 | 说不清想要什么时用 |
| [A08](prompts/no-useless-comments.md) | 清理无用注释 | 断掉坏例子的传播链 |
| [A09](prompts/build-your-team.md) | 搭你的团队 | 像带新人一样配 bot |
| [A10](prompts/embrace-the-slop.md) | 拥抱垃圾（先乱后收） | 先群发粗糙原型，再从混乱里挑方向 |
| [A11](prompts/be-empirical.md) | 在提示词里撒 empirical(ly) | 让 agent 拿实证证明结论 |

**10 条心法**，在 [`principles/`](principles/)。不是成品提示词，是判断依据，要用时自己扩写成指令。

全部条目见 [索引](index.md)。

## 怎么读

先看 [怎么读一条](docs/zh-CN/guide/01-how-to-read.md)：四段各管什么，什么算值得抄。

## 收录标准

三条同时满足才收：

1. 对 AI 说 — 主语是 AI，不是读者
2. 可执行 — 能直接粘进对话框
3. 可迁移 — 换掉领域之后仍然成立

只收她本人写的，主贴和她的回复都算。转发、引用里别人的话一律不收。

## 仓库结构

```
prompts/<name>.md        一条提示词一个文件，带 name/description 前言
principles/<name>.md     心法，纯阅读
docs/guide/              上手说明
index.md                 全部条目一览
update.py                增量更新，从时间线顶部拉，按 ID 去重
collect_fx.py            时间线采集，带 cursor
NOTICE.md                版权与归属
LICENSE                  脚本与译文的许可
```

原始时间线存档在本地 `raw/`，不随仓库公开。

## 数据从哪来

X 的公开时间线接口，不需要登录，也不保存任何账号凭据。采集只保留作者是她本人的内容，包括她回复别人的推文。筛选由人判断，脚本只负责预筛。

更新增量跑一条命令，幂等，重复跑不会重复入库：

```
python update.py
```

一次完整跑是 `update.py` 采集 → `screen.py` 粗筛 → 写 [`inbox/`](inbox/) → 有变化才提交并推送。两步都幂等，任何外部调度器都能调；仓内不设调度、不承诺时点。`inbox/` 里只有链接、字数和信号分，没有原文，所以公开仓库里不会出现逐条转载。

## 版权

原文版权归 Lauren Tan 所有。本仓库只做逐段引用、翻译和批注，每条附原帖链接，不替代原帖。详见 [NOTICE.md](NOTICE.md)。

权利人要求下架的条目会立即删除。

## 状态

- 已经整理成条目 21 条，覆盖 2026-05-28 至 2026-12-16
- 原始层 576 条，覆盖 2026-05 至 2026-12-16（早期部分是存档站补的）
- 不再往前回溯，只跑增量
- 计划每月把新增的原始条目过一遍，该收的收进 `prompts/` 或 `principles/`

## 贡献

发现漏掉的帖子，开 issue 附原帖链接。不接受没有链接的转述。
