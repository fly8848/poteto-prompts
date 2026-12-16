---
name: embrace-the-slop
description: 卡在默认方案里时用。让 agent 先群发一批远离常规的粗糙原型，再从混乱里挑出奇怪的、值得精修的方向。
source: https://x.com/poteto/status/2132991639727849748
date: 2026-12-16
tags: 原型探索 / 设计空间 / 多 agent / 熵
---
# A10 embrace the slop

## 原文

```
embrace the slop

there is a style of painting called speedpainting, where artists sometimes throw some random strokes on a canvas, usually with a palette knife or a large brush, in order to create entropy and find some interesting shapes that emerge from that chaos. they then look at those shapes and develop and refine them into something more interesting, like a sci-fi landscape

it's one of my favorite ways to use agents too. ask them to swarm on a few prototypes and variations for whatever you're making: architecture, character designs, UI layouts, etc

if you want maximum entropy you can try

"list the 10 most common ways people design [X] and ignore all of them. Build 5 rough throwaway prototypes as far from those defaults and from each other as possible, behind one switcher, so I can mine the weird ones and refine what works."

or rageprompting with random words might also do the trick

https://www.youtube.com/watch?v=QDPcSuLe73g
```

## 译文

> 拥抱垃圾（先乱后收）。
>
> 有种画法叫速涂（speedpainting）：画家有时用调色刀或大刷子在画布上随便抹几笔，制造混乱和熵，再从混沌里冒出的形状中找有意思的，比如一片科幻风景，然后把它们发展、精修成更完整的东西。
>
> 这也是我最喜欢的用 agent 的方式之一。不管你在做什么（架构、角色设计、UI 布局等），让它们群发一批原型和变体。
>
> 想要最大熵，可以试这句：
>
> “列出人们设计 [X] 时最常见的 10 种做法，然后全部忽略。做 5 个粗糙的一次性原型，离这些默认值越远越好，彼此之间也越远越好，放在同一个切换器后面，让我从奇怪的那些里挑，再精修能用的。”
>
> 或者用随机词 rageprompting 也可能管用。
>
> https://www.youtube.com/watch?v=QDPcSuLe73g

## 它解决什么

大部分 agent 默认会给出最平均、最稳妥的方案，结果无聊且趋同。这条把“发散”变成可执行的动作：先用“避开最常见的 10 种做法”强制造熵，再用一个切换器让粗糙原型并排呈现，最后人来挑奇怪的形状去精修。先乱后收，比让模型一步到位想“最好的设计”更容易撞出意外的好点子。

## 怎么迁移

任何开放设计都适用：架构方案、界面布局、命名、角色/视觉设计、文案方向。把 [X] 换成你的对象，保留“列 10 个默认做法并全部忽略”和“5 个粗糙一次性原型 + 一个切换器”这两个结构；原型要够糙，别让 agent 提前精修。人工挑完再进入正常打磨流程。
