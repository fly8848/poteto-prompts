---
name: music-spec
description: 当要生成的东西有大量可自由发挥的细节时，把每个决策点定死，写成规格而不是许愿。
source: https://x.com/poteto/status/2119313623155888626
date: 2026-11-08
tags: 规格描述, 长提示词, 生成式
---
# A05 音乐生成规格

## 原文

```
distilled into a prompt:

tibo.dog's music is synthesized live in an AudioWorklet. The chip is a Game Boy-style synth with two pulse voices, a 4-bit wave voice, a noise voice and two sound-effect voices, over a stereo synthwave bed: bass, pad, drums, sidechain ducking, ping-pong delay and reverb. The main thread turns game events into music and sound cues and posts them to the worklet, which renders every sample.

Melodies are written by hand as step-sequenced pattern lines, one token per step, played in an order list. Pulse 1 sings the lead. Pulse 2 plays the arp, a chord cycled at 60 Hz, such as C4:47 for C, E and G. The wave voice plays the counter-melody, and the bed carries the bass line and pad chords. Every song runs at 128 BPM, and the biome songs and the first boss song are versions of one main theme. Intensity brings the melody in by layers, with the lead entering at 0.5 and the counter at 0.85. Nothing generates or transposes notes at runtime.

Music plays on two decks. A plain song change is a two-bar crossfade that starts on a bar line. During a run, a DJ mixes songs like a live set. It holds each song for at least sixteen bars, starts a mix only on an eight-bar phrase, and overlaps the decks for four bars. Each song is split into stems (lead, arp, counter, bass, pad), and the stems trade decks on the swap bar. The DJ picks the mix by how closely the two songs match. Two versions of the same theme blend, layering both songs' lead, arp and pad while the bass and counter swap. Songs that share a bar grid duet, with both leads playing across the overlap while the backing changes songs. Any other pair gets a melody mix, which keeps the outgoing lead singing over the incoming backing. The lift and peak tracks are DJ takes. Each keeps its own lead, and its backing is rebuilt to match the current biome's version of the theme.
```

## 译文

> 提炼成一条提示词：
>
> tibo.dog 的音乐是在 AudioWorklet 里实时合成的。这块芯片是一个 Game Boy 风格的合成器，两个脉冲声部、一个 4bit 波形声部、一个噪声声部、两个音效声部，铺在一条立体声合成器浪潮底床上：贝斯、pad、鼓、侧链压缩、乒乓延迟和混响。主线程把游戏事件翻译成音乐和音效指令，投递给 worklet，worklet 负责渲染每一个采样。
>
> 旋律是手写的步进音序模式行，一步一个记号，按顺序表播放。脉冲 1 唱主旋律。脉冲 2 演奏琶音，一个以 60 Hz 循环的和弦，例如 C4:47 表示 C、E、G。波形声部演奏副旋律，底床承载贝斯线和 pad 和弦。所有曲子都是 128 BPM，各个生态区的曲子以及第一个 boss 的曲子，都是同一个主主题的不同版本。强度按层引入旋律，主旋律在 0.5 进入，副旋律在 0.85 进入。运行时不做任何音符生成或移调。
>
> 音乐在两个唱盘上播放。普通的换曲是两小节交叉淡入，从小节线开始。在一局游戏里，DJ 像现场演出一样混曲。每首至少放十六小节，只在八小节乐句上起混音，两个唱盘重叠四小节。每首曲子拆成分轨（主旋律、琶音、副旋律、贝斯、pad），分轨在交换小节换盘。DJ 根据两首歌的匹配程度选择混法。同一主题的两个版本相互融合，把两首歌的主旋律、琶音和 pad 叠在一起，而贝斯和副旋律互换。共享小节网格的两首歌做二重奏，两边的旋律都跨越重叠段，而伴奏换歌。其他任意两首做旋律混音，让退出的主旋律继续唱在进入的伴奏之上。抬升段和峰值段的曲目是 DJ 版本，各自保留自己的主旋律，伴奏则重建为当前生态区的主题版本。

## 它解决什么

这是反面常说的那种「提示词」：它没有一句是命令，全是规格。但它把「我要什么声音」写成了可实现的约束，采样率之外的每个决策都定死了。长提示词容易变成许愿，这条能成立是因为每一句都能被验证。

## 怎么迁移

要写这种提示词，先把你系统里每一个可以自由发挥的地方列出来，逐个定值。定不了的，就明确写「这里随便」，不要含糊。
