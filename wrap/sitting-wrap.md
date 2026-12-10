# Wrap at the end of every sitting, in a copy of the session

> **Described, not included:** the background job that finds quiet sessions and starts the forks is specific to our machine, so it is not in this repo. The fork prompt is included ([sitting-wrap-prompt.md](sitting-wrap-prompt.md)), and the command it runs is `claude -p --resume <id> --fork-session`.

**The problem:** if the wrap runs only when work is "done", long open discussions never wrap. In ours, 0 of 15 such sittings ended with a wrap. Laura's own `/wrap` lists more moments to wrap: "Completed major work", "Switching contexts", "Context running low", "End of session". Ours had only the first.

## How it works
- **A background job checks the session transcripts every 5 minutes.** A session gets a wrap when both of these are true:
  - the user wrote in it since its last wrap, and the session answered;
  - it has been quiet for 45 minutes, or 15 minutes once its context is past the rollover line.
- **The wrap runs in a copy (a fork) of that session:** `claude -p --resume <session id> --fork-session` (both flags appear in `claude --help`). The fork has the whole conversation, which is Laura's point: "you have the context; the next instance won't". The original session stays untouched and open.
- **The fork's prompt** is in [sitting-wrap-prompt.md](sitting-wrap-prompt.md). It may only route what it finds: no posting, no messages, no new work, no rule changes.
- **Limits:**
  - one fork at a time;
  - a daily cap;
  - a PAUSE file that stops the job;
  - only sessions newer than the install date (older ones were caught by the [replay](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/replay/EARLIER-RUN.md)).
- **Guarding the shared state file:**
  - `Write(path)` deny rules aren't enforced in headless runs, so use `Edit(path)` deny rules.
  - After each fork, a script compares the shared state file with its version from before the run. It keeps the change only if one area's line changed, the headings are untouched, the file is under 2,000 characters and no line vanished without being accounted for. Otherwise it restores the file and keeps the refused version for review.

## Evidence
*The prompt has been reworded since these tests: one home per item, and merge rather than pile up.*

- **Tested once, read-only, on a 209K-context thread (about 3 minutes):**
  - it found an open question owed to the user that wasn't on their list;
  - it noticed that a lukewarm answer from the user was a lean, not a yes;
  - it found two unchecked items.
  - The night job's cheaper summary of the same thread had none of these, and it called a proposal "Decided".
- **First unattended night:** 9 forks, all completed. The night net caught 0 sessions that had a human in them, against 1 to 9 per night before.
- **Tier: ran once clean.** It reaches *working* after a week of runs, with an independent check written down.

## Cost
Each fork rereads its thread, about 200K tokens. At about 11 sittings a day that is real usage, though on a subscription it costs no extra money.

## Known gap
In a coordinator-and-threads setup, work handed to an existing thread by a relay used to not count as "the user wrote", so a thread that got new work that way was never wrapped again. That's fixed (ran once clean): a relay that carries the user's own quoted words now counts. See [projects-beta-loop.md](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/projects/projects-beta-loop.md).
