# What failed, and why

These are the failures that cost us the most, roughly in the order we hit them, each with its cause and what we do now. Known problems that are still open come at the end.

## Rules said seven times still got broken
- **What happened:** The always-on instructions had grown to about 24,500 words across 8 rule files, CLAUDE.md, an imported partnership essay, the memory index, project instructions and 7 start-up hooks. "Research live first" appeared in 7 places, "no option menus" in 6, and "check before claiming" in 5. Sessions still broke them.
- **Why:** Anthropic's own guidance says longer CLAUDE.md files reduce adherence, and that "adding IMPORTANT probably won't fix it". Studies agree: in IFScale, instruction-following falls as the count rises, and Lost in the Middle and Chroma's context-rot work show the middle of a long context is used worst. GitHub issues report the same: in long, rule-heavy sessions, only hooks held.
- **Now:** One page of 20 rules, each said once. Rules a script can check are hooks. Pages that only one kind of work needs load when that work starts. See [rules/rule-diet.md](rules/rule-diet.md).

## Skills that never fired
- **What happened:** A new research skill never loaded on a research question. Three older checking skills fired 0 of 4, 0 of 4 and 1 of 4 times on their own trigger phrases.
- **Why:** With 94 skills installed, the debug log said "Skill listing over budget: 94 skills, 58713 chars > 30000 budget". Claude Code drops descriptions from the least-used skills first, so a new skill reaches the model as a bare name. Many of the 94 were duplicates synced from claude.ai.
- **Now:** We trimmed the list to about 36 skills and 20,500 characters, and merged the three checking skills into one with a wider description. A UserPromptSubmit hook names the skill when the user's words ask for it. Check yours with the debug log ("over budget").

## The claim gate checked the wrong surface
- **What happened:** The Stop-hook claim gate passed its tests, yet the user kept reading unchecked claims.
- **Why:** A Stop hook sees only the terminal reply (`last_assistant_message`). The user reads a thread, where replies leave through a tool call. Nothing the owner actually read was gated.
- **Now:** A PreToolUse hook runs the same checks on the message-posting tool. **Lesson:** check that the gate guards the surface the person reads.

## Start-up pages that never arrived
- **What happened:** Settings said every session loaded 16 pages. ChatGPT runs started by our scripts got 1, and every log looked fine.
- **Why:** ChatGPT's command-line tool skips a project hook until that exact hook is approved, and it doesn't say so. We had checked the settings, never a session.
- **Now:** A nightly run asks fresh sessions to quote a line from each page ([replay/OTHER-TESTS.md](replay/OTHER-TESTS.md), test 6).

## Tests that weren't isolated
- **What happened:** Two `claude -p` write tests ran from a scratch folder but edited the real files.
- **Why:** The children took absolute paths from CLAUDE.md and plugin text. A working directory is not isolation.
- **Now:** Take a hash of the real targets before and after. Isolate with a git worktree or a throwaway HOME, or run tests read-only.

## Hooks that worked live but failed in tests (and the reverse)
- Inside Claude Code's sandbox, every SessionStart hook failed (EPERM creating its folder), so rules injected at start never reached test sessions. A test showed "unknown" where a live session answered correctly.
- The first link checker looked up DNS directly. Inside the sandbox that fails for every host, so Wikipedia read as "made up". A control set of 8 links (4 real, 3 fake, 1 bot wall) caught it before it shipped.
- **Lesson:** run every instrument on a known-bad and a known-good case before believing its number.

## Write-deny rules that weren't enforced
- `Write(path)` deny rules in a headless run's settings were not enforced. Claude's own warning said only `Edit(path)` rules are. Two background copies edited a file the prompt told them not to touch.
- **Now:** Use `Edit(...)` deny rules, plus a guard that checks the file by diff afterwards and restores it if the edit broke the rules.

## Too many hooks on one event
- A public issue (anthropics/claude-code#28372) reports sessions dying when 6 or more hooks fire on the same tool. We built one PreToolUse dispatcher with several checks inside it, not one hook per rule.

## The user's corrections never reached the page that loads
- **What happened:** A test showed sessions followed only 9 of 18 of the user's everyday corrections.
- **Why:** The wrap step sent each new correction to a memory note and a casebook. It never mentioned the corrections page, and nothing checked that the pages agreed. A correction landed in up to four places, and none of them was the one that loaded.
- **Now:** Each correction gets one full home, plus one line on a 12-line page that always loads. The wrap writes both, and a nightly check proves the page loads and stays under its cap. See [rules/corrections-load-test.md](rules/corrections-load-test.md).

## Some corrections can't be carried by a line at all
- "Research how a job is best done before proposing a method" held 1 time in 8, even with the rule loaded. These need a trigger that fires at the moment (a hook matching the user's words), not another line of text.

## The wrap stopped running, and the night net hid it
- **What happened:** Laura's wrap ran in 82% of threads for three days, then fell to 1 in 7. Across the long discussions, 0 of 15 sittings ended with a wrap.
- **Why, in three parts:**
  1. Our wrap ran when a thread posted "done". Long discussions stay open for days and never post it.
  2. The core of our wrap rewrote one shared state file, and most threads had been told not to touch that file.
  3. A night job wrote a local model's summary for every unwrapped session, so the record looked complete. It wrapped each session only once, so a three-day thread got day one only. It also mislabelled a proposal as "Decided".
- **Now:** Wraps run at the end of every sitting, in a copy of the thread (see [wrap/sitting-wrap.md](wrap/sitting-wrap.md)). The shared file is split by area, so each thread edits only its own line, as Laura's layout does. The night net uses a copy of the real session, not a summary.

## A cheaper model's summary is not a wrap
- The local model's night summaries read as complete, and that was the danger. In the same thread, a wrap run from the full context found an open question still owed to the user. It also noticed that a lukewarm answer was a lean, not a yes. The summary had neither, and it called a proposal "Decided".

## Checks that measured the wrong thing
- A dashboard row said "sittings wrapped: 85 of 101, FAIL". It counted *process ends*, not sittings: one thread was 10 of the 101. Most of the "misses" were machine runs with no human in them, or sessions rewrapped by hand on a date the counter didn't know about.
- **Lesson:** before filing a number, say what it counts, what it leaves out, and its denominator.

## The replay that showed no gain
Our largest experiment has its own list of failures: [replay/WHAT-DIDNT.md](replay/WHAT-DIDNT.md).

## Open problems, and two we've since fixed
1. **Work relayed into a thread is invisible to every wrap detector.** In the projects beta, a coordinator often hands the user's words to an existing thread. Our detectors date "the user's last message" only from a direct message, so a thread that got new work by relay is never wrapped again. That covered 26 threads in a week, 7 of them since the timed wrap went live. **Now fixed (ran once clean):** Detectors now count a relay that carries the user's own quoted words as the user writing. In the hours after the fix, 14 sitting wraps ran, all completed, and every thread was wrapped after the user's last message, relayed asks included.
2. **The claim gate counts any tool call as "a check".** In a working thread almost every turn has tool calls, so that one check rarely fires. A sharper version would need to know which tool checked which claim.
3. **The cloud coordinator can't wrap itself.** It has no file access. A nightly job reads a saved copy of the project chat and routes from that, but the copy is only as fresh as the last thread that saved it.
4. **Night jobs couldn't commit their own work** until the owner allowed it in settings. That's fixed now (it's listed here because the gap hid work: one check found 34 tracked files sitting uncommitted).
5. **Nothing here is labelled *working* yet.** That label needs a week of real use with an independent confirmation, and nobody has written that confirmation down for even the oldest pieces.
