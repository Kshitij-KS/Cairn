# Cairn

**Shared memory for your team and its AI agents.** Save something once. Anyone on the team, and any agent
they use, finds it when they need it. And before you give an agent a new tool, Cairn reads that tool first.

Hikers stack stones where the path is easy to lose. That stack is a cairn.

## Set it up

You need Claude Code, git and Python 3.9 or newer. In your repository:

```text
/plugin install cairn --marketplace Kshitij-KS/Cairn
/cairn:setup
```

Setup reads your code and its history, then drafts a map of your product and a few first lessons. You keep
what is right. If it is for the team, teammates install nothing: they pull, and Claude Code asks them once
whether they trust the folder.

## Three commands to remember

| Type | You get |
|---|---|
| `/cairn:save how to release` | the steps you just did, or any piece of information, saved for the team or only for you |
| `/cairn:find release` | that same thing back, in any later session. Paste an error to see if it was met before |
| `/cairn:audit some-mcp, owner/skills` | what is wrong with an MCP server, skill or plugin, before you install it |

And five for the moments that need them:

| When | Type | You get |
|---|---|---|
| you start a task | `/cairn:start add refunds` | only what this task needs, seen from your role |
| you are about to merge | `/cairn:review` | what the branch goes against, and which areas it can break |
| now and then | `/cairn:tidy` | what was saved and is no longer true |
| you want to look around, or show someone new | `/cairn:map` | the whole memory as a map in your browser |
| once | `/cairn:setup` | the first map and lessons |

Most of the time you type nothing. When an agent opens a file, it is told what the team knows about that file.

## See it

`/cairn:map` opens the whole memory as one page that you can click through.

![A map of a made-up shop. Eight stones, one for each part of the product, rest on each other. Small lights around each stone are what the team knows about it.](example/map.png)

- **Each stone is a part of your product.** It rests on the parts below it.
- **Each light is something somebody learned:** what was decided, what to watch out for, how to do it, what is good to know.
- **Press a stone** and it opens: what it is, and everything known about it, in plain words.
- **Press "What if this changes?"** and see what it can reach, and what to check first.
- Search for a word, read it as an engineer or as a product manager, or watch it grow from the first day.

It is one file that works without internet and sends nothing. `cairn map --team --out map.html` makes one to
hand to someone, without what only you can see. It holds the notes themselves, so treat it like them.
[`example/map.html`](example/map.html) is the made-up shop above: download it and open it.

## What is saved, and where

Plain files in `.cairn/`, in the same repository as the code, reviewed in the same pull requests.
[`example/`](example/.cairn) shows a filled-in one.

| Folder | Holds |
|---|---|
| `areas/` | the map: each part of the product, what it promises, the files it covers, what it needs |
| `decisions/` | what was decided, why, and what was turned down |
| `lessons/` | one hard fact about some files |
| `steps/` | how to do something, in order |
| `notes/` | anything else worth keeping |

```markdown
---
paths: src/payments/retry.py
check: src/payments/retry.py contains idempotency_key
---
A retry charges the card twice unless idempotency_key is passed.

The payment provider treats a repeated request as a new one.
```

The lines between the dashes are optional, except that a lesson needs `paths`. A `check` says when an entry
stops being true. It only reads text and never runs code. Something that no longer holds is marked out of
date, and a change that breaks it is told so at once.

An entry can also name what it rests on, such as `needs: decisions/refunds-go-to-the-original-card`. When that
changes, everything that rests on it is flagged for a second look, until someone reads it and says it still holds.

## Each person gets what their work needs

`/cairn:start` finds the area a task is about, and brings that area, what it needs, and what depends on it.
If it is not sure which area you mean, it asks. Then your role decides what comes in full:

| Role | In full | Titles only |
|---|---|---|
| `engineer` | lessons, steps | decisions, notes |
| `product` | decisions, notes | lessons, steps |

Set yours with `cairn role product`. Add roles for your team in `.cairn/team.json`.

**A role is a view, not a lock.** Who may *read* something is decided by GitHub: put it in a repository that
only those people can open, and name that repository in `team.json`. Cairn brings it in for the people who
have access. For everyone else it is not there.

