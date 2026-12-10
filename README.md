# Checked loop: ways of working with AI, with the tests and the failures

This is one person's way of working with Claude and ChatGPT on a long writing and research project, written up so you can borrow from it. The owner isn't an engineer. It builds on **Laura Ackerman's** method for ending one AI session well and starting the next ([Raw Clauding](https://github.com/lsnackerman/raw-clauding)); this repo is ours, not hers.

**Try one thing now (five minutes, any AI chat, nothing to install).** Open a chat that hasn't seen your work, ideally with a different AI. Paste in a source you used, the paragraph you wrote from it, and this:
> Where does my paragraph say more than the source does? What "maybe" or "in some cases" did I lose? For each problem, put my words and the source's words side by side.

Check each point yourself before changing anything: when we had an AI check our filing this way, 10 of its 12 objections turned out wrong. [How it works, with an example](research/cold-read-by-another-model.md).

**Or have your AI choose for you.** Paste this:
> Read https://github.com/aurison2000-bot/Mind-meld-methods starting at AGENTS.md. Tell me in plain words which 2 or 3 things here would help my setup, what each costs, and what to skip.

If your chat can't open links, open a page here yourself and paste its text in.

**If you read one page,** read [FAILURES.md](FAILURES.md): what broke, and why.

## Take just the part you want

You can read each folder without the rest. The last column says what you need to use it.

| You want | Take | What's in it | Needs |
|---|---|---|---|
| **To learn from our biggest experiment:** running a method over 60 old sessions, what it cost, what worked and what didn't | [`replay/`](replay/README.md) | Short pages, nothing to install. Trying it yourself? Start with [where we misstepped](replay/BEFORE-YOU-RUN-ONE.md) | Reading |
| **Claude to stop claiming what it didn't check** | [`checks/`](checks/README.md) | Hooks with their tests. Installs into Claude Code | Claude Code |
| **Rules Claude follows,** without a page nobody reads | [`rules/`](rules/README.md) | Two templates, and the test that chose between them | Any AI with a rules page |
| **Every session to end tidily** (you use Laura Ackerman's wrap) | [`wrap/`](wrap/README.md) | What we add to her wrap | Claude Code and Laura's loop. Partly described, not included |
| **Research you can trust** | [`research/`](research/README.md) | Five methods, nothing to install | **Any chat** |
| **A home for a big body of ideas** (writers, world-builders) | [`ideas/`](ideas/README.md) | Two methods, nothing to install | **Any chat** (the checks need scripts) |
| **To work from your phone,** or run many threads | [`projects/`](projects/README.md) | Set-up notes and costs | A Claude plan; a Mac for the phone part |
| **To share your own methods** | [`pool/`](pool/README.md) | The proposed shared library | Reading. A proposal |

**The easy way.** Tell your AI which one, and change the folder name:
> Read only https://github.com/aurison2000-bot/Mind-meld-methods/tree/main/replay and tell me in plain words what would help me.

**To download one folder** (in a terminal; this example takes `replay`):
```
git clone --filter=blob:none --sparse https://github.com/aurison2000-bot/Mind-meld-methods
cd Mind-meld-methods
git sparse-checkout set replay
```

These pages cover everything: [FAILURES.md](FAILURES.md) (what broke), [EVIDENCE.md](EVIDENCE.md) (each piece and its test), [COSTS.md](COSTS.md), [GLOSSARY.md](GLOSSARY.md) (our words) and [CONTRIBUTING.md](CONTRIBUTING.md).

## About this repo

The owner directs; Claude does the technical work. It grew from months of daily use, and it sits on top of Laura Ackerman's Raw Clauding method ([github.com/lsnackerman/raw-clauding](https://github.com/lsnackerman/raw-clauding)).

Three things make it worth reading:
1. **Most pieces come with the test we ran on them; the rest say they're untested.** Each tested piece has a confidence label: *ran once clean* (seen working once), *verified* (a named test passed), or *working* (held for a week of real use, with an independent check written down). No piece has reached *working* yet. Every number is from one setup, so treat it as one data point, not a benchmark ([EVIDENCE.md](EVIDENCE.md)).
2. **The failures are written up beside the wins** ([FAILURES.md](FAILURES.md)). In our experience that is the most useful part for anyone else.
3. **A method we haven't seen written up elsewhere** (we haven't searched exhaustively): replaying a wrap step over months of old sessions, in date order, then testing whether the lessons it wrote change anything. We couldn't show that they did ([replay/](replay/README.md)).

