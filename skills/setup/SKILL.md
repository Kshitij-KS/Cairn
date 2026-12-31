---
description: Set up Cairn in this repository, with a first map and first lessons drafted for you
disable-model-invocation: true
allowed-tools: Bash(cairn *) Bash(git show *) Bash(git log *) Bash(git ls-files *)
---
Set up Cairn here. The person should end with a map of the product and a few true lessons, without writing any of them.

1. Ask one question: is this for the whole team or only for them, and what is their role, `engineer` or `product`? Run `cairn role <role>`.
2. Draft the map from the folders and the code: three to eight areas, each with one or two sentences on what it is and what it promises to the others, the files it covers, and the areas it needs. Use the names the team uses.
3. Run `cairn scan`. It lists leads from the git history: changes that were taken back, files that keep needing fixes, warnings left in the code. Read the strongest with `git show <commit>`, and read the code as it is today. Draft at most five lessons, each a mistake that a careful engineer could still make there tomorrow. The commit is your evidence: say nothing it does not show. If nothing is worth keeping, say so.
4. Show both as one numbered list and ask which to keep. Save those, areas first, the ones that nothing depends on before the others:
   `cairn save area "<name>" --more "<what it is and promises>" --paths "<folder/**>" --needs "<other areas>"`
   `cairn save lesson "<fact>" --more "<why>" --paths "<files>" --check "<path> contains <text>" --source <commit>`
   If a save is refused, fix the entry or drop it. Never bend a check only to make it pass.
5. Run `cairn audit` once, and say in one line what it found in the tools that are already installed.
6. For the whole team, run `cairn team` and show what it prints. Ask before you commit anything.
7. Finish with the three commands to remember: `/cairn:save`, `/cairn:find` and `/cairn:audit`.