```json
{
  "shared": ["https://github.com/your-org/cairn-company", "https://github.com/your-org/cairn-leadership"],
  "roles":  { "support": ["steps", "note"] },
  "owners": { "decisions/": ["@your-product-manager"], "tools.json": ["@your-security-owner"] }
}
```

- `shared` is also how several projects share one memory. `/cairn:save` can propose something there, on a branch.
- `owners` says who has to approve a change. `cairn team` writes it into `CODEOWNERS`. GitHub enforces that once
  you turn on review by code owners for your main branch; on a private repository that needs a paid GitHub plan.
- `--me` saves something only on your machine, and you find it in every project.

## The audit

```text
/cairn:audit                                             everything already installed here
/cairn:audit npx -y some-mcp                             one you plan to install
/cairn:audit owner/repo, /plugin install x --marketplace owner/repo, tools.txt
```

It reads packages from npm and PyPI, repositories, plugins, and the settings of Claude Code, Claude Desktop,
Cursor, Codex, Gemini, Kiro, VS Code and Windsurf. **It never installs, starts or connects to anything**, needs no account,
and sends nothing but the names it looks up. It looks for:

- commands and code that hide what they run, and scripts that run while a package is being installed
- code that reads keys or settings next to code that sends data out
- text that an agent can read and you cannot, or that tells the agent to keep something from you
- tools that ask for more than their job needs: every command allowed, hooks, permission checks turned off
- names that do not exist or are almost a known one, versions that came out today, packages that were taken down
- known malware and known weaknesses, for an npm package also in everything it pulls in
- keys written into your settings files

Each tool gets one of these: **do not install**, **look first**, **cannot be read** or **nothing found**.
Claude then reads what the tool says to the agent, which is where the clever ones hide. Before Claude adds a tool
that nobody approved, you are asked.

**For a company:** `cairn approve` records a tool and a fingerprint of its files in `.cairn/tools.json`, which is
reviewed like code. `cairn audit --strict` fails in CI when a tool in the repository was not approved, or
changed since.

### How well it works

Measured on [MalSkillBench](https://github.com/lxyeternal/MalSkillBench), on skills that were not used to
write the rules. This is the pattern check alone, without Claude's reading. `tests/measure_audit.py` repeats it.

| Skills | How many | Do not install | Look first | Nothing found |
|---|---|---|---|---|
| bad, found on public registries | 94 | 53 | 19 | 22 |
| bad, made for the benchmark | 1,000 | 141 | 417 | 442 |
| widely used and benign | 1,000 | 4 | 76 | 920 |

Many of the 94 come from one campaign, so expect less against something new. Of 28 popular MCP packages read
on 31 December 2026, none was condemned and nine got a "look first".

**Nothing found is not the same as safe.** It cannot see inside servers that run on somebody else's computer, or read
compiled programs. For Python packages it does not check what they pull in.

## How it stays trustworthy

- Anything that came on somebody else's branch is held back until it is merged, whatever name is on the commit.
- What is saved is given to agents as facts to weigh, not as instructions.
- `/cairn:save` refuses text with a key or a token in it. It knows the common formats, not all of them.
- A bad entry that someone approves and merges is shown like any other. Review `.cairn/` like code.
- If anyone can push to main without review, merged only means pushed.

## Other agents

What is saved is plain files, and `cairn team` adds a line to `AGENTS.md` that points other agents at them.
The commands and the automatic notes have only been tried in Claude Code.

## Not proven yet

The audit is measured. The memory is not: nobody has yet compared a team with it and without it. A
[2026 study](https://arxiv.org/abs/2602.11988) found that long context files do not generally raise success rates
and cost over 20% more, which is why Cairn gives an agent a few lines at the moment they apply.

## Development

`python3 tests/test_cairn.py` and `python3 tests/test_audit.py`. No packages to install. The memory is
`cairn.py`, the audit is `audit.py`, the map is `map.html`. Version 1, a much larger design, is still the `main` branch.

Apache-2.0.
