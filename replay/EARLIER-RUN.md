# The earlier run: 262 old sessions, December 2026

> **Read this first (added after the later run).** Three things on this page need correcting.
> 1. **It wasn't Laura's method as she wrote it.** It used a shortened version of her wrap, and it barred changes to rules and skills. And it worked on files that already held everything up to that day, so it couldn't show what the method would have taught along the way. [README.md](README.md) covers the later run, with what we changed and what that showed.
> 2. **"Add beside and never rewrite" was a mistake.** It made our pages grow without end ([WHAT-DIDNT.md](WHAT-DIDNT.md)). Let the method rewrite, and check that nothing was lost.
> 3. **The proof covers filing only.** It shows items were put where the log says, not that anyone worked better afterwards.

**The problem it solves:** you adopt a wrap step (Laura's `/wrap`, or your own), but you already have months of sessions that ended without one. Open questions, promises, the user's corrections and half-formed ideas from those sessions are sitting in transcripts nobody will read again. The new method helps the future, and the past stays lost.

**What we did:** we ran the wrap over every old session that ended without one, **one session at a time, in date order**, as if a wrap had been running since then. Each wrap could see what the earlier ones had already filed, so it didn't file the same thing twice, and it could tell when a later session had already closed an item.

## Method
1. **List the unwrapped sessions.** Use every session transcript since your start date, minus those that already called the wrap. We found 262 local sessions over ten weeks, plus 41 cloud chats recovered from a claude.ai data export.
2. **Pick the input for each session.** We compared two options on 5 randomly picked busy sessions:
   - **Full copy:** resume the actual session with `claude -p --resume <id> --fork-session`. The fork has the whole context and the original stays untouched.
   - **Saved record:** a cheaper model reads the word-for-word text of the session (the user's words and Claude's replies; long tool output shortened).
   - **Result:** neither found everything the other found. The full copies found 5 items the records missed, and the records found 6 the copies missed. The copies cost 4.5 times as much (1.68M against 0.40M tokens). Most of the difference is run-to-run variation in what a reader notices, not the input itself.
   - **Decision:** saved records for every session, then a **second reader pass** over the busiest sessions. That catches more than switching to full copies, at about a quarter of the cost.
3. **Run in date order, one at a time.** Use the same wrap prompt as a live sitting wrap: surface what's open, check each item against the files, route it to its one home, add beside and never rewrite (a mistake, see above), and say "nothing to route" when that's the truth. A guard checks the shared state file by diff after each run and restores it if a run broke the rules. It refused 3 runs.
4. **Second reader:** we ran it on every session with 15 or more of the user's messages (193 sessions; 192 ran, and the remaining one had already had a full-copy wrap).
5. **Proof, not scores:**
   - **Our own sample:** we drew 10 routed items at random and checked each at the line where it was filed. 10 of 10 were where the log said, and 9 of 9 that quote the user match the owner's words exactly, 6 of them by message id.
   - **A cold check by another model:** ChatGPT got 20 items, each with its routing entry and the source passages, and no reasoning of ours. It had no dispute with 8. It disputed 12, and checked at the source, 10 of those disputes fell. 1 was a reading of the user's words (now labelled as one) and 1 stayed unchecked.
   - Across all 30, none was filed wrongly. Twice, the packet we built for the checker was at fault, not the filing.

## What came back
- 333 routed items that name their home: 115 open threads and loose ends, 74 questions owed to the user (now one list, by subject, oldest first), 65 corrections from the user, 49 updates to project files, 24 records of finished work, and 6 research items.
- "Nothing to route" for 141 sessions on the first read and 132 on the second. That is a useful result too: those sessions really were closed.

## Cost
- **Tokens:** 33.5M fresh (written plus output) and 214M re-read from cache. The first pass took 16.0M, the second reader 12.9M, the cloud chats 3.7M, and the two full copies 0.9M.
- **Money:** it all ran on a subscription through `claude -p`. At API prices, the cheaper-model runs alone would come to about $165.
- **Time:** about 5.3 hours unattended, run overnight.

## Limits
1. A replay can't change what later sessions did. It files only what is still open today. An ask that a later session quietly dropped shows up as open, not as "dropped on <date>".
2. Sessions whose transcript is gone can only be read from a saved record, which shortens tool output.
3. The cloud chats from the export stop at the export date. A cloud chat with no transcript after that can't be replayed.

## To do it yourself
- You need a wrap prompt that can run without a person present: no posting, no messaging and no new work.
- You need one home per kind of item. Without that, a replay just spreads duplicates around.
- Start with 5 sessions both ways (full copy and record) on your own data before choosing an input.
- Pick the proof sample at random, with a fixed seed, and check each item at the file and line where it landed.
- Get a cold check from a different model that sees only the item and its source.
