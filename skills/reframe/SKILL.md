---
name: reframe
description: 知道要什么但说不清时用。让 AI 先教你这个领域的专家词汇，每个词附一个真实项目链接，再用新词重写你的描述。
source: https://x.com/poteto/status/2125029185379008573
date: 2026-11-24（推文）/ skill 正文
tags: 术语, 需求澄清, skill
---
# A07 教术语，然后重写

## 原文

推文部分：

```
you can only prompt what you can imagine

try the new /reframe skill in pstack - for when you know what you want but are struggling to communicate it. works great with /sharpen!
```

skill 正文（本地 `reframe/SKILL.md`）：

```
Teach the operator the expert words for what they are building. Start from their own files, code and description, not a summary.

If their description could name more than one problem, first list the two or three problems it could be, each with the one term that names it and the sign that would tell it apart from the others. Then teach the words for the most likely one and say why you picked it.

1. Give 8 to 12 terms, ranked by how much each would change what gets built. For each, give the word and its meaning in one plain sentence, the part of their description it names, one real project, paper or system that uses it that way, with a link, and what it lets them ask an agent for.
2. Pick 2 or 3 neighboring fields that solved the same shape of problem under other names. For each, say what carries over, where the analogy breaks, and which terms come back.
3. Name what they didn't mention but should care about.
4. Rewrite their description with the new words.

Open every link and confirm it uses the term that way. Cut any citation you can't confirm. No padding.
```

## 译文

> 你只能要到你能想象出来的东西。
>
> 试试 pstack 里新的 `/reframe`，用在「你知道自己要什么但说不清」的时候。配 `/sharpen` 一起用效果很好。

skill 正文：

> 教用户他们正在做的东西的专家词汇。从他们自己的文件、代码和描述出发，不要从摘要出发。
>
> 如果他们的描述可能指不止一个问题，先列出两到三个可能的问题，每个配一个命名它的词，以及一个能把它们区分开的信号。然后教最可能的那个对应的词，并说明你为什么这么判断。
>
> 1. 给 8 到 12 个术语，按「它会多大程度改变最终做出来的东西」排序。每个术语给出：这个词和它的一句白话解释、它对应描述里的哪一部分、一个这样用它的真实项目、论文或系统并附链接、以及这个词能让他们向 agent 要什么。
> 2. 挑 2 到 3 个相邻领域，它们用别的名字解决过同样形状的问题。对每个领域说明：什么可以照搬、类比在哪里断掉、哪些词可以带回来。
> 3. 指出他们没提但应该在意的东西。
> 4. 用这些新词把他们的描述重写一遍。
>
> 每个链接都要打开，确认它确实是那样用这个词的。确认不了的引用一律删掉。不要凑数。

## 它解决什么

大部分人卡住不是不会写提示词，是不知道该要什么。这条把「词穷」变成一个可以执行的动作：先让 AI 判断你缺哪些词，教给你，再用这些词把你的话重写一遍。第 3 步「指出他们没提但应该在意的东西」是整条的杠杆，它补的是盲区，不是措辞。

## 怎么迁移

可以整条照用。要缩小就用它当诊断，只跑第 1 步，拿到词表之后自己去查。第 4 步「用新词重写」一定要保留，那是验证你真的学会了。
