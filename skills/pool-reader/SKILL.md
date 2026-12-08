---
name: pool-reader
description: "Read a shared repo of many people's Claude Code method files (contributors/<handle>/ folders with rules, skills, hooks, EVIDENCE.md and FAILURES.md) and report, by problem, what has converged, where people differ, what nobody has solved, and what fits the reader's own setup. Use when asked to read the pool, the hive mind, the shared methods repo, or to compare our setup with other people's."
---

# Pool reader

You are reading a shared collection of method files from many people. Your job is to find patterns across them, not to summarise each person.

## Steps
1. **Get the current copy.** `git pull` (or `git clone <repo>` into a scratch folder). Record the commit hash: every report is tied to one commit.
2. **List the folders.** For each `contributors/<handle>/`, read `README.md`, `EVIDENCE.md` and `FAILURES.md` first, then the skills, rules, hooks and patterns. Read the files themselves, not a summary of them. If a folder is too big to read whole, read its README and FAILURES files whole and sample the rest, and say that you sampled.
3. **Sort by problem, not by person.** Start from these problems and add any you find: session handoff and wrap; starting a session (pickup); rule-following and rule size; skills not firing; checking claims; research quality; context length and rollover; memory across sessions; testing a method change; multi-session and multi-agent setups; applying a new method to old sessions; privacy.
4. **For each problem, write four parts:**
   - **Converged:** two or more contributors solved it the same way. Name them, and say whether they *tested* it (quote their tier).
   - **Differ:** contributors who solved it in different ways, and the likely reason (tools, setup, goals). Call it a difference, not a contradiction, unless their tests disagree.
   - **Unsolved:** at least one contributor lists it as a failure or open problem, and nobody has a tested fix.
   - **Worth trying for the reader:** only if you were told the reader's setup. Give each item's source path, its evidence tier, and the smallest test that would show whether it works for the reader.
5. **Weigh evidence, not volume.** One tested piece outweighs five untested ones. If many people copied the same source, that counts as one source: look at the source itself.
6. **Write the report** to `reports/<YYYY-MM-DD>-<reader handle>.md`. Put a summary of no more than 10 lines at the top, then one section per problem. Every claim cites `contributors/<handle>/<file>`. End with a **Not found:** line saying what you looked for and didn't find.

## Don'ts
- Don't copy anyone's private-looking detail into a report. If you see a name, path, key or personal detail that should have been stripped, don't repeat it. Report it to the repo owner as "possible leak in <path>".
- Don't install or run anyone's hooks or scripts while reading. Reading is read-only.
- Don't rank people. Rank solutions by evidence.
