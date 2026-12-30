---
description: Find the lessons that are no longer true and clean them up
disable-model-invocation: true
allowed-tools: Bash(cairn *) Bash(git log *) Bash(git show *)
---
1. Run `cairn check`.
2. For each line marked HELD, look at the code and the history of the files it is about, then propose one of: update the check, rewrite the lesson, or delete it because the problem is gone. "Not merged yet" needs nothing.
3. For lessons without a check, read their files and say if they still look true.
4. Show one numbered list and ask which to apply. Edit or delete the files in `.cairn/` only for the ones they pick.
