---
description: Save steps, a decision, a lesson or any piece of information, so it can be found later. Offer it once, at the end of the work, when something cost real time or the person explained something worth keeping.
argument-hint: [what to save; leave empty to save what was just done]
allowed-tools: Bash(cairn *) Bash(git log *) Bash(git show *)
---
Save this: $ARGUMENTS

1. With no argument, take it from this conversation: the steps that worked, what was decided, or what turned out not to be as it looked.
2. Pick the kind yourself:
   - `steps`: how to do something, in order. Only steps that worked, each with how to tell that it worked. Machine names and accounts become `<PLACEHOLDERS>`.
   - `decision`: what was decided and why, and what was turned down.
   - `lesson`: one hard fact about some files, at most 200 characters. It needs `--paths`. If a test or a linter could catch it, suggest that instead.
   - `area`: a part of the product: what it is and what it promises to the others. It needs `--paths`, and `--needs` if it depends on other areas.
   - `note`: anything else, such as where unfinished work stands: what is done, what was tried, what comes next.
3. Pick the place: the team, unless they said it is only for them (`--me`), or it belongs in a shared repository (`--to NAME`, see `.cairn/team.json`). Never copy anything from a shared or private place into this repository.
4. Run `cairn find <its main words>`. If it is there already, propose to update it with `--replace`.
5. Show the draft, its kind and its place, and ask: save it, change it, or drop it. No keys, customer data or private facts about people. Save only on their yes:
   `cairn save <kind> "<first line>" --more "<the rest>" [--area NAME] [--paths "<files>"] [--needs "A, decisions/NAME"] [--for ROLE] [--check "<path> contains <text>"] [--source <commit>]`
   `--needs` names what it rests on: an area, or an entry such as `decisions/refunds`. When that changes, this one is flagged for a second look.
   A check says when it stops being true. It is `<path> contains|lacks <text>` or `<path> exists|missing`. Leave out what has no honest value.
6. Say in one line how to get it back, and that the team has it once the branch is merged. With `--to`, show the push command and ask before running it.
