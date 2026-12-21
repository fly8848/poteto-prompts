# B08 让 agent 给自己造工具

- 2026-05-28 · https://x.com/poteto/status/2059870196559700428

> new pstack principle: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-build-the-lever/SKILL.md
>
> this was actually a cool emergent behavior i noticed while tackling a really large refactor to @stylexjs. my agent using /poteto-mode started writing codemods and custom skills for its subagents as it tried parallelizing moving components over.
>
> turned it into a principle, so now whenever you invoke /poteto-mode on a large enough task, your agent will build tools for itself.

一句话：**任务足够大时，让 agent 给自己造杠杆。**她在一次对 stylexjs 的大重构里观察到：用 `/poteto-mode` 并行迁移组件的 agent 开始自己写 codemod、给子 agent 写自定义 skill。她把这个涌现行为提炼成原则 `build-the-lever`：现在只要任务够大，agent 会自己造工具，而不是逐个手工改。

扩写：`开始大规模重复改造之前，先造工具：写 codemod 或脚本，或者给子 agent 写一份自定义 skill，再用工具批量执行。不要逐个手工改。`
