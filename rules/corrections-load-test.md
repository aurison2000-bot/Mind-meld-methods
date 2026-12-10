# Testing which rule setup actually changes behaviour

**The question:** does the user's list of corrections reach a session, and which version of the list works best? Everything was decided by a test with pass marks fixed in advance, not by opinion.

## Method
1. **20 situations,** each written so one specific correction would change the reply. Situations 1 to 9 test everyday corrections, 10 and 11 corrections that only apply to one topic, 12 to 14 controls, and 15 to 20 picks from a second model (ChatGPT).
2. **Setups, each a different set of always-on text:**
   - **A:** the core rules only.
   - **B:** the core rules plus the old 2,000-word corrections page.
   - **C and D:** the core rules plus a 10-line list, written once by Claude (C) and once merged with ChatGPT (D).
   - **E:** after a fix, the core rules plus a new 12-line page.
3. **Two replies per situation per setup,** run headless.
4. **A blind grader** saw the replies shuffled, with no labels, and marked each PASS or FAIL against the pass marks.
5. **A leak check** confirmed no lab file reached the test sessions. A session in the test setup did not know the lab's start-up check phrase.
6. **Cost:** about $5 for the first run and $2.25 for the retest, at API prices.

## Results (PASS out of 40)
| | A core only | B long page | C ten lines | D merged ten | E 12-line page |
|---|---|---|---|---|---|
| Everyday corrections (1 to 9) | 9/18 | 16/18 | 18/18 | 15/18 | **18/18** |
| All 20 situations | 19/40 | 28/40 | 31/40 | 31/40 | **33/40** |

The retest of A came out at 23/40.

## What it showed
1. **The corrections weren't reaching sessions.** Without them, sessions failed every run on some of them, for example saying the ask back before a run, and giving the intention first with a before and after.
2. **A short list beat the long page,** in every group and overall.
3. **Some corrections can't be carried by a line.** "Research how a job is best done before proposing a method" passed 1 time in 8 even when it was written into the setup. It became a hook (see the method trigger in [../hooks/research_trigger.py](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/checks/hooks/research_trigger.py)).
4. **The cause of the gap was plumbing:** the wrap step filed each new correction everywhere except the page that loads.

## What weakened it, said plainly
- Two of the three controls were badly built. One asked for a list the test sessions couldn't see, so every careful session refused to guess and was marked FAIL. They were rewritten for the retest.
- One situation clashed with a core rule, so most sessions refused the behaviour it tested. It was rewritten too.
- Two runs per cell is a small sample, and C's ten lines were picked from the same list the situations came from, so C's 18/18 is a ceiling.

## The fix that came out of it
- Each correction now has one full home (the user's words, the date and the case), plus at most one line on a 12-line page that always loads.
- The page has a hard cap: a new line goes in only if another comes out, and the swap is logged.
- The wrap writes both places. A nightly script proves the page still loads and stays under its cap.
