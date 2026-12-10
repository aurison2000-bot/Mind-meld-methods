# Checks: hooks that make Claude check itself

**You can read this without the rest of the repo.** You want it if you want Claude to stop saying "done" or "works" without looking.

- [hooks/](hooks/): three hooks and a link checker. Needs Claude Code.
- [tests/selftest.py](tests/selftest.py): run `python3 tests/selftest.py` from this folder before and after any change.
- [skills/check-before-claiming/SKILL.md](skills/check-before-claiming/SKILL.md): the skill that goes with them.

## What each one actually checks
| Hook | What it does | What it can't do |
|---|---|---|
| Claim gate | Sends a reply back if it says "done", "works" or similar after a turn with no checking | Any tool use counts as a check, even one about something else. The skill beside it asks for more than the hook can see |
| Link checker | Tests the links in a reply | Can't test a site that blocks robots, and says so |
| Research trigger | Spots the words of a research request and tells Claude to load your research skill | Claude can still ignore it. It worked in 3 of 3 live tries |
| Context watch | Warns when a session gets long | Doesn't start the new session for you |

**ALL PASS means** the hooks behave on the built-in examples. It doesn't test live links, or whether your skill loads in your setup.

## Install the hooks
1. Clone or download this repo, and open a terminal in the top folder of the repo and run `python3 checks/tests/selftest.py`. It should print ALL PASS.
2. Copy the hook you want from [`checks/hooks/hooks.json`](hooks/hooks.json) into the `hooks` block of your own `settings.json`. Replace `${CLAUDE_PLUGIN_ROOT}` with the path of the `checks` folder. Add one hook at a time.
3. To switch a hook off, remove its line. The research trigger also turns off with `RESEARCH_TRIGGER=off`.

**What they expect from you:** the research trigger names a skill called `research` (change it with `RESEARCH_SKILL`), and the context watch names a wrap skill called `wrap` (change it with `WRAP_SKILL`). Neither skill ships here: use your own, or Laura's wrap from [Raw Clauding](https://github.com/lsnackerman/raw-clauding).

**The claim gate runs on Stop,** which checks the reply you read in the terminal. In our projects setup the owner reads messages sent through a tool instead, so we also run the same checks before that tool (see [FAILURES.md](../FAILURES.md#the-claim-gate-checked-the-wrong-surface)). That version is tied to our setup and isn't included.

The `checks` folder also has a plugin manifest (`.claude-plugin/plugin.json`). It has no marketplace file yet, so `/plugin install` won't find it on its own. Copying the hooks as above is the tested route.

Each hook's top comment says what it does, why, and how to configure it.

*Laura Ackerman's Raw Clauding method is hers. Everything here is CC BY-SA 4.0: credit the source and share alike. Links to other folders open on GitHub.*
