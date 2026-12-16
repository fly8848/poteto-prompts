---
name: no-useless-comments
description: 代码库里出现解释临时绕法的注释时用。注释会被下一个 agent 当规范复制，要么靠重构消除，要么变成测试。
source: https://x.com/poteto/status/2110149626133438732
date: 2026-10-13
tags: 代码库治理, 多 agent 派活
---
# A08 清理无用注释

## 原文

```
ban and delete most if not all code comments!

agents love copying what already exists. a seemingly harmless comment explaining some temporary workaround is one of the worst viruses you can have in your codebase. like a weed it'll spread quickly as a tool for agents to quickly get their job done. before you know it, your codebase is overrun with hacks and stale comments. just one more workaround bro

you can use pstack's /no-comments skill as a weedkiller. it'll seek out useless comments while keeping the ones that actually should exist (like explaining a browser quirk), and figure out how to solve them on a first principles basis

here's a prompt you can try asking @bot:

create a project agent that uses /poteto-mode to spawn a /swarm to use /no-comments and identify useless code comments we can prune in my repo. come back with a high level plan of which of these workarounds would be best solved by refactoring and which we can straight up delete
```

## 译文

> 禁掉并删掉大部分、最好是全部代码注释。
>
> agent 喜欢照抄已经存在的东西。一条看起来无害的注释，解释某个临时绕法，是你代码库里最糟糕的病毒之一。它像杂草一样扩散得很快，因为 agent 会拿它当快速交差的工具。不知不觉，你的代码库就满是 hack 和陈旧注释。再来一个绕法吧兄弟。
>
> 你可以用 pstack 的 `/no-comments` 当除草剂。它会找出没用的注释，同时保留那些确实该存在的（比如解释某个浏览器怪癖），并基于第一性原理想清楚怎么真正解决。
>
> 这里有一条你可以让 bot 去做的提示词：
>
> 建一个 project agent，用 `/poteto-mode` 起一个 `/swarm`，跑 `/no-comments`，找出我仓库里可以剪掉的无用注释。回来给我一份高层计划，说明哪些绕法最好靠重构解决，哪些可以直接删。

## 它解决什么

注释的问题不在于占空间，在于它会被下一个 agent 当成「既有规范」。一条临时注释就是一个被复制的坏例子。这条提示词的聪明处在于把清理拆成两件事：哪些靠重构解决，哪些直接删。先分类再动手。

## 怎么迁移

最后那段派活指令可以直接用，把 `/no-comments` 换成你想要的检查项（比如「重复代码」「过期 TODO」），其余结构不动。
