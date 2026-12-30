---
description: Set up Cairn in this repository and find its first lessons in the git history
disable-model-invocation: true
allowed-tools: Bash(cairn *) Bash(git show *) Bash(git log *)
---
Set up Cairn here. The person should end with two to five true lessons, without writing any of them.

1. Run `cairn scan`. It lists leads from the git history: changes that were taken back, files that keep needing fixes, warnings left in the code.
2. Read the strongest leads with `git show <commit>`, and read the code as it is today. Keep a lead only if a careful engineer who opens that file tomorrow could still make the same mistake. Drop anything the code, a test or a linter already makes obvious.
3. Draft at most five lessons. Each is one fact, in plain words, with why it matters, the files it is about, the commit it came from, and a check where one line of today's code would give it away. The commit is your evidence: say nothing it does not show. If nothing is worth keeping, say so and go to step 6 with no lessons.
4. Show the drafts as a numbered list: the lesson, its files, its commit. Ask two things at once: which to keep, and whether this is just for them or for the whole team.
5. Save each one they keep:
   `cairn add "<lesson>" --why "<why>" --paths "<file or folder/**>, ..." --check "<path> contains <text>" --source <commit>`
   A check can also be `<path> lacks <text>`, `<path> exists` or `<path> missing`. If the save is refused, fix the lesson or drop it. Never bend a check only to make it pass.
6. For the whole team, run `cairn team` and show what it prints. Ask before you commit anything.
7. Finish with one line: open one of those files and the lesson will be there.
