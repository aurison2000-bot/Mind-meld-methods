# How we did it

## The run
1. **Choose the sessions.** Out of 302 sessions in which the owner corrected the AI, we took the 50 with the most corrections and the 10 with the most ideas. Those 60 hold 571 of the 1,099 corrections. [S1]
2. **Make a "day one" copy.** A copy of the project with our learned pages, memory and private files removed. Laura's files in it were checked byte for byte against her repo: 113 of 113 matched. [S14]
3. **Replay one session at a time, oldest first.** A second AI (ChatGPT) reads the saved conversation, does Laura's pickup from the files the last session left, then her full end-of-session wrap. It changes files only in the copy.
4. **Save each step.** One commit per session, so anyone can see what each session changed, and the next one starts from there.
5. **Score separately.** After her steps, a scoring pass lists the mistakes and ideas in the session, each tied to the owner's own words.
6. **Leave it running.** It pauses at a set point on the weekly allowance and resumes after the reset with nobody there. [S2]

All 60 finished. One failed at first and passed on a second try. [S1]

## Where we departed from Laura's method
We kept a numbered list. None of these has been shown to work better than hers. [S13]

| What we did differently | Why | At the end |
|---|---|---|
| A fresh AI wraps from the saved record, not the one that lived the session; and it's ChatGPT, not Claude | A replay has no other way; the owner had ChatGPT allowance to spare | Kept |
| No person in the loop. When her pickup asks "is this right?", the owner's first messages from that day stand in | The conversation already happened. In 10 sessions checked, those messages fitted the session's real subject in 5, partly in 3, not in 2 [S2] | Kept. So nothing here tests the partnership, which is the heart of her method |
| Her start-up pages are pasted in, and her two automatic scripts are run by our script | ChatGPT doesn't load or run them by itself | Kept |
| A list of mistakes is written for each session, and alarms watch page sizes | To measure. It runs after her steps | Kept, outside her method |
| From session 34, each wrap is told to merge lessons into existing rules | Her pages say to, but no step of her wrap leads there, and after 33 sessions nothing had been merged | Kept. So sessions 34 to 60 aren't her method exactly as written |
| Our edited wrap; our own "first job" of hunting for mistakes; a cut-down pickup; a ban on rewording; a script that trimmed by length; leftover pages of ours in the copy | Habit, worry about losing the owner's words, or bugs | **All put back to her way before the final run** |

**Also not clean:** the copy still held the project's later research notes and our own skills, so it knew some things it shouldn't have. Two redundant sentences came out of the prompt at session 37. [S13]

## The tests
- **Does a lesson change behaviour?** Cut an old conversation just before a known mistake. Give a fresh Claude that moment, eight times with each set of pages: none, the starting pages, the learned pages. Two graders (ChatGPT and another Claude model) mark each reply without knowing which pages it had. Write the pass rule before generating anything.
- **Does the owner explain less?** Take 200 of the owner's messages. Two AI judges read each one and what came before, without seeing each other's answers: did the owner have to repeat something, and was earlier thinking picked up?
- **Did it find what we already knew?** Two judges check each of our lessons against the replay's, and the other way round, with planted right and wrong answers to test the judges.

## Try it on five sessions
Read [BEFORE-YOU-RUN-ONE.md](BEFORE-YOU-RUN-ONE.md) first: it says what we would do differently.

1. Work in a copy. Keep the original out of reach, by a setting and not only by an instruction.
2. Use the method's own text. Compare what will run with the author's file, and ask a fresh AI to quote the pages it loaded.
3. Run five sessions in order. Before the next one, ask: **what will it read that the last one wrote?** If the answer is "nothing", you aren't testing a method that learns.
4. Open the pages after session five. Are they getting shorter and clearer, or only longer?
5. Before running more, count how often you repeat yourself now, so you have a "before".
