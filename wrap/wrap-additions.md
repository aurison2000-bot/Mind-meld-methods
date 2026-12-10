# Our additions to Laura's /wrap

> **Described, not included:** the closing gate, the night net and the state-file guard named below are tied to our machine. The additions themselves are text, so you can paste them under Laura's `/wrap`.

Use Laura Ackerman's `/wrap` from [github.com/lsnackerman/raw-clauding](https://github.com/lsnackerman/raw-clauding) (`Core/skills/wrap/SKILL.md`) word for word, then add these below it under a "Local additions" heading. Where an addition and her text seem to differ, do hers first and then the addition. Her text is CC BY-SA 4.0, so these additions share that licence.

**A. When to wrap: in threads too, and at every sitting**
- Run the wrap in the thread that did the work, before its closing "done:" line.
- A gate holds the close until a wrap has run since the last close and filed something, or said "nothing to route". The gate checks that the wrap filed something, not only that it was called.
- When the user has been away for 45 minutes, a background job runs the wrap in a fork of the thread ([sitting-wrap.md](sitting-wrap.md)).
- A night net wraps any session that ended with no wrap, also in a fork of that session. It never uses a summary.

**B. Three more things to surface in step 0**
- **Dead ends:** what was tried and failed, and why.
- **Assumed, not checked:** what this session took as true without looking.
- **Shape and resonance:** which of the user's ideas took clearer shape, and which found resonance (a source, another of their ideas, or another part of the work that rings with it). If none did, say so: a session that only built machinery is worth noticing.

**C. More routes for step 1**
- A dead end goes as one line in the task's own file: "tried X, failed because Y".
- An unchecked assumption goes to the state file, if the next step depends on it, or otherwise to the task file.
- **A correction from the user** goes to its full entry (their words, the date, the case) and, if it applies in every conversation, to one line on the capped everyday page, where a line goes in only if another comes out. A nightly check proves the page loads.
- A question owed to the user goes on their one waiting list.
- Work the user dropped this session: the reply ends "dropped: <what>, because <their reason, in their words>; for good" or "…; back when <event or date>", never just "later".

**D. The state file is edited by area**
A thread changes only its own name-plus-pointer line, appending and then pruning, as she describes. One owner thread does the full rewrite. Keep the file under 2,000 characters. After any change, a script lists every line that vanished, and each one must be accounted for: done, moved (name where), or dropped with a reason.

**E. Capture in a coordinator-and-threads setup**
Save the thread's own session word for word, then the project chat. See [projects-beta-loop.md](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/projects/projects-beta-loop.md).

**F. If the session changed the setup itself** (a rule, hook, skill, script or setting), add one entry to the build log: what changed, why (in the user's words), and the test.

**G. One more skill-check question**
Did any local addition get in the way of her steps? If so, fix the skill now.

**H. A space for the next Claude**
If this session left Claude with something worth telling the next Claude about working here, something no rule says, it may write a short dated note in a folder kept for that. Nothing asks for it and nothing counts it. In Laura's words about her AI's journal: if it were required, "it becomes prescriptive and or performative".
