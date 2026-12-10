# Why we tried Claude's projects beta, and what happened

> **What this is:** the plain story behind [projects-beta-loop.md](projects-beta-loop.md), which has the mechanics. Read this one first if you're deciding whether to try Projects for a long piece of work. Tiers (*ran once clean*, *verified*, *working*) are the ones in [EVIDENCE.md](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/EVIDENCE.md). Pages marked "Described, not included" elsewhere explain pieces tied to our machine.

## The problem we were solving
- **A phone-first owner.** The owner directs the work by voice from a phone and isn't an engineer. Claude does the technical work ([remote-control-setup.md](remote-control-setup.md)).
- **Many pieces of work at once.** Research, filing and discussion run side by side, not one session at a time.
- **Memory that survives sessions.** A new session must be able to answer the owner from the files, without the owner explaining again.
- **The record on our own disk.** The project's files live on an always-on Mac, under the owner's control. Sessions that change them run there.

## What we tried, in order
1. **Plain Claude Code on the Mac, reached from the phone.** We built it one capability at a time, each with a test the owner could run from the phone: reach a session, survive a restart, a start page, shared memory ([remote-control-setup.md](remote-control-setup.md)).
2. **Earlier workarounds** (a chat-bot relay and a publish loop) were retired when Remote Control and the projects beta arrived.
3. **The projects beta.** A cloud coordinator talks with the owner in one project chat and starts threads. Most threads run on the Mac through Remote Control, so they can work on the files. A few run in the cloud, for web research only ([projects-beta-loop.md](projects-beta-loop.md)).
4. **Laura's wrap-and-pickup loop on top.** Her loop assumes one person and one session at a time. Here several sessions run at once, the owner's words arrive by several routes, and the coordinator can't touch files. So we added pieces to keep her loop running in every session ([projects-beta-loop.md](projects-beta-loop.md), [where-we-left-laura.md](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/wrap/where-we-left-laura.md)).

## What worked, and how sure we are
| Piece | What it did | Tier |
|---|---|---|
| Pickup and wrap written into every thread brief, word for word | Threads start and end with her loop without relying on memory | Not separately tested; see the weak link below |
| A closing gate on the thread-message tool | A thread can't post its final message until a wrap has run and filed something | *Verified* (part of a 7-check dispatcher; self-test 37 of 37) |
| A wrap at every sitting, in a copy of the thread | Long discussions that never reach "done" now wrap after 45 quiet minutes | *Ran once clean* (one unattended night, 9 of 9 copies completed) |
| A shared state file split by area, with a guard | Several threads can write at once without breaking it | *Verified* (5 of 5 stub cases; 3 rule-breaking edits restored in the replay) |
| A chat keeper for the coordinator's chat | The coordinator's chat gets saved and wrapped from the Mac | *Ran once clean* |

No piece is at *working* yet: that needs a week of real use with an independent check written down.

## What didn't work, or still doesn't
- **Relayed work went unseen (now fixed).** When the coordinator handed the owner's words to an existing thread, every wrap detector dated "the owner's last message" by direct messages only. A thread that got new work by relay was never wrapped again: 26 threads in a week ([FAILURES.md](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/FAILURES.md)). **Fixed, ran once clean:** detectors now count a relay that carries the owner's own quoted words as the owner writing. In the hours after the fix, 14 sitting wraps ran, all completed, and every thread was wrapped after the owner's last message, relayed asks included.
- **The coordinator can't wrap itself.** It has no file access. A nightly job wraps a saved copy of its chat, and that copy is only as fresh as the last Mac thread that woke.
- **The brief is the weak link.** If the coordinator forgets "pickup first, wrap last" in a brief, only the closing gate catches it.
- **Our wrap had quietly stopped running.** It ran in 82% of threads for three days, then fell to 1 in 7, and the long discussions wrapped 0 of 15 times. A night job's cheap summaries made the record look complete ([FAILURES.md](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/FAILURES.md)).
- **A count that measured the wrong thing.** "Sittings wrapped: 85 of 101" was counting process ends, not sittings.

## What it costs
- **The coordinator can't touch your files.** Anything that reads or changes the record has to run as a thread on your own computer.
- **Relays hid work from the wrap**, as above. It took extra plumbing to make the loop see them.
- **Two memory stores.** The project keeps its own memory in the cloud, and the sessions on the Mac keep theirs in the project folder. They can drift apart unless something copies between them.
- **Some of the record lives off your disk.** Any Claude use sends your text to Anthropic. With Projects, the coordinator's chat and the project's memory are also *stored* there, and they reach your own files only when something saves them.
- **More moving parts.** Every gap above needed a background job, a gate or a sweep, and each one is a place to fail quietly.

## When not to use Projects
- You work in one session at a time, at a desk. Plain Claude Code with Laura's loop as written has none of the gaps above.
- You want every word of the record on your own disk without extra saving jobs.
- You can't keep a computer on for the threads that touch files.
- You don't want to maintain the background jobs that keep the loop whole.

## Questions we're still testing
- **We're weighing a move back to plain Claude Code on the Mac;** results will be added here.
- Does the relay fix hold for a week with an independent check?
- Can the coordinator's chat be saved promptly on quiet days?
- Does the timed wrap hold for a week with an independent check, which would earn it *working*?

## A note on Laura's method
Laura's loop is written for plain Claude Code, one session at a time. As far as we know, she doesn't run it inside Projects. Everything on this page is our adaptation, not her method, and the gaps above are ours.
