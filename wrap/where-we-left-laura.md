# Where we left Laura's method, and why

We set out to run Laura Ackerman's Raw Clauding loop as she wrote it. For about five weeks we didn't, without quite noticing. This page sets out how that happened, what we changed back, and where we still differ on purpose. It may help anyone adapting her method, and Laura may find it useful as a field report.

## How we drifted (and how we found out)
1. **We adapted her October text and never pulled her updates.** Our wrap and pickup were our own edits of an early copy. Her current versions sat in our files unused.
2. **Her skills were switched off by a setting we'd forgotten.** A `skillOverrides` entry set plain `wrap` and `pickup` to user-only, which blocks Claude from loading them at all. Our renamed copies loaded instead. At first we guessed a name clash, and that guess was wrong.
3. **Our wrap ran only at "done".** Hers runs at the end of a session, on a context switch, or when context runs low. Our long discussions never reached "done", so for days they never wrapped ([sitting-wrap.md](sitting-wrap.md)).
4. **The core of our wrap was a step most threads weren't allowed to do.** Ours rewrote the shared state file in full. To stop collisions, threads were told not to touch it, so most threads skipped the wrap's main step. Hers is built for many sessions: the file is split by area, entries are a name plus a pointer, and each session appends to and prunes only its own area.
5. **Our pickup was a start-up hook.** It dumped recall hits and a 41-item inbox list. Hers reads the state file top-down for one subject, gives a four-line brief, and waits for the user to say go.
6. **A cold read by another model caught 26 differences** between her repo and what we'd installed. Five were faults (one was invalid YAML in a skill description), and we fixed them.

## What we changed back
- **Her wrap and pickup text is now the base, word for word** from her current commit. Our additions sit below a marker, as a separate "lab additions" section. A check fails if her text changes by one word.
- **The shared state file now uses her layout** (`NEXT - <area>` sections, a name plus a pointer per line). A thread edits only its own area. A gate refuses any other edit, and one owner thread does the full rewrite.
- **The start-up page is lean:** the state file plus one list of on-demand pointers. Start-up hooks went from 1,224 words to 799.

## Where we still differ, on purpose, and why
| Difference | Why |
|---|---|
| We wrap at every sitting (timed, in a fork), not only when the user asks | The user rarely calls the wrap by name, and threads rarely do either. |
| A direct request skips her "align" step | Our rules: a thread started on the user's word already has their yes, and Claude decides technical calls itself, with no option menus. |
| Two more things to surface: dead ends, and what was assumed but not checked | Borrowed from another public handoff skill. They catch the losses we saw most often. |
| A correction goes to its full home plus a capped one-line page | Measured: the corrections weren't reaching sessions otherwise ([corrections-load-test.md](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/rules/corrections-load-test.md)). |
| A night net: a session that ended unwrapped gets wrapped by a fork of itself | A safety net, not the method. It must never be a cheaper summary, as [FAILURES.md](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/FAILURES.md) explains. |
| The shared state file is checked by script (cap, one area, nothing vanished) | Several sessions write at once in our setup ([projects-beta-loop.md](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/projects/projects-beta-loop.md)). |
| The replay of the wrap over old sessions | Our addition. It may be useful to her ([replay.md](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/replay/EARLIER-RUN.md)). |

## The lesson
If you adapt someone's method, keep their text as the base and put your additions below it, marked. Then check by script that the base hasn't drifted. Otherwise, a few weeks on you are running a cousin of the method and crediting it to the original.
