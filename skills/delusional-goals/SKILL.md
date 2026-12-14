---
name: delusional-goals
description: 当任务是优化、提速或重构时，用一个明显不合理的量级替代「优化一下」，把 agent 顶出局部修补。必须同时给出验收标准，否则会拿到一份吹牛报告。
source: https://x.com/poteto/status/2126754224843473374
date: 2026-11-28
tags: 目标设定, 重构, 验证
---
# A01 目标要带点妄想

## 原文

```
your prompts should feel a little delusional

• make this 100x faster
• delete half the codebase without breaking anything
• turn every bug we've ever fixed into a property test
• find all implicit invariants, formally prove them or find counterexamples
```

## 译文

> 你的提示词应该带点妄想。
>
> - 让这个快 100 倍
> - 删掉一半代码库，什么都不许弄坏
> - 把我们修过的每个 bug 都变成一个属性测试
> - 找出所有隐含不变量，形式化证明它们，或者找出反例

## 它解决什么

说「优化一下」，AI 只做局部修补：压图片、调加载顺序、加缓存。说「快 100 倍」，它被迫先问一句「为什么这个页面要一次拉一万条数据」。大数字的作用不是难为它，是把它顶到另一层去思考。

## 怎么迁移

四条里最通用的是第 1 和第 4 条。换场景时把「快 100 倍」换成一个明显不合理的量级，「不变量」换成你业务里绝不能破的规则。注意配套：光给大数字不给验收标准，它就会交一份吹牛报告。
