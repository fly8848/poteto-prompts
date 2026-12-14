---
name: build-your-team
description: 配置 bot 时当作带一个新人：让它给自己写 skill、把工具全给它、最后让它「用你自己的话复述一遍」确认听懂了。
source: https://x.com/poteto/status/2116576229319233596
date: 2026-10-31
tags: agent 配置, 团队, 复述确认
---
# A09 让 bot 读这条，然后帮你搭团队

## 原文

```
here's a short grok bot guide on how i create high quality bots and manage my team. ask @bot to read this post and help you improve your team!

• add dr eggbot to your team! he's my bot designer that i use to create bots
• you don't need a lot of bots. a few good bots can be more useful and easier to manage than a large team
• tell your bots to create skills for itself as you give it instructions on how to do tasks. this lets them do them more consistently even over long conversations. you can even ask it to create a private github repo for you to store all your skills if you want them preserved independently
• add connectors, use the vault, and give access to all the tools you use to do your work. you can also ask your bot to setup its own email and it can sign up for its own accounts for better separation
• thinking about all the work you do by hand, or steps in your workflows where you have to copy and paste information back to your bot. ask your bot how it can do that for you instead!
• imagine you hired an intern, how would you onboard them and help them do the work correctly and efficiently? introduce yourself to your bot and describe the work you do, then ask it how it can help you automate it

and my favorite tip: use voice mode or the transcription option! it's a good way to just brain dump a lot of information. then, at the end, tell your bot to "restate this in your own words" so you can confirm it understood you
```

## 译文

> 这是一份简短的 Grok Bot 指南，讲我怎么做出高质量的 bot、怎么管我的团队。让 @bot 读这条帖子，帮你改进你的团队。
>
> - 把 Dr Eggbot 加进团队，他是我用来造 bot 的 bot 设计师
> - 你不需要很多 bot。几个好的，比一大群更好用也更好管
> - 在你教它做任务的时候，让它给自己创建 skill。这样即使在很长的对话里，它也能稳定地做同样的事。你甚至可以让它建一个私有 GitHub 仓库来存这些 skill，独立保存
> - 装连接器，用 vault，把它干活要用的工具全给它。你也可以让 bot 自己开一个邮箱，自己去注册账号，隔离得更干净
> - 想想你手上所有手工活，或者工作流里那些你必须把信息复制粘贴回 bot 的步骤。问它能不能替你做了
> - 假设你招了个实习生，你会怎么带他上手、怎么让他正确高效地干活？向你的 bot 介绍你自己，讲讲你做什么，然后问它怎么帮你把这部分自动化
>
> 我最喜欢的一条：用语音模式或者转写功能。把脑子里的东西一股脑倒出来，然后最后跟 bot 说一句「用你自己的话复述一遍」，确认它听懂了。

## 它解决什么

这是把「配一个 agent」当成「带一个新人」来写。七条里最有价值的是最后一条：先倾倒再复述。人说话是碎片化的，让 AI 复述一遍，你能立刻看出它漏了什么前提。她自己也说这是最近最常用的提示词。

## 怎么迁移

`restate this in your own words` 这五个词可以直接抄，任何长对话都能用。前半段换成你的工具名即可。
