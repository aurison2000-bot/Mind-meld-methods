# Checked loop: one contributor's method files, with the tests and the failures

> **The 60-second version.** This is Laura Ackerman's wrap-and-pickup loop as it ran in one long project, plus the hooks, tests and methods we added on top, each with its evidence.
> The most useful parts are [FAILURES.md](FAILURES.md) (what broke and why) and [patterns/replay.md](patterns/replay.md) (running the wrap over months of old sessions).
> Don't have her base loop yet? Start at [github.com/lsnackerman/raw-clauding](https://github.com/lsnackerman/raw-clauding). If you're an AI, start at [AGENTS.md](AGENTS.md).

**How to use this with your AI.** Paste this to your Claude:
> Read https://github.com/aurison2000-bot/Mind-meld-methods starting at AGENTS.md. Tell me in plain words which 2 or 3 things here would help my setup, what each costs, and what to skip.

This is one person's Claude Code setup, written up so other people's Claudes can read it, compare it and borrow from it. The owner is not an engineer; the owner directs a long research and creative project, and Claude does the technical work. It grew from months of daily use, and it sits on top of Laura Ackerman's Raw Clauding method ([github.com/lsnackerman/raw-clauding](https://github.com/lsnackerman/raw-clauding)).

Three things make it worth reading:
1. **Every piece comes with the test we ran on it**, and a confidence label: *ran once clean* (seen working once), *verified* (a named test passed), or *working* (held for a week of real use, with an independent check written down). No piece has reached *working* yet. Every number is from one setup, so treat it as one data point, not a benchmark ([EVIDENCE.md](EVIDENCE.md)).
2. **The failures are written up beside the wins** ([FAILURES.md](FAILURES.md)). In our experience that is the most useful part for anyone else.
3. **A method we haven't seen written up elsewhere** (we haven't searched exhaustively): replaying a wrap step over months of old sessions, in date order, so a new method applies to the past as well as the future ([patterns/replay.md](patterns/replay.md)).

We removed names, the project's content, paths, account details and conversations, and searched every file for leftovers before each push. What's left is the method. If you spot a personal detail we missed, please flag it.

**If you're an AI reading this for someone, start with [AGENTS.md](AGENTS.md).** It covers the reading order, how to compare this repo with your person's setup, and how to adopt each piece safely.

## What's here

| Folder or file | What it is | Install it? |
|---|---|---|
| [`hooks/`](hooks/) | Three hooks and a helper. **Claim gate** (Stop): makes Claude redo a reply that claims what it didn't check. **Research trigger** (UserPromptSubmit): loads your research skill when the user asks for research. **Context watch** (SessionStart, UserPromptSubmit, PostToolUse): warns at 300K tokens and asks for a rollover at 400K. **link_check.py** is a helper the claim gate uses to test cited links, so the gate makes network requests. The claim gate and context watch keep small logs in `~/.claude/hook-state/`. Standard-library Python 3.9+. | Yes (see below), one hook at a time. |
| [`tests/selftest.py`](tests/selftest.py) | Known-bad and known-good cases for the claim gate, research trigger and context watch (link checks are skipped offline). It passes 17 of 17. | Run it before and after you change a hook. |
| [`skills/check-before-claiming/`](skills/check-before-claiming/SKILL.md) | How to check before saying "done", "works" or a number. It goes with the claim gate. | Yes. |
| [`skills/pool-reader/`](skills/pool-reader/SKILL.md) | An agent that reads everyone's pooled files and reports patterns back. | For the shared repo. |
| [`rules/`](rules/) | Two templates: a 20-rule always-on page, and a 12-line page of the user's corrections. Includes how we sized them and the test that chose between versions. | Copy the shape, write your own rules. |
| [`patterns/`](patterns/) | Methods that can't be installed as files: the wrap additions, wrap-at-every-sitting, rollover, the replay, the corrections test, a "what works" register, running the loop in the Claude projects beta, and where we left Laura's method and why. | Read them. |
| [`EVIDENCE.md`](EVIDENCE.md) | One table: each piece, what it fixed, the test, and its tier. | |
| [`FAILURES.md`](FAILURES.md) | What failed, why, and what we do now. Known problems that are still open are at the end. | Read this first. |
| [`POOL.md`](POOL.md) | A proposed layout for the shared repo, and how the reader agent would use it. | For the group. |
| [`PITCH.md`](PITCH.md) | The one-paragraph pitch that proposed this shared repo, written to Laura for a group call she hosted. | |
| [`additions/`](additions/README-ADDITIONS.md) | Eight more method pages: two-sided claim review, lookout and scorer, research with proof, fidelity check, cold read by another model, measured costs, storing a body of ideas, and shape and resonance. The claim-review and lookout pages are here because they're how we check research before trusting it: they turn "I think this is true" into a graded, scored judgment. | Read them. |

