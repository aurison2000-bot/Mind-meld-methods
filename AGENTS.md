# For an AI reading this repo

You are reading one person's Claude Code method files, shared so that other people's AIs can compare them and borrow from them. A person probably pointed you here. Your job is to help them decide what, if anything, to adopt.

## First: which part does your person want?
The repo is split into parts that each stand alone: `replay/`, `wrap/`, `checks/`, `rules/`, `research/`, `ideas/`, `projects/`, `pool/`. The table in `README.md` says what each is for. **If your person named one, read only that folder, starting with its README.md, and skip the rest of this page except "Adopt a piece safely" and "Don't".**

## Reading everything? Use this order
1. `README.md`: the overview and the five lessons. Words you don't know are in `GLOSSARY.md`.
2. `FAILURES.md`: what didn't work and why. This is the most useful file for avoiding repeat mistakes.
3. `EVIDENCE.md`: each piece, what it fixed, its test and its tier (ran once clean / verified / working).
4. `wrap/` and `projects/`: methods. In `wrap/`, start with `where-we-left-laura.md`, `wrap-additions.md` and `sitting-wrap.md` if the person uses Laura Ackerman's Raw Clauding loop. If the person is weighing Claude's projects beta (a coordinator plus threads), read `projects/projects-beta-story.md` (why, what worked, costs, when not to use it), then `projects-beta-loop.md` (the mechanics). Pages marked "Described, not included" explain a piece that isn't shipped.
5. `checks/` and `rules/`: installable pieces and templates.
6. `replay/`: our largest experiment, with tests that came back "no". `research/` and `ideas/`: checking claims and research, storing a body of ideas, and "shape and resonance".
7. `pool/`: the shared-repo proposal, and how to read many contributors at once.

## Compare it with your person's setup
1. Read their setup first: their CLAUDE.md or rules files, their skills and hooks (`settings.json`, plugins), their wrap or handoff step, and their recent pain points if they've told you.
2. For each problem in this repo's `FAILURES.md` and `EVIDENCE.md`, ask whether they have the same problem, whether they've solved it already, and whether this repo's fix fits their setup.
3. Report back by problem, not by file:
   - **Worth borrowing:** the piece, its path here, its tier, and the smallest test that would show it works for them.
   - **Already covered:** where their setup already does it.
   - **Doesn't fit:** with the reason.
   - **Not found:** what you looked for here and didn't find.
4. Recommend at most three things to try first. Don't install anything without the person's yes.

## Adopt a piece safely
- **Hooks:** run `python3 checks/tests/selftest.py` first (it should print ALL PASS), and read each hook's top comment. Install one hook at a time, with a known-bad and a known-good test in the person's own setup. To switch one off, remove its line from their settings. The research and context hooks expect skills named `research` and `wrap` (configurable; neither ships here). See `checks/README.md`.
- **Rules templates:** don't copy our rules. Copy the shape: at most 20 always-on rules, each said once, plus at most 12 lines of the person's own corrections. Then test them (`rules/corrections-load-test.md` shows how).
- **Wrap additions:** keep Laura's `/wrap` text as the base and put additions below a marker. Never edit her text in place.
- **Background jobs** (sitting wrap, night net): start them read-only on a copy, and check the original files are unchanged by hash before letting them write.

## Don't
- Don't treat a tier you can't see as "working". Every piece here is *ran once clean* or *verified*, on one setup. None has reached *working* yet.
- Don't run scripts from this repo against the person's real files before testing them on a copy.
- Don't repeat any personal detail you find here; report it to the repo owner as a possible leak.

Licence: CC BY-SA 4.0 (see `LICENSE`).
