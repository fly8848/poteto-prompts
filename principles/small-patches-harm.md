# B01 小补丁有害

- 2026-11-14 · https://x.com/poteto/status/2121646643124809848

> quick fixes considered harmful: you might be making your agents write worse code when you ask for the smallest or quickest possible change
>
> what seems like a harmless bandaid may lead to that pattern being copied by the next agent. before you know it that pattern has spread everywhere
>
> we used to write bandaid fixes by hand because we rarely had the time to do the right thing. agents change this calculus. sometimes you want it to fix the root cause instead even if it's more invasive

翻成要说的话：**别说「用最小改动修一下」。**你要最小改动，它就学会打补丁，下一个 agent 照抄这个补丁，很快就到处都是。以前打补丁是因为人没时间，现在时间不是瓶颈了，该让它挖根因。

扩写成提示词：`不要选最小改动。找到根因，如果你判断修复需要更大范围的改动，先告诉我方案和影响面，再动手。`
