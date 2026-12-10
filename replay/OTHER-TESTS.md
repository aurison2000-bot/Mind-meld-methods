# The smaller tests from the same week

Nine things we tried around the replay. Each says what we counted and what weakens it. One project, small samples.

## 1. A dress rehearsal on 20 sessions
Before the full run, we ran Laura's whole wrap over 20 old sessions in a copy of the project. [S15]
- **It filed 96 items.** A shortened version of her wrap, run earlier over the same sessions, had filed 23. On 9 of the 20 the short one found nothing and the whole one found something real.
- **39 of its changes to rules and skills were checked against the records:** 33 right, 6 wrong, duplicated or overbuilt.
- **Two AIs were better than one.** ChatGPT had made a list of what each session might lose, and that list already held the raw item behind each of the five biggest catches. Claude's part was checking each against today's files and putting it somewhere.
- **The best catches were about the present:** a false "it passed" told to the owner days earlier, and items a clean-up had just dropped.
- **Weak spots:** it isn't a clean contest, because the whole wrap started from files that already held the short one's work. It cost $2.89 a session at list price against about $0.35.

Then **ChatGPT alone ran all 20.** It finished every one, and the log said "ok" 20 times. Read by hand, it had deleted one of the owner's rules, filed its own lessons as if they were the owner's corrections, and put the same case in three places. [S18] **"It ran" and "it's good" are different checks.**

## 2. Folding 334 lessons into 14 principles (a dry run, never used)
One page had grown to 334 lessons. We sorted them under 14 principles, one line each, with the owner's own words kept under it and the full lesson moved to a second page. [S14]
- The page went from 54,763 to 16,994 bytes. A script confirmed that all 334 lessons were still there, word for word, and that every quote of the owner's was still on the page.
- A second AI sorted the same 334 without seeing the first sort. **They agreed on 240 of 334 (72%).** Mostly they split between two neighbouring principles.
- **So:** a script can prove nothing was lost. It can't prove a lesson went to the right place, and about one in four was a judgment call.
- **A trap in our own check:** counting quotes across the whole page gave the wrong answer. Counting lesson by lesson fixed it.

## 3. Two ways of keeping lessons, read side by side
At session 33 we compared two sets of pages made from the same sessions. One AI read both, so this is an opinion, not a score. [S2]

| | Lessons filed under the rule they belong to (Laura's way) | Everything on one page, then merged once |
|---|---|---|
| Good | Loads beside its rule. Kept more of the owner as a creative partner | Named principles. Far quicker to use |
| Bad | One rule page turned into a catch-all of 38 near-copies | Abstract. A side page her method doesn't have |

Our reading: **file it her way, but merge it like the other.** A lesson with no obvious home lands on whichever page is nearest, so watch for one page growing faster than the rest.

## 4. Adding our own extras back, one at a time
We stripped our setup back to Laura's method and tested each of our extras before letting it back in. Eight were planned. **One stayed, six stayed off, one wasn't run.** [S11]
- **The one that stayed:** small checks that block an exact slip (4 of 4 bad cases caught, 4 of 4 good ones passed).
- **A win that was a leak.** A note about the owner's way of asking looked like 4 of 8 against 0 of 8. The search behind it had found the old conversation itself and read the answer from it. **If the answer is anywhere the test can reach, the test is broken.**
- **A page that was never read.** One page was scored on four replies before we saw that it hadn't loaded in any of them. Check that it arrived before you score it.
- **Hooks that run at start-up can't be tested from inside a sandboxed session.** They all fail there.

A ninth, tested later, stayed on: **a one-line log of what each AI just finished,** shown when a session starts. Fresh sessions answered six of the owner's real questions ("so that's what's running now?"), and a blind grader marked them twice: 52 and 49 of 72 without it, 57 and 59 with it. A narrow win, all of it on "what's running now". [S11]

## 5. Getting a skill to run at its moment
Nine of Laura's skills hadn't run once in 108 sessions. A hook that spots the moment and tells Claude to load the skill: [S19]
- Worded gently ("if this plainly isn't that moment, say so"): **0 of 4.**
- Worded directly: **3 of 3,** against 0 of 3 with no hook.
- **What it doesn't show:** that the moment was right. Read by hand, only about 6 of 22 matches were. The hook now fires only when the owner's words name the thing ("gut check", "second opinion").
- **Also found:** an old copy of two of her skills in the personal skills folder was running instead of her current ones. Claude Code prefers the personal copy, and nothing warns you.

## 6. Does each AI get the pages you think it gets?
Our settings said every session loaded 16 pages. Asked to quote a line from each, ChatGPT runs started by our scripts could quote **1 of 16**. The folder was trusted, but the start-up hook hadn't been approved, so it skipped without a word. After the fix: 16 of 16. [S20]
**Copy this:** start a fresh session with no tools, ask it to finish one line from each page, and add one page it *shouldn't* have. Run it nightly. Reading the settings proves nothing.

## 7. Learning about the owner without growing the pages
We had an AI read the notes for what it's like to work with this owner. It listed 24 findings. The findings are private, but how we filed them isn't: [S16]
1. The owner confirmed them in the conversation first.
2. Each went into a line that already existed, or wasn't added.
3. Old change notes came off the page in the same edit.
4. One was about a moment (asked what a piece of work is for, start from the owner's goal), so it became a trigger and not a line.

The page ended shorter (4,023 to 3,453 bytes). Whether the owner notices isn't known yet.

## 8. Running old corrections again as a test
A test from four days earlier, 20 situations built from the owner's corrections, run again on the same short pages. **33 of 40 on today's version, 35 of 40 on the version from then.** The grader wobbles by about one, so nothing much had changed. About $2.35 at list price. Worth running when a rule page changes, not every night. [S21]

## 9. Borrowing from similar projects
We tried ideas from three public projects on our own sessions before adopting any. **One was kept:** the one-line log in test 4. A tool for catching corrections saw 4 of 1,195 messages, because our messages arrive in a wrapper it skips. A check for stale notes raised 2,435 flags, none of them real. They're built for other setups, and neither result says anything about how they work there. **Try it on your own data before installing.** [S21]