We removed names, the project's content, paths, account details and conversations, and searched every file for leftovers before each push. What's left is the method. If you spot a personal detail we missed, please flag it.

**If you're an AI reading this for someone, start with [AGENTS.md](AGENTS.md).** It covers the reading order, how to compare this repo with your person's setup, and how to adopt each piece safely.

## Start here if you already use Laura's loop
1. Read **the five lessons** at the bottom of this page.
2. Read [wrap/where-we-left-laura.md](wrap/where-we-left-laura.md), then [wrap/wrap-additions.md](wrap/wrap-additions.md).
3. Read [wrap/sitting-wrap.md](wrap/sitting-wrap.md): wrapping at the end of every sitting, not only when work is "done".
4. Run `python3 checks/tests/selftest.py`, then [install the hooks](checks/README.md#install-the-hooks).
5. Read [FAILURES.md](FAILURES.md) before you build anything similar.

Want to work from your phone? See [projects/remote-control-setup.md](projects/remote-control-setup.md): an always-on Mac, Remote Control, the sandbox limits we hit and how a day works.

Thinking of running a long project in Claude's projects beta, with a coordinator and threads? Read [projects/projects-beta-story.md](projects/projects-beta-story.md) first: why we tried it, what worked, what it costs and when not to use it. The mechanics are in [projects/projects-beta-loop.md](projects/projects-beta-loop.md). Pages marked **"Described, not included"** explain a piece we run but haven't shipped, because it is tied to our machine.

## The five lessons, if you read nothing else

1. **A rule in CLAUDE.md is advice; a hook runs every time.** Rules that a script could check became hooks. Everything else went onto one short page. Our start-up load fell from 67,023 to 45,361 tokens. Afterwards a fresh session quoted rules word for word and a cold filing test passed 12 of 12. We didn't measure rule-following before and after, and it didn't fix the user's corrections reaching sessions (lesson 2) ([rules/rule-diet.md](rules/rule-diet.md)).
2. **A short list of the user's corrections beat a long page, and you can measure it.** In blind-graded test replies, the core rules plus a 12-line corrections page passed 33 of 40. The core rules plus the old 2,000-word page passed 28 of 40, and the core rules alone passed 19 and then 23 of 40 on two runs. Two replies per situation is a small sample ([rules/corrections-load-test.md](rules/corrections-load-test.md)).
3. **Skills don't fire just because they exist.** With 94 skills installed, our debug log said the listing was over budget (58,713 characters against 30,000), and Claude Code dropped the descriptions of the least-used skills. We trimmed the list, and a hook that matches the user's own words now loads the research skill: it was the first tool call in 3 of 3 live tests ([FAILURES.md](FAILURES.md#skills-that-never-fired)).
4. **Wrap at the end of every sitting, not only when a task is "done".** Long open discussions never reach "done", so they never wrapped: 0 of 15 such sittings. A timed wrap now runs in a copy of the session. So far it has run one unattended night, where all 9 copies completed, so it's rated *ran once clean* ([wrap/sitting-wrap.md](wrap/sitting-wrap.md)).
5. **A lesson on a page isn't a change in behaviour.** We replayed 60 old sessions through Laura's method and then tested the pages it wrote. Claude repeated its old mistakes 81% of the time with those pages and 84% with the starter pages. In a second test a mistake's own lesson clearly helped in one case of five. Test before you trust ([replay/](replay/README.md)).

## Join in

Take whatever helps: fork it, copy it, adapt it. Nobody needs to wait on us. To share back what you adapted, a finding or a question, see [CONTRIBUTING.md](CONTRIBUTING.md). Ideas and questions go in [Discussions](../../discussions), and findings and problems go in issues.

## Credit and licence

The wrap and pickup loop is Laura Ackerman's (Raw Clauding, CC BY-SA 4.0). We don't reprint her text here. [wrap/wrap-additions.md](wrap/wrap-additions.md) describes only what we add on top, so it falls under the same licence. The link checker ports the method of Delip Rao's urlhealth (MIT). The claim gate's idea comes from Daniel Miessler's LifeOS VerificationGate. The rest is ours, under CC BY-SA 4.0 (see [LICENSE](LICENSE)).
