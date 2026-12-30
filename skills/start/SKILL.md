---
description: Before you start a task, see what the team already learned the hard way about that code
argument-hint: <task, ticket or file>
disable-model-invocation: true
allowed-tools: Bash(cairn *) Bash(git log *) Bash(git shortlog *)
---
The person is about to start: $ARGUMENTS

1. Search the code for the files this task will touch. Name them.
2. Run `cairn list` and pick the lessons that bear on those files or on this task.
3. Run `git log --oneline -5 -- <files>` and `git shortlog -sn --since=1.year HEAD -- <files>`.
4. Answer in under 15 lines:
   - **Files:** where the work is.
   - **Watch out for:** each lesson that applies, and what it changes in the plan. If none applies, say that nothing is recorded here, which does not mean that nothing is wrong.
   - **Changed lately / ask:** the last changes, and who has worked here most.
   - **First step:** one.
5. Stop there. Do not start the work until they say so.
