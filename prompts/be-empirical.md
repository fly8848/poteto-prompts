---
name: be-empirical
description: 当 agent 只给说法或步骤、不拿实证证明结论成立时，在提示词里撒一点 empirical(ly)：be empirical / prove empirically。
source: https://x.com/poteto/status/2127183911050690606
date: 2026-11-29
tags: 实证, 措辞技巧, 验证
---
# A11 在提示词里撒 empirical(ly)

## 原文

```
it’s kind of a cheat code to sprinkle in “empirical(ly)” into your prompts

• be empirical
• prove empirically
```

## 译文

> 在提示词里撒一点“empirical(ly)”算是某种作弊码。
>
> - 要实证（be empirical）
> - 用实证证明（prove empirically）

## 它解决什么

agent 只给说法或步骤，不拿实证证明结论成立。说「验证一下」，它容易回一句「看起来没问题」或「应该可以」；把词换成 `be empirical` / `prove empirically`，等于要求它拿出证据。这是纯措辞层的技巧，换掉领域仍然成立。

## 怎么迁移

把提示词里的「验证一下」改成 `prove empirically`，并配套一个可验证的终点：跑测试、跑基准、给出命令和输出、贴截图或举出反例。只加词不给验收标准，它还是会交一份说法。她另一条 B02 也提到 empirical + formal verification，那条讲判断，这条是可以直接粘的措辞。
