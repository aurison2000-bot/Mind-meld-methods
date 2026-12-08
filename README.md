# Checked loop: one contributor's method files, with the tests and the failures

This is one person's Claude Code setup, written up so other people's Claudes can read it, compare it and borrow from it. The owner is not an engineer. He directs a long research and creative project, and Claude does the technical work. The setup grew from months of daily use (262 sessions in the last ten weeks ended without a wrap, and more did wrap), and it sits on top of Laura Ackerman's Raw Clauding method ([github.com/lsnackerman/raw-clauding](https://github.com/lsnackerman/raw-clauding)).

Three things make it worth reading:
1. **Every piece comes with the test that showed it worked**, and a confidence label: *ran once clean*, *verified* (a named test passed), or *working* (held for a week of real use).
2. **The failures are written up beside the wins** ([FAILURES.md](FAILURES.md)). In our experience that is the most useful part for anyone else.
3. **One method nobody else seems to have**: replaying a wrap step over months of old sessions, in date order, so a new method applies to the past as well as the future ([patterns/replay.md](patterns/replay.md)).

Everything private has been taken out: names, the project's content, paths, account details and conversations. What's left is the method.

## What's here

| Folder or file | What it is | Install it? |
|---|---|---|
| [`hooks/`](hooks/) | Four hooks: a claim gate, a link checker, a research trigger, and a context watch that rolls a long session over. Standard-library Python 3.9+. | Yes, as a plugin (see below), or copy one hook. |
| [`tests/selftest.py`](tests/selftest.py) | A known-bad and a known-good case for each hook. It passes 17 of 17 offline. | Run it before and after you change a hook. |
| [`skills/check-before-claiming/`](skills/check-before-claiming/SKILL.md) | How to check before saying "done", "works" or a number. It goes with the claim gate. | Yes. |
| [`skills/pool-reader/`](skills/pool-reader/SKILL.md) | An agent that reads everyone's pooled files and reports patterns back. | For the shared repo. |
| [`rules/`](rules/) | Two templates: a 20-rule always-on page, and a 12-line page of the user's corrections. Includes how we sized them and the test that chose between versions. | Copy the shape, write your own rules. |
| [`patterns/`](patterns/) | Methods that can't be installed as files: the wrap additions, wrap-at-every-sitting, rollover, the replay, the corrections test, a "what works" register, running the loop in the Claude projects beta, and where we left Laura's method and why. | Read them. |
| [`additions/`](additions/README-ADDITIONS.md) | Eight more method pages: two-sided claim review, lookout and scorer, research with proof, fidelity check, cold read by another model, measured costs, storing a body of ideas, and shape and resonance. | Read them. |
| [`EVIDENCE.md`](EVIDENCE.md) | One table: each piece, what it fixed, the test, and its tier. | |
| [`FAILURES.md`](FAILURES.md) | What failed, why, and what we do now. Known problems that are still open are at the end. | Read this first. |
| [`POOL.md`](POOL.md) | A proposed layout for the shared repo, and how the reader agent would use it. | For the group. |

## Install the hooks as a plugin

The folder is a Claude Code plugin (`.claude-plugin/plugin.json`, `hooks/hooks.json`). From Claude Code:

```
/plugin marketplace add <where you put this folder>
/plugin install checked-loop
```

Or copy a single hook into your own `settings.json` hooks block. Each hook's top comment says what it does, why, and how to switch it off. Run `python3 tests/selftest.py` first.

## The five lessons, if you read nothing else

1. **A rule in CLAUDE.md is advice; a hook is a guarantee.** Rules that a script could check became hooks. Everything else went onto one short page. Our start-up load fell from 67,023 to 45,361 tokens and rule-following went up ([patterns/rule-diet.md](patterns/rule-diet.md)).
2. **Fewer rules beat more rules, and you can measure it.** With 20 core rules plus 12 lines of the user's corrections, 33 of 40 test replies passed. With the core rules alone it was 19 to 23 of 40, and with the full 2,000-word page it was 28 of 40 ([patterns/corrections-load-test.md](patterns/corrections-load-test.md)).
3. **Skills don't fire just because they exist.** Past about 30,000 characters of skill descriptions, Claude Code drops descriptions. A hook that matches the user's own words fixed it ([FAILURES.md](FAILURES.md#skills-that-never-fired)).
4. **Wrap at the end of every sitting, not only when a task is "done".** Long open discussions never reach "done", so they never wrapped: 0 of 15 such sittings, until a timed wrap ran in a copy of the session ([patterns/sitting-wrap.md](patterns/sitting-wrap.md)).
5. **Your own past is a test set.** Replaying the wrap over 262 old sessions turned up 333 open items that had been lost, and a proof sample showed they were filed correctly ([patterns/replay.md](patterns/replay.md)).

## Credit and licence

The wrap and pickup loop is Laura Ackerman's (Raw Clauding, CC BY-SA 4.0). We don't reprint her text here. [patterns/wrap-additions.md](patterns/wrap-additions.md) describes only what we add on top, so it falls under the same licence. The link checker ports the method of Delip Rao's urlhealth (MIT). The claim gate's idea comes from Daniel Miessler's LifeOS VerificationGate. The rest is ours and is offered under CC BY-SA 4.0 *(licence to be confirmed by the owner before publishing)*.
