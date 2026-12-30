---
description: Paste an error and find out if the team has met it before
argument-hint: <error message or symptom>
disable-model-invocation: true
allowed-tools: Bash(cairn *) Bash(git log *) Bash(git show *) Bash(git grep *)
---
Something is broken and the person needs to know if this happened before: $ARGUMENTS

1. Run `cairn list` and look for a lesson with the same cause, even in other words.
2. Take the most distinctive part of the error, without ids, times or paths. Run `git log --oneline -i --grep="<it>"` and `git log --oneline -S"<it>"`, and `git grep -n "<it>"` to find where it is raised.
3. Answer first with one of:
   - **Seen before:** the lesson or commit, what fixed it then, and whether that fix is still in the code.
   - **Not seen before:** say so plainly, then where the error comes from.
4. Never present a guess as something the team recorded. Change nothing yet.
5. Once it is solved, offer `/cairn:learn` in one line.
