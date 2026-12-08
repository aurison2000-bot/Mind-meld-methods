# The proposal: one shared repo of method files, read by everyone's Claude

## What we're proposing, in one paragraph
One shared GitHub repository. Each person who wants to join adds one folder of their method files: their wrap and pickup skills, their rules files, their hooks, and above all a short note on what worked and what failed. Personal details are taken out first. Nobody has to read the whole thing. Anyone can point their own Claude at the repo and ask it what works, where people differ, and what nobody has solved yet. The answers get written back into the repo as reports, so each person's reading helps everyone.

## How everybody reaches it
- **Reading:** if the repo is public, anyone can read it in a browser, and any Claude can read it with `git clone` and no account at all. If the group would rather keep it private to start with, the person who creates it invites each member's GitHub account. Reading then needs that account, and Claude Code reads it through the `gh` command once the member is signed in.
- **Adding your folder:** use a pull request, which the repo owner merges. A non-engineer can do the same from the GitHub website ("Add file", then "Upload files"), and GitHub turns that into a pull request. Or your Claude can do it for you with your yes.
- **Staying current:** `git pull`, or the reader agent pulls before each run.
- **Who decides:** one person owns the repo and merges, and a second person reviews each new folder for leaks before it merges. That's a suggestion, and the group should decide.

## Proposed layout of the shared repo
This matches what the community already uses: Anthropic's Agent Skills format (`skills/<name>/SKILL.md`), Claude Code plugins (`.claude-plugin/plugin.json`), Laura's `Core/rules` and `Core/skills`, and the "patterns" folders in the bigger awesome-claude-code collections.

```
hive-mind/
├── README.md                 what this is, how to join, the privacy checklist
├── TEMPLATE/                 copy this to start your folder
├── contributors/
│   └── <handle>/
│       ├── README.md         who you are in one line (no private detail), your setup in five lines
│       ├── EVIDENCE.md       each piece: what it fixed, the test, its tier (ran once clean / verified / working)
│       ├── FAILURES.md       what didn't work and why  ← the most useful file
│       ├── rules/            your CLAUDE.md or rules files, stripped
│       ├── skills/<name>/SKILL.md
│       ├── hooks/            with a test for each
│       └── patterns/         methods that aren't files
├── reports/
│   └── <date>-<who ran it>.md   what a reader agent found across everyone
└── tools/
    ├── leak_check.py         run before every pull request
    └── pool-reader/SKILL.md  the reader agent (below)
```

Two rules keep it useful:
1. **Every claim names its test**, or it says "untested". A pooled set of untested advice is just another awesome-list.
2. **Failures count as contributions.** A folder that holds nothing but a good FAILURES.md is welcome.

## How the reader agent works
[`skills/pool-reader/SKILL.md`](skills/pool-reader/SKILL.md) tells a Claude to:
1. Pull the repo and list every contributor folder.
2. Read each folder's README, EVIDENCE and FAILURES first, then its skills, rules and hooks.
3. Sort what it finds by **problem**, not by person: session handoff, wrapping, rule-following, skills not firing, context length, memory across sessions, testing method changes, and so on.
4. For each problem, report:
   - **Converged:** two or more people solved it the same way, with tests.
   - **Differ:** people solved it in different ways, and why that might be (setup, tools, goals).
   - **Unsolved:** at least one person names it as a failure, and nobody has a tested fix.
   - **Worth trying for <reader>:** pieces that fit the reader's own setup, each with its source folder and its evidence tier.
5. Write the report to `reports/<date>-<handle>.md`. Every line cites a file path in the repo, and no claim goes beyond what the files say.

## How it would work for us
- **Our folder going out:** this package becomes `contributors/<our handle>/`. Nothing goes out without the owner's explicit yes. The leak check runs and its result is shown to the owner before each push.
- **The pool coming in:** a read-only clone lives in one folder in our own tree. When the owner asks, or on a schedule the owner agrees to, our Claude pulls it, runs the reader, and files its report beside our other research reports.
- **Our own record never goes into the pool.** Only what is in our contributor folder is shared.
- **What we take from it:** each "worth trying for us" item comes to the owner as a yes or no, with its source and evidence. Our normal rule holds: research it, test it on a small sample, then adopt. Nothing gets installed just because it was in the pool.
- **Giving back:** when we test someone's piece, we add the result to our EVIDENCE.md and credit their folder. Over time the pool collects tested results from many setups, not just claims.

## Open questions for the group
- Should the repo be public from day one, or private until the first few folders are in?
- Which licence? Laura's material is CC BY-SA 4.0, and anything built on it, wrap additions included, takes the same licence. Using one licence for the whole repo is simplest.
- Who owns the repo, and who reviews new folders for leaks?
