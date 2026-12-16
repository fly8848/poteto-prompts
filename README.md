# poteto-prompts

English | [中文](README.zh-CN.md)

A curated, annotated Chinese edition of the prompts Lauren Tan ([@poteto](https://x.com/poteto), first engineer on the Grok Bot team) publishes on X. Each entry keeps the English original, adds a Chinese translation, and explains where it applies.

This is not a hoard. Every entry answers three questions: what failure it targets, why it works, and how to adapt it to your own context.

## What's inside

**10 prompts**, one directory each, at `skills/<name>/SKILL.md`, always four sections: original, translation, what it solves, and how to adapt it.

| ID | Prompt | Use |
|---|---|---|
| [A01](skills/delusional-goals/SKILL.md) | Delusional goals | Push an agent past local fixes |
| [A02](skills/trust-pyramid/SKILL.md) | Trust pyramid | Decide where to spend effort |
| [A03](skills/audit-unstructured-text/SKILL.md) | Audit unstructured text | Clean up rule docs that keep growing |
| [A04](skills/rageprompt/SKILL.md) | Rageprompt | Stress-test and parallel-task phrasing |
| [A05](skills/music-spec/SKILL.md) | Music generation spec | Pin details with a spec, not wishes |
| [A06](skills/learn-new-words/SKILL.md) | Learn new words | Vocabulary sets the ceiling on demand |
| [A07](skills/reframe/SKILL.md) | Teach the words, then rewrite | When you cannot say what you want |
| [A08](skills/no-useless-comments/SKILL.md) | Remove useless comments | Break the chain of bad examples |
| [A09](skills/build-your-team/SKILL.md) | Build your team | Configure bots like onboarding new people |
| [A10](skills/embrace-the-slop/SKILL.md) | Embrace the slop | Generate divergent prototypes before refining |

**7 principles** in [`principles/`](principles/). They are judgment criteria, not finished prompts; expand them yourself when you need a concrete instruction.

All entries: [index](index.md).

## How to read

Start with [how to read one entry](docs/guide/01-how-to-read.md): what each of the four sections does, and what is worth copying.

## Collection standard

All three must hold:

1. Written for AI: the subject is AI, not the reader.
2. Executable: it can be pasted into a chat box or turned into a skill.
3. Portable: it still holds after changing domains.

Only her own writing; replies count. Reposts and quotes of other people are excluded.

## Repo layout

```text
skills/<name>/SKILL.md   one prompt per directory, with name/description front matter
principles/<name>.md     principles, read-only
docs/guide/              getting-started notes
index.md                 all entries at a glance
.claude-plugin/          plugin manifest; install it to let an agent search these entries
update.py                incremental update from the top of the timeline, deduped by ID
collect_fx.py            timeline collection with a cursor
collect_wayback.py       list historical URLs from an archive site
fetch_wayback.py         verify authorship step by step by ID
NOTICE.md                copyright and attribution
LICENSE                  license for scripts and translations
```

The raw timeline archive stays in local `raw/` and is not published with the repo.

## Data source

The public X timeline endpoint; no login and no stored account credentials. Collection keeps only content authored by her, including replies to other people. Screening is a human decision; scripts only pre-filter.

Incremental update, idempotent:

```sh
python update.py
```

A full run is `update.py` (collect) -> `screen.py` (rough screen) -> write [`inbox/`](inbox/) -> commit and push only when something changed. Both steps are idempotent, so any external scheduler can call them; this repo owns no schedule and promises no time of day. `inbox/` contains links, word counts, and signal scores, never the full text, so the public repo does not become a full mirror.

## Copyright

The original text is copyright Lauren Tan. This repo only quotes passages, translates, and annotates; every entry links to the original post and does not replace it. See [NOTICE.md](NOTICE.md).

Entries are removed immediately on request from the author or rights holder.

## Status

- 17 entries curated, covering 2026-10-09 to 2026-12-16.
- 548 raw items, covering 2026-05 to 2026-12-16 (early items recovered from an archive site).
- No further backfill; incremental only.
- Plan: review new raw items monthly and promote what deserves a place in `skills/` or `principles/`.

## Contributing

If you find a missing post, open an issue with the original link. Reposts without a link are not accepted.
