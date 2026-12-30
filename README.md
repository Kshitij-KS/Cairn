# Cairn

**Your team learns each hard lesson once.**

Hikers stack stones where the path is easy to lose. Cairn does that for a codebase. When someone
loses an afternoon to `retry.py`, one short lesson stays behind, and the next person's agent sees it
when it opens `retry.py`.

You see one line, and Claude is told the rest:

```text
cairn: 1 lesson(s) about httpx/_utils.py

  primitive_value_to_str has to turn any value into text. Raising TypeError for other types
  was merged once and taken back. No test covers this now, so the same change would pass again.
  (from commit bddd774)
```

That is a real lesson, found by following the setup below on a copy of [httpx](https://github.com/encode/httpx),
from [the commit that took the change back](https://github.com/encode/httpx/commit/bddd774).

## Set it up

You need Claude Code, git and Python 3.9 or newer. In your repository:

```text
/plugin install cairn --marketplace Kshitij-KS/Cairn
/cairn:setup
```

Setup reads the git history for changes that were taken back and files that keep needing fixes, then
drafts up to five lessons. You keep the ones that are right. If you say it is for the team, it copies
Cairn into the repository, and teammates install nothing: they pull, and Claude Code asks them once
whether they trust the folder.

## Commands

| You are | Type | You get |
|---|---|---|
| starting a ticket in code you do not know | `/cairn:start add refunds to the retry job` | the files, the lessons that apply, what changed lately, who to ask |
| looking at an error at 2 a.m. | `/cairn:seen "duplicate charge for order"` | whether the team met it before, and what fixed it |
| done with something that fooled you | `/cairn:learn` | a drafted lesson to accept, change or drop |
| about to merge | `/cairn:review` | old mistakes the branch repeats, and lessons it makes untrue |
| tidying up, now and then | `/cairn:check` | the lessons that no longer hold |

Most of the time you type nothing. The lesson arrives with the file.

## What a lesson is

One file in `.cairn/`, in the same repository as the code, reviewed in the same pull requests:

```markdown
---
paths: src/billing/**, src/jobs/retry.py
check: src/jobs/retry.py contains idempotency_key
source: a1b2c3d
---
A retry charges the card twice unless idempotency_key is passed.

The payment provider treats a repeated request as a new one.
```

- `paths` says which files it is about.
- `check` is optional. It is one of `contains`, `lacks`, `exists` or `missing`. It only reads text and never runs code.
- `source` is the commit that taught it.

If a test or a linter can catch the mistake, write that instead. If a rule holds everywhere, put it in
`CLAUDE.md` or `AGENTS.md`.

## When a lesson is shown, and when it is not

1. **You open a file it is about:** shown, once per session.
2. **Your change breaks its check:** said again, because you are repeating the mistake or the lesson is out of date.
3. **It was already broken before your change:** held back. A wrong lesson is worse than none.
4. **It came on someone else's branch and is not merged:** held back, whatever name is on the commit.

## What it does not protect you from

- A bad lesson that someone approves and merges. After that it is shown like any other. Review `.cairn/` like code.
- A team where anyone can push to main without review. Merged then means whatever was pushed last.
- A branch that changes Cairn's own code, if you use the copy in the repository. That is the same risk as any
  script or hook a repository carries. Each person can install the plugin instead, and then that copy is used.
- Secrets. Cairn does not scan for them. Use the scanner you already use for code.

## Other agents

Lessons are plain files, and setup adds one line to `AGENTS.md` that points other agents at them. The
commands and the automatic lessons have only been tried in Claude Code.

## Not proven yet

Nobody has measured whether this makes agents better. A
[2026 study](https://arxiv.org/abs/2602.11988) found that context files do not generally raise success
rates and cost over 20% more. Cairn is a bet on the opposite kind of note: a few facts the code does not
show, only when they apply. The comparison to run is no notes, the same lessons in `CLAUDE.md`, the same
lessons in `.claude/rules/`, and Cairn.

## Development

`python3 tests/test_cairn.py` builds small git repositories and runs the real command in them. No packages
to install. Version 1, a much larger design, is under the tag `v1-final`.

Apache-2.0.
