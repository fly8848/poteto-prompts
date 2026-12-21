# B10 把 agent 的判断推到确定性

- 2026-12-07 · https://x.com/poteto/status/2130046873268334977

> here's the last thing i'll say about "software factory" - a term that has been so semantically diffused to become a meaningless weasel word. i really hope that this term dies off soon. it was perhaps useful a couple of months ago, but these days i think it's worth being more concrete and to talk about concrete techniques you can use to actually improve outcomes with agents.
>
> here's a big (not exhaustive) list of things i extracted from my AIE talk you can ask your agents to research for you and explain. the best part is that you as a software engineer can upgrade your craft and learn about these things and implement it yourself in your codebase.
>
> most of these techniques push agent judgment into determinism, leading to more predictable results, and much more token efficiency as your codebase governs itself. and it doesn't lock you into any vendor's proprietary products, since it's code you own yourself.
>
> there is a tiny sliver of things that require agent judgment in the form of rules or skills. these need to be eval-ed so you can rigorously confirm if they actually improve outcomes or not. but you can build an eval suite for this yourself easily with any harness, just ask your agent
>
> the best "factories" are the ones you build and design yourself with your own code!
>
> ---
>
> 1. Codebase shape (the right thing is the easy thing)
>
> • Type systems, making illegal states unrepresentable, refinement types
> • Refactoring, deep modules, clear module boundaries
> • Codemods for repo-wide changes, done with tools that edit the syntax tree instead of find-and-replace
> • Deleting dead code and legacy APIs so agents can't copy the wrong pattern
>
> 2. Static analysis (catches problems before anything runs)
>
> • Type checking, custom lint rules, formatters
> • Architecture and import-boundary checks, dependency rules
> • Dead code and unused-export detection
>
> 3. Testing (checks behavior on examples)
>
> • Integration, and end-to-end tests (less unit tests)
> • Snapshot/expect and golden tests
> • Property-based testing, fuzzing
> • Model-based testing, differential testing (comparing two implementations), contract tests
> • Mutation testing, which checks whether your tests would actually catch a bug
>
> 4. Formal methods (proves behavior on all inputs)
>
> • Model checking with TLA+
> • Proof assistants like Lean or Coq
> • SMT solvers like Z3, design by contract
>
> 5. Runtime (checks what actually happens in production)
>
> • Runtime verification, assertions, invariants
> • Deterministic simulation testing (FoundationDB and Antithesis do this), record and replay
> • Observability and tracing, feature flags, canary releases
>
> 6. The feedback loop (what makes all of the above usable by agents)
>
> • CI gates, hermetic and reproducible builds, sandboxed environments
> • Fast test loops, evals
>
> 7. Agent judgment
>
> • Rules, skills, prompts, and code review, only for things no tool above can decide
>
> https://www.youtube.com/watch?v=O_zcc6Xl12g

一句话：**别用「software factory」这种语义扩散到没意义的空词，谈具体技术。**大多数手段把 agent 的判断推到确定性，结果更可预测、token 更省，代码库自己管自己，而且都是你拥有的代码，不锁死在任何厂商产品里。只有上面所有工具都决定不了的一小撮事，才留给规则、skill、提示词和代码评审，并且要用 eval 验证它们真的有用。这是 B06 的延续和具体化。

扩写：`别给 agent 加更多规则。先从这七类里挑能落到代码的手段，把判断变成确定性检查：代码库形状（类型系统、让非法状态不可表示、深模块、改语法树的 codemod、删死代码和遗留 API）、静态分析、测试、形式化方法、运行时、反馈环，最后才是规则、skill、提示词和代码评审。`
