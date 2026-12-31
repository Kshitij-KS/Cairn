---
description: Find what was saved and is no longer true, and clean it up
disable-model-invocation: true
allowed-tools: Bash(cairn *) Bash(git log *) Bash(git show *)
---
1. Run `cairn check`.
2. For each line marked STALE, look at the code and its history, then propose one of: update the check, rewrite the text, or delete it because the problem is gone. HELD only waits for a merge and needs nothing.
3. For each line marked CHECK, read the entry and what changed under it. Say if it still holds. If it does, propose to confirm it: `cairn confirm <file>` takes the flag off. If not, propose the new text.
4. For entries without a check, read what they are about and say if they still look true. Point out two entries that say the same thing.
5. Show one numbered list and ask which to apply. Edit, confirm or delete the files in `.cairn/` only for the ones they pick.
