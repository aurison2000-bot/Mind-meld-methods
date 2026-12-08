# Rule diet: every checkable rule becomes a hook, the rest becomes one short page

> **Described, not included:** the 7-check PreToolUse dispatcher and its self-test are tied to our file layout. The claim gate, link checker, research trigger and context watch are included in `hooks/`.

## Before
About 24,500 words were loaded at every session start: 8 rule files, CLAUDE.md, an imported partnership essay, the memory index, project instructions, and the text of 7 start-up hooks. Words like always, never, must, only and every appeared 368 times. The core rules were repeated across files: "research live first" 7 times, "no option menus" 6, "quote the user verbatim" 6, "check before claiming" 5.

## The research we built it on
Each item below was opened and read at the time.
- Anthropic's memory docs: keep each CLAUDE.md under 200 lines, because longer files reduce adherence. Imports don't reduce the cost.
- Anthropic's best practices: keep only what Claude can't work out for itself, plus anything you've had to correct twice. A rule that can't have exceptions belongs in a hook. "Adding IMPORTANT probably won't fix it."
- IFScale (arXiv 2507.11538): Claude Opus 4 followed 100% of 50 instructions, 94.6% of 100, 67.9% of 250 and 44.6% of 500.
- ManyIFEval: the chance that every instruction is met falls with each added instruction, even between 1 and 10.
- Chroma's "context rot" and "Lost in the Middle": a longer input is used worse, and its middle worst of all.
- One practitioner's audit of 687 sessions: they cut 3,000 words of rules to about 1,000. **Their test for each rule asks what happens if a session ignores it.** If a check already fails, delete the sentence. If a machine could see the slip, write the check, prove it fails, then delete the sentence. If only one job needs the rule, move it into a skill.

## After
- **One page of 20 rules in 807 words, each said once.** It always loads. See [../rules/core-template.md](../rules/core-template.md) for its shape.
- **CLAUDE.md shrank from 527 words to 196.** It now works as a compass that points to where things live.
- **Long rule pages load only when their work comes up.** A pattern-scoped rule loads them when a session opens a file in their folder.
- **Rules a script can check became hooks**, all in one PreToolUse dispatcher (not one hook per rule, because of issue #28372). Seven checks:
  1. messages sent to the user get the claim checks;
  2. record files are append-only and every addition is stamped;
  3. a research trigger must be followed by real research;
  4. raw captures are never written;
  5. a thread can't close without a "done:" or "needs you:" line;
  6. the first edit of a rule, hook or skill in a session is shown that file's change history first;
  7. a self-test runs every gate on a known-bad and a known-good case.
- **Start-up load: 67,023 tokens before, 45,361 after, about a third less.** Both were measured from a fresh `claude -p` session's own usage, in the same way.

## How we sized it
- The limit is **no more than 20 judgment rules always on, in no more than about 800 words.** We set it between our first figure (25 rules, 1,200 words) and a blind read by a second model (10 rules, 400 words). Judgment rules lose their meaning when cut too short.
- **After the build:** a fresh session quoted rules 8 and 16 word for word. A cold filing test passed 12 of 12.

## What it didn't fix
The user's own corrections still weren't reaching sessions. See [corrections-load-test.md](corrections-load-test.md).
