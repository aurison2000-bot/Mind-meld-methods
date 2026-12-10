# Running the wrap loop inside Claude's projects beta (a coordinator plus threads)

> **Optional:** this page only applies if you use Claude's projects beta, with a coordinator and threads. **Described, not included:** the chat keeper, the nightly chat wrap, the "needs you" sweep, the closing gate and the state-file guard are tied to our machine.

## The setup
- **The coordinator** is a cloud Claude session that talks with the user in one project chat. It starts threads and relays messages, but it has no access to the user's files.
- **Threads** each do one piece of work. Most run as Remote Control sessions on the user's own computer, so they can read and write the project's files. A few run in the cloud for web research only.
- **The user** talks mostly to the coordinator, and sometimes inside a thread.

Laura's loop assumes one person and one session at a time. Here, several sessions run at once, the user's words arrive by several routes, and one of the sessions can't touch files at all.

## How we keep the full loop running
| Her step | How it runs here |
|---|---|
| Pickup at the start | The coordinator's brief to every thread starts with "run pickup step 3". A start-up hook also adds the nearest past talk on the subject. |
| Wrap at the end | The brief ends with "run the wrap, including saving the chat". A gate holds a thread's closing message until a wrap has run *and filed something*, or has said "nothing to route". |
| Wrap at every sitting | A background job wraps a thread 45 minutes after the user goes quiet, in a fork of the thread ([sitting-wrap.md](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/wrap/sitting-wrap.md)). |
| One state file | It is split by area. Each thread edits only its own line, through a gate, and one owner thread does the full rewrite. |
| Saving the conversation word for word | Each local session is saved when it ends. The **coordinator's chat** needs a trick: only a live thread on the user's computer has the tools that read the project chat (a headless background run doesn't get them). So a hook asks the next thread that wakes, at most once every 45 minutes, to page through the chat. A script then reads those results back out of that thread's own transcript and files them. |
| Wrapping the coordinator | The coordinator can't wrap itself. A nightly job reads the saved copy of the project chat and routes what it finds: questions owed to the user, the user's corrections, loose ends. |
| Cloud research threads | They can't write files, so they end with a wrap block in their final message, and the chat saver picks that up. |
| "Needs you" lines | A sweep every few minutes copies any thread's "needs you: …" line onto the user's single waiting list. Near-duplicates are skipped. |
| Rolling over | Past 400K tokens of context, a thread wraps, writes a START-HERE file and tells the coordinator ([rollover.md](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/wrap/rollover.md)). |

## Gaps that are still open
1. **Relayed work was invisible to the wrap detectors (now fixed).** When the coordinator hands the user's words to an *existing* thread, every detector (the sitting wrap, the end-of-session log, the night net, the replay) still dates "the user's last message" by direct messages only. A thread that has wrapped once and then gets new work by relay is never wrapped again. That covered 26 threads in a week, 7 of them since the timed wrap went live. **Fixed (ran once clean):** Detectors now count a relay that carries the user's own quoted words as the user writing. In the hours after the fix, 14 sitting wraps ran, all completed, and every thread was wrapped after the user's last message, relayed asks included.
2. **The saved project chat is only as fresh as the last thread that woke.** On a quiet day, the coordinator's chat may wait hours to be saved, and so wait to be wrapped.
3. **The counters were wrong.** A "sittings wrapped" figure counted process ends, not sittings, and included machine-only runs. Fixed by naming the unit: human sittings only, by thread.
4. **The coordinator's brief is the weak link.** If a brief forgets to say "pickup first, wrap last", nothing else reminds that thread except the closing gate.

## If you run this setup
- Put pickup and wrap into every thread brief, word for word, so they never depend on memory.
- Gate the closing message on a wrap that filed something, not on whether the wrap skill was called.
- Decide who owns the shared state file before two threads collide on it.
- Assume the coordinator forgets. Save its chat from the user's computer and wrap that copy.
