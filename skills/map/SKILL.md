---
description: Open the team's memory as a map in the browser, to look around in it, show it to somebody new, or see what a change can reach
argument-hint: [a file to save it to, to give it to the team]
disable-model-invocation: true
allowed-tools: Bash(cairn map) Bash(cairn map --team *)
---
1. Run `cairn map`. It opens in the browser. If they gave a file name or want to give it to others, run `cairn map --team --out <file>` instead, which leaves out what only they can see.
2. Say in two lines how to read it: each stone is a part of the product and rests on the parts below it, and each light around it is something the team knows. Press a stone to open it, then "What if this changes?".
3. If it says that something may be out of date, offer `/cairn:tidy`. If there are no parts yet, offer `/cairn:setup`.
4. The page holds the notes themselves. Before they send it to anyone outside the team, say so.
