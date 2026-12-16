---
name: audit-unstructured-text
description: 当 AGENTS.md、skill、规则文档越堆越多时，逐条审计：能变成代码就删，剩下的用消融实验证明它配得上占用的上下文。
source: https://x.com/poteto/status/2128595523787431957
date: 2026-12-03
tags: 上下文治理, 消融实验, 长提示词
---
# A03 审计无结构文本

> 备注：原帖 1850 字符，此处到第 4 步为止，结尾一段在原始层

## 原文

```
here's a prompt you can try

Audit all unstructured agent-facing text in this repo (AGENTS.md, skills, cursor rules, architecture/spec markdown docs) and replace as much of it as possible with executable code, types, lints, and tests. Then prove empirically what text actually earns its context window.

1. Inventory: list every doc, rule, and skill file, its byte size, and classify each claim into:
   - Restates code or types (delete)
   - Mechanically enforceable (convert into a linter, compiler check, typed API, or test, then delete the prose)
   - Irreducible judgment call (candidate to keep, only if concise)

2. Prune and enforce: move enforceable rules into CI/lints/tests first, delete the dead prose, and shrink root instructions to only what automated checks cannot catch.

3. Run a blinded ablation eval before keeping any remaining instructions/skills:
   - Pick 1 to 2 representative real tasks from this repo with an objective rubric and stress tests.
   - Pre-register a prune rule before running (for example: drop the larger text set unless its median beats the smaller set by at least 2 points).
   - Run 3 fresh isolated replicates per condition on clean commits that differ ONLY in the text under test:
     - A: full current instructions/skills
     - B: domain-only instructions
     - C: minimal root instructions only (0 skills/extra docs)
   - Audit transcripts for leaks (verify which files were actually opened vs just sitting in the system prompt).
   - Grade blinded diffs + built artifacts only (strip branch names, SHAs, and notes) using a separate judge model + automated probe tests.
```

## 译文

> 这里有一条你可以试的提示词。
>
> 审计本仓库里所有面向 agent 的无结构文本（AGENTS.md、skill、cursor 规则、架构与规格文档），尽可能把它们替换成可执行的代码、类型、lint 和测试。然后用实证证明，哪些文字真的配得上它占的那部分上下文窗口。
>
> 1. 盘点。列出每一份文档、规则和 skill 文件及其字节大小，把每条主张归成三类：
>    - 复述代码或类型的（删）
>    - 可以机械强制的（转成 linter、编译器检查、带类型的 API 或测试，然后删掉这段散文）
>    - 不可还原的判断（可以留，但必须简洁）
> 2. 修剪并固化。先把可强制的规则搬进 CI、lint 和测试，删掉死掉的散文，把根指令压缩到只剩自动化检查抓不到的部分。
> 3. 在保留任何剩余指令或 skill 之前，跑一次盲测消融实验：
>    - 从这个仓库里挑 1 到 2 个有客观评分标准和压力测试的真实任务
>    - 开跑前先写下修剪规则（例如：除非大文本组的中位数比小文本组高出至少 2 分，否则砍掉大文本组）
>    - 每个条件在干净的提交上跑 3 次独立重复，这些提交之间唯一的差别就是被测的文本：
>      - A：当前全部指令和 skill
>      - B：只保留领域相关指令
>      - C：只保留最小根指令（0 个 skill、无额外文档）
>    - 审查对话记录，查泄漏，确认哪些文件是真的被打开过，哪些只是躺在系统提示里
>    - 只对盲化后的 diff 和产物打分（去掉分支名、SHA、备注），用一个独立的裁判模型加自动化探针测试

## 它解决什么

大多数人往 AGENTS.md 里加规则，从不删。这条提示词把「加规则」变成了一个需要证据的决策：每条文本要么能变成代码，要么得通过消融实验证明自己有用。第 3 步的设计很讲究，预注册规则、三组对照、盲化打分，是学术实验的做法搬到了工程里。

## 怎么迁移

小项目可以砍掉第 3 步，只做 1 和 2，收益已经很大。要做第 3 步，重点在「预注册」和「盲化」这两个词，少了它们，你自己会给自己找理由。