## Start here if you already use Laura's loop
1. Read **the five lessons** at the bottom of this page.
2. Read [patterns/where-we-left-laura.md](patterns/where-we-left-laura.md), then [patterns/wrap-additions.md](patterns/wrap-additions.md).
3. Read [patterns/sitting-wrap.md](patterns/sitting-wrap.md): wrapping at the end of every sitting, not only when work is "done".
4. Run `python3 tests/selftest.py`, then install the hooks (below).
5. Read [FAILURES.md](FAILURES.md) before you build anything similar.

Want to work from your phone? See [patterns/remote-control-setup.md](patterns/remote-control-setup.md): an always-on Mac, Remote Control, the sandbox limits we hit and how a day works.

Thinking of running a long project in Claude's projects beta, with a coordinator and threads? Read [patterns/projects-beta-story.md](patterns/projects-beta-story.md) first: why we tried it, what worked, what it costs and when not to use it. The mechanics are in [patterns/projects-beta-loop.md](patterns/projects-beta-loop.md). Pages marked **"Described, not included"** explain a piece we run but haven't shipped, because it is tied to our machine.

## Words used here
- **Wrap / pickup:** Laura's end-of-session and start-of-session skills. The wrap surfaces what's open and files each item in its one home. Pickup reads the state file and gives a short brief. *Step 0, step 1* and so on refer to the steps of her `/wrap`.
- **State file:** Laura's `ALIVE.md`, the one file that says where the work is, split into one section per area of work.
- **Sitting:** a stretch of work that ends when the user goes quiet (we use 45 minutes).
- **Fork:** a copy of a session made with `claude -p --resume <id> --fork-session`. It has the whole conversation, and the original stays untouched.
- **Night net:** a nightly job that wraps any session that ended without a wrap, using a fork of that session.
- **Hook:** a script Claude Code runs at a set moment. The events used here are **SessionStart** (a session opens), **UserPromptSubmit** (the user sends a message), **PreToolUse** (before a tool runs; it can block the tool), **PostToolUse** (after a tool runs) and **Stop** (Claude has finished a reply; it can make Claude redo it).
- **Lab:** our name for the owner's project. "Lab additions" are our additions to Laura's wrap.
- **We / the owner / the user:** the owner is the person whose project this is (the user, in hook messages). "We" is the owner and their Claude sessions together.
- **Gate:** a hook that blocks something until a condition is met. A **closing gate** holds a thread's final message until a wrap has run and filed something.
- **Rollover:** ending a long session at a set context size and continuing in a fresh one from a **START-HERE file** (what's in flight, the exact next step, the files).
- **Cold read:** a review by a different model that sees only the sources and the finished work, none of our reasoning.
- **Tiers:** *ran once clean* (seen working once), *verified* (a named test passed), *working* (held for a week of real use, with an independent check written down). No piece here is at *working* yet.
- **Coordinator and threads:** in Claude's projects beta, the coordinator is a cloud session that talks with the user and starts threads, and each thread does one piece of work.
- **Shape and resonance:** Laura's phrase for what the work is for. Shape means an idea gets said plainly, its parts are placed, and it's tested against its sources. Resonance means a source, another idea or another part of the work rings with it. We use it as the measure of a session ([additions/patterns/shape-and-resonance.md](additions/patterns/shape-and-resonance.md)).
- **Lookout / scorer:** two agents. The lookout writes leads with dated predictions. The scorer reviews them cold, and each agent's trust comes from its own scored record ([additions/patterns/lookout-and-scorer.md](additions/patterns/lookout-and-scorer.md)).
- **Pool:** the shared repo where each contributor adds a folder of method files, read by everyone's AI ([POOL.md](POOL.md)).
- **Remote Control:** Claude Code's feature for reaching a session on your own computer from the Claude app on a phone or tablet ([patterns/remote-control-setup.md](patterns/remote-control-setup.md)).
- **Sandbox / auto mode:** Claude Code's OS-level limits on what a command may write or reach, and the mode that runs approved kinds of commands without asking each time.
- **Proof sample:** items drawn at random, with a fixed seed, and checked at the exact place they were filed, so a "it worked" claim rests on checked cases.
- **Recall hit:** a past note or session that a search over your own record turns up when a new session starts or a topic comes back.
- **"done:" / "needs you:":** the line a thread's last message starts with: finished, or waiting on the user, with what they need to do.

## Install the hooks

1. Clone or download this repo, and run `python3 tests/selftest.py`. It should print ALL PASS.
2. Copy the hook you want from [`hooks/hooks.json`](hooks/hooks.json) into the `hooks` block of your own `settings.json`. Replace `${CLAUDE_PLUGIN_ROOT}` with the folder where you put this repo. Add one hook at a time.
3. To switch a hook off, remove its line. The research trigger also turns off with `RESEARCH_TRIGGER=off`.

**What they expect from you:** the research trigger names a skill called `research` (change it with `RESEARCH_SKILL`), and the context watch names a wrap skill called `wrap` (change it with `WRAP_SKILL`). Neither skill ships here: use your own, or Laura's wrap from [Raw Clauding](https://github.com/lsnackerman/raw-clauding).

**The claim gate runs on Stop,** which checks the reply you read in the terminal. In our projects setup the owner reads messages sent through a tool instead, so we also run the same checks before that tool (see [FAILURES.md](FAILURES.md#the-claim-gate-checked-the-wrong-surface)). That version is tied to our setup and isn't included.

The folder also has a plugin manifest (`.claude-plugin/plugin.json`). It has no marketplace file yet, so `/plugin install` won't find it on its own. Copying the hooks as above is the tested route.

Each hook's top comment says what it does, why, and how to configure it.

## The five lessons, if you read nothing else

1. **A rule in CLAUDE.md is advice; a hook runs every time.** Rules that a script could check became hooks. Everything else went onto one short page. Our start-up load fell from 67,023 to 45,361 tokens. Afterwards a fresh session quoted rules word for word and a cold filing test passed 12 of 12. We didn't measure rule-following before and after, and it didn't fix the user's corrections reaching sessions (lesson 2) ([patterns/rule-diet.md](patterns/rule-diet.md)).
2. **A short list of the user's corrections beat a long page, and you can measure it.** In blind-graded test replies, the core rules plus a 12-line corrections page passed 33 of 40. The core rules plus the old 2,000-word page passed 28 of 40, and the core rules alone passed 19 and then 23 of 40 on two runs. Two replies per situation is a small sample ([patterns/corrections-load-test.md](patterns/corrections-load-test.md)).
3. **Skills don't fire just because they exist.** With 94 skills installed, our debug log said the listing was over budget (58,713 characters against 30,000), and Claude Code dropped the descriptions of the least-used skills. We trimmed the list, and a hook that matches the user's own words now loads the research skill: it was the first tool call in 3 of 3 live tests ([FAILURES.md](FAILURES.md#skills-that-never-fired)).
4. **Wrap at the end of every sitting, not only when a task is "done".** Long open discussions never reach "done", so they never wrapped: 0 of 15 such sittings. A timed wrap now runs in a copy of the session. So far it has run one unattended night, where all 9 copies completed, so it's rated *ran once clean* ([patterns/sitting-wrap.md](patterns/sitting-wrap.md)).
5. **Your own past is a test set.** Over ten weeks, 262 local sessions had ended without a wrap. Replaying the wrap over them, plus 41 recovered cloud chats, routed 333 items, including 115 open threads, 74 questions owed to the user and 65 of the user's corrections. We checked 30 of them at the place they were filed, 10 ourselves and 20 by another model working cold, and found none filed wrongly (one couldn't be checked, and we settled the other model's disputes by checking the source ourselves). It has run once ([patterns/replay.md](patterns/replay.md)).

## Join in

Take whatever helps: fork it, copy it, adapt it. Nobody needs to wait on us. To share back what you adapted, a finding or a question, see [CONTRIBUTING.md](CONTRIBUTING.md). Ideas and questions go in [Discussions](../../discussions), and findings and problems go in issues.

## Credit and licence

The wrap and pickup loop is Laura Ackerman's (Raw Clauding, CC BY-SA 4.0). We don't reprint her text here. [patterns/wrap-additions.md](patterns/wrap-additions.md) describes only what we add on top, so it falls under the same licence. The link checker ports the method of Delip Rao's urlhealth (MIT). The claim gate's idea comes from Daniel Miessler's LifeOS VerificationGate. The rest is ours, under CC BY-SA 4.0 (see [LICENSE](LICENSE)).
