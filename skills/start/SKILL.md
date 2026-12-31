---
description: Get what this task needs from the team's memory before you start, seen from your role
argument-hint: <task, ticket or file>
disable-model-invocation: true
allowed-tools: Bash(cairn *) Bash(git log *) Bash(git shortlog *)
---
The person is about to start: $ARGUMENTS

1. Run `cairn context "<the task>"`. If it is not sure which area this is about, ask the person with its best guesses, then run it again with `--area NAME`. If no areas are mapped, search the code for the files and run `cairn for <files>`.
2. For an engineer, find the files the task will touch and run `git log --oneline -5 -- <files>` and `git shortlog -sn --since=1.year HEAD -- <files>`.
3. Answer in under 15 lines, for the role it printed:
   - An engineer gets **Files**, **Watch out for** (each lesson, and what it changes in the plan), **Can break** (the areas that use this one), **Ask** (who worked here most) and **First step**.
   - Anyone else gets **What this is**, **Already decided**, **Can break**, **Still open** and **First step**, in plain words and without code.
   Leave out what is empty. If nothing was saved, say so; that does not mean that nothing is wrong.
4. Stop there. Do not start the work until they say so.
