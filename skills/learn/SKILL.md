---
description: Save one hard lesson about specific files for the whole team. Offer it once, at the end of the work, when a wrong assumption about this code cost real time or the person corrected one.
argument-hint: [the lesson, or a pull request number]
allowed-tools: Bash(cairn *) Bash(git log *) Bash(git show *)
---
Save what was just learned: $ARGUMENTS

1. With no argument, find it in this conversation: the moment something turned out not to be as it looked. With a pull request number, look in its review comments.
2. Ask if it should be a lesson at all. If a test, a type or a linter could catch it, suggest that instead. If it holds everywhere in the repository, it belongs in CLAUDE.md or AGENTS.md. If a teammate would see it by reading the file, save nothing and say so.
3. Run `cairn for <files>`. If a lesson already covers it, propose an edit to that file.
4. Draft it: one fact of at most 200 characters, why it matters, the files, and a check that would fail on the day it stops being true. No secrets, customer data or names of people.
5. Show the draft and ask: save it, change it, or drop it. Save only on their yes:
   `cairn add "<lesson>" --why "<why>" --paths "<files>" --check "<path> contains <text>" --source <commit>`
   A check can also be `<path> lacks <text>`, `<path> exists` or `<path> missing`. Leave out `--check` or `--source` when there is no honest one.
6. Say in one line that it reaches the team when their branch is merged.
