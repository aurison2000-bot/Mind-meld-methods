#!/usr/bin/env python3
"""Known-bad and known-good cases for each hook. Every gate must block its bad case and pass its good one.
Run: python3 tests/selftest.py   (offline; link checks are skipped)
Rule we learned the hard way: control an instrument with a known-bad and a known-good case before believing its number.
"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
HOOKS = os.path.join(HERE, "..", "hooks")
sys.path.insert(0, HOOKS)
import claim_gate, research_trigger

CASES = [
    # (name, text, tool calls, kinds that must appear, kinds that must not)
    ("bare status claim, no check", "The publish job works.", 0, {"STATUS"}, set()),
    ("status claim after a check", "The publish job works.", 3, set(), {"STATUS"}),
    ("negated status", "I have not verified that it works yet.", 0, set(), {"STATUS"}),
    ("states the user's wishes unquoted", "You prefer short replies.", 2, {"USER"}, set()),
    ("quotes the user", 'You said "keep it short", so it is short.', 2, set(), {"USER"}),
    ("step with no check line", "Your next step: run this in Terminal.", 2, {"STEP"}, set()),
    ("step with a check line", "Your next step: run this.\nChecked: docs, known bugs, my test.", 2, set(), {"STEP"}),
    ("three links, no Not found", "See https://a.example.org/x https://b.example.org/y https://c.example.org/z", 2, {"PROOF"}, set()),
    ("three links with Not found", "See https://a.example.org/x https://b.example.org/y https://c.example.org/z\nNot found: nothing missing.", 2, set(), {"PROOF"}),
    ("unbounded dismissal", "There is little overlap between the two.", 2, {"DISMISS"}, set()),
    ("bounded dismissal", "Searched both indexes: little overlap in the names.", 2, set(), {"DISMISS"}),
]
TRIGGERS = [("can you research the latest version", True), ("what's the best way to back this up", True),
            ("thanks, that's great", False), ("/wrap", False)]

fails = 0
for name, text, tools, must, mustnot in CASES:
    kinds = {h["kind"] for h in claim_gate.check(text, tools, links=False)}
    ok = must <= kinds and not (mustnot & kinds)
    fails += not ok
    print(("PASS" if ok else "FAIL"), "claim_gate:", name, sorted(kinds))
for prompt, want in TRIGGERS:
    got = research_trigger.match(prompt) is not None
    fails += got != want
    print(("PASS" if got == want else "FAIL"), "research_trigger:", repr(prompt), got)

# context_watch: a fake transcript at 410K tokens must roll; one at 10K must stay quiet.
import tempfile
for tok, want in ((410_000, "ROLLOVER"), (10_000, "")):
    with tempfile.TemporaryDirectory() as d:
        t = os.path.join(d, "t.jsonl")
        open(t, "w").write(json.dumps({"type": "assistant", "message": {"usage": {"input_tokens": tok}}}) + "\n")
        ev = json.dumps({"hook_event_name": "UserPromptSubmit", "session_id": "s", "transcript_path": t})
        out = subprocess.run([sys.executable, os.path.join(HOOKS, "context_watch.py")], input=ev, text=True,
                             capture_output=True, env={**os.environ, "CONTEXT_STATE_DIR": d}).stdout
        ok = (want in out) if want else out.strip() == ""
        fails += not ok
        print(("PASS" if ok else "FAIL"), f"context_watch at {tok:,} tokens")
print("ALL PASS" if not fails else f"{fails} FAILED")
sys.exit(1 if fails else 0)
