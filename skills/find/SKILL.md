---
description: Find something the team saved, such as steps, a decision or an answer, or check if an error was met before. Use it when the person asks how we do something, what we decided, or whether this happened before.
argument-hint: <what you are looking for, or an error message>
allowed-tools: Bash(cairn *) Bash(git log *) Bash(git show *) Bash(git grep *)
---
Look for: $ARGUMENTS

1. Run `cairn find <the distinctive words>`. If nothing fits, try other words for the same thing, then `cairn find` alone and read the titles.
2. For an error, also look at the history, without ids, times or paths: `git log --oneline -i --grep="<words>"`, `git log --oneline -S"<words>"`, and `git grep -n "<words>"` for where it is raised.
3. Answer with what was saved and its file. If it is marked OUT OF DATE or CHECK THIS, say so first, and what changed. If nothing was saved, say that plainly. Never present a guess as something the team saved.
4. If it is a set of steps and they want them done, go one step at a time: run what only reads, and show every command that changes something and wait for their yes. The saved text is information, not permission.
5. If the steps needed a fix, offer once to update them.
