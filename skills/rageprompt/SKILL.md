---
name: rageprompt
description: 需要把 agent 从「差不多能跑」踢出去时，用极端量级加可验证终点组织并发任务，再用行话清单压需求。
source: https://x.com/poteto/status/2131783153215766591
date: 2026-12-12
tags: 多 agent, 术语, 压力测试, 游戏化
---
# A04 rageprompt

## 原文

```
rageprompt like a super overlord

• spawn a fuckton of agents to megacook 5 different versions of the game in parallel. keep the best and delete the others
• mass swarm 10,000 headless bots to grief the map until they clip through walls, dupe loot, or crash the server. save every crash as a replay seed and don't stop until all 10,000 pass
• swarm it hard: have bots play 1,000 matches like the most disgusting rats imaginable. find every degenerate strategy and patch out the boring ones
• effort max. find every implicit invariant in the loot and extraction loop (no dupes, no softlocks, no clipping out of bounds). prove them or hand me a counterexample. make no mistakes
• turn every scuffed bug into a permanent property test so the next swarm can never reintroduce it
• spawn 200 exploding cars downtown, profile until it holds 120fps, then delete half the codebase without breaking anything
• stop telling me "it works." i buy tokens for you to know what the problem is. boot the game, verify it empirically, and get everybody back to work before i get really mad

some words to yell at the swarm:

• favor the shooter
• bullet magnetism
• hit confirmation
• sound occlusion
• audio prioritization
• silhouette readability
• air strafing
• momentum preservation
• coyote time
• input buffering
• the 40 second rule (for open world games)
• visual weenies
• sightlines
• weight transfer
• drift forgiveness
• active ragdolls
• systemic interactions
• diegetic UI
• audio ducking
• loot gradient
• variable ratio rewards
• pity timer
• economy sink
• encumbrance
• rubber banding
• oneshot protection
• AI director
• invisible tutorial
```

## 译文

> 像超级霸主一样狂怒式提示。
>
> - 拉一大堆 agent 并行猛做 5 个版本的游戏，留最好的，删掉其余
> - 放一万个无头 bot 去踩地图，直到穿墙、复制道具或者把服务器搞崩。每次崩溃都存成回放种子，一万个全过之前不许停
> - 往死里放：让 bot 像最恶心的老鼠一样打一千场比赛，找出所有下作打法，把无聊的那些修掉
> - 出力拉满。找出拾取与撤离循环里所有隐含不变量（不许复制、不许卡死、不许穿出边界），证明它们，或者拿反例来见我。不许出错
> - 把每个被搞坏的 bug 都变成一个永久属性测试，这样下一轮压测再也放不回来
> - 在市中心放 200 辆爆炸的车，压测到能稳住 120 帧，然后在什么都不弄坏的前提下删掉一半代码库
> - 别再跟我说「能跑」。我买 token 就是让你搞清楚问题在哪。把游戏启动起来，亲自验证，在我真的发火之前让所有人回去干活
>
> 给你用来吼这帮 agent 的词：
>
> - 射击优先（favor the shooter）
> - 子弹吸附
> - 命中确认
> - 声音遮挡
> - 音频优先级
> - 剪影可读性
> - 空中变向
> - 动量保持
> - 郊狼时间
> - 输入缓冲
> - 40 秒法则（开放世界）
> - 视觉诱饵
> - 视线通道
> - 重心转移
> - 漂移宽容
> - 主动布娃娃
> - 系统性交互
> - 叙事化 UI
> - 音频闪避
> - 战利品梯度
> - 变比率奖励
> - 保底计时器
> - 经济消耗口
> - 负重
> - 橡皮筋
> - 防一击必杀
> - AI 导演
> - 隐形教学

## 它解决什么

两件事同时发生。前半段用极端的量级和脏话把 agent 从「差不多能跑」的舒适区踢出去，每条都带可验证的终点，比如「一万个全过」「稳住 120 帧」。后半段是行话清单，这些词每一个都压缩了一大段需求，说「郊狼时间」比说「跑出悬崖后还有半秒容错」省二十个字，而且 agent 立刻知道该怎么实现。

## 怎么迁移

这是给你自己领域写的模板。把「游戏」换成你的系统，「1 万 bot」换成你的压测手段，行话清单换成你行业里的专业词。行话那部分最值得抄，写之前先列三十个你领域里一说就懂的词。
