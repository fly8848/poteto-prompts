---
name: trust-pyramid
description: 当 agent 的产出不可信，或要决定把力气花在哪时，按「代码库 > 静态分析 > 散文 > 人工审查」排序，越靠前越确定、越省 token。
source: https://x.com/poteto/status/2111133080526495985
date: 2026-10-16
tags: 验收, 环境设计, 可执行指令
---
# A02 信任倒金字塔

## 原文

```
how do you trust your agents' work more? copy this post/link and give it to your @bot or agent!

1. codebase improvements: this is just good software engineering - better architecture, stronger types and invariants, clear boundaries. agents love to copy what exists and take the shortest path, so make the easy thing the right thing. categorically eliminate problems through code and you won't need to think about it again.
2. static analysis: lint rules, tests, CI, verification (eg TLA+). very token efficient ways to catch issues ahead of time.
3. prose: comments, rules, AGENTS.md, skills - anything that can't be enforced and requires agent judgment. use it minimally, but do use /create-verification-skill.
4. human review: the hardest to scale. at the rate agents land code, it's pretty much impossible to thoroughly review every PR, so spend that effort on the highest leverage point, designing an environment where agents do the right thing by default.

this forms an inverse pyramid: you want most of your effort at the top, least at the bottom. codebase improvements are deterministic, making it more token efficient, and lets you sleep more soundly at night.

install https://github.com/cursor/plugins/tree/main/pstack and create a new Project:
1. look through my slack/chat messages and code review comments where i've given feedback on PRs, code, architecture
2. use /recall on my past transcripts to learn how i steer agents
3. /poteto-mode use /correct and /architect on past commits to find the most common pitfalls agents fall into, then propose a plan to rearchitect the code i own so it's more agent friendly. answer open questions with prototyping rather than defer to me, and back the plan with real data.
4. before you begin, use /sharpen + /in-your-own-words and confirm this
```

## 译文

> 怎么才能更信任 agent 的产出？把这条帖子或链接复制给你的 bot 或 agent。
>
> 1. 代码库改进。这就是好的软件工程本身，更好的架构、更强的类型和不变量、清晰的边界。agent 喜欢照抄已存在的东西，也喜欢走最短路径，所以要让「容易的路」就是「正确的路」。用代码把某类问题从根上消灭，你就不用再想它。
> 2. 静态分析。lint 规则、测试、CI、验证（比如 TLA+）。这是提前发现问题最省 token 的方式。
> 3. 散文。注释、规则、AGENTS.md、skill，凡是无法强制执行、需要 agent 判断的东西。少用，但 `/create-verification-skill` 要用。
> 4. 人工审查。最难规模化。agent 提交代码的速度下，逐份仔细看 PR 基本不可能，所以要把力气花在杠杆最高的地方：设计一个让 agent 默认做对的环境。
>
> 这构成一个倒金字塔。大部分力气花在最上层，最少的放在最下层。代码库改进是确定性的，也更省 token，还能让你晚上睡得踏实。
>
> 装上 pstack，然后新建一个 Project：
>
> 1. 翻我的 slack 和聊天记录，以及我在 PR、代码、架构上留下反馈的评审评论
> 2. 用 `/recall` 读我过去的记录，学我是怎么驾驭 agent 的
> 3. 用 `/poteto-mode`，对历史提交跑 `/correct` 和 `/architect`，找出 agent 最常掉进去的坑，然后给我一个计划，把我负责的代码重构成对 agent 更友好的样子。开放问题用做原型来回答，不要甩回给我，计划要有真实数据支撑
> 4. 开始之前，先用 `/sharpen` 和 `/in-your-own-words` 把这段提示词跟我确认一遍

## 它解决什么

它回答的是「怎么让 agent 的产出可信」，而且给出了一个可执行的排优先级方法。核心判断很反直觉：最不该花力气的是人工审查，因为它没法规模化；最该花的是改代码库，因为它是确定性的。

## 怎么迁移

前半段是观点，后半段才是提示词。要用就直接用后半段那四步，把「我的 slack / PR 评论」换成你手头真实的语料来源。如果你没有 pstack，把斜杠命令换成等价的自然语言，比如 `/poteto-mode` 就写「按严格工程标准来」。
