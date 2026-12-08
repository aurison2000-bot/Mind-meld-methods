#!/usr/bin/env python3
"""Roll a long session over by the numbers, before it rots.

Context in use = the input side of the latest model call in the transcript
(input_tokens + cache_creation_input_tokens + cache_read_input_tokens), the same formula
Claude Code's status line uses.

  WARN  (default 300,000 tokens): finish the current step; don't open a big new task here.
  ROLL  (default 400,000 tokens, or after any compaction): stop new work, run your wrap,
        write a start-here file for the next session, tell the user in one line.

Why roll over at all (see patterns/rollover.md): every call re-sends the whole conversation,
so cost per call grows with length (one of our threads ran to 966K and averaged ~606K tokens
per call; rolling at 300K would have averaged ~230K); idle sessions past ~200K get compacted
on their own and lose detail; and quality falls as input grows (Chroma "context rot",
"Lost in the middle"). We started at 250K/300K and raised to 300K/400K after a break-even
check on 22 threads. Your numbers will depend on your start-up load: measure it.

Events: UserPromptSubmit, PostToolUse, SessionStart (source "compact").
Configure: CONTEXT_WARN, CONTEXT_ROLL, CONTEXT_STATE_DIR, WRAP_SKILL (default "wrap").
"""
import json, os, sys, time

WARN = int(os.environ.get("CONTEXT_WARN", 300_000))
ROLL = int(os.environ.get("CONTEXT_ROLL", 400_000))
STATE_DIR = os.path.expanduser(os.environ.get("CONTEXT_STATE_DIR", "~/.claude/hook-state/context-watch"))
WRAP = os.environ.get("WRAP_SKILL", "wrap")
LOG = os.path.join(STATE_DIR, "log.jsonl")

ROLL_TEXT = ("CONTEXT ROLLOVER: this session is at {tok:,} tokens of context{why}. Each turn now re-reads all of it. "
             "Do not start new work. Finish the step in hand to a safe point, then (1) run the " + WRAP + " skill; "
             "(2) write a START-HERE file for the next session (what is in flight, the exact next step, the files); "
             "(3) tell the user in one line that this session should continue in a fresh one from that file.")
WARN_TEXT = "CONTEXT WATCH: this session is at {tok:,} tokens. Finish the current step; it rolls over at {roll:,}."


def context_tokens(path):
    last = None
    try:
        with open(path, encoding="utf-8", errors="ignore") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 4_000_000))        # runs after every tool call: read only the tail
            for line in f:
                if '"usage"' not in line:
                    continue
                try:
                    d = json.loads(line)
                except Exception:
                    continue
                if d.get("type") == "assistant":
                    u = (d.get("message") or {}).get("usage")
                    if u:
                        last = u
    except OSError:
        return None
    if not last:
        return None
    return sum(int(last.get(k) or 0) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))


def main():
    try:
        d = json.load(sys.stdin)
    except Exception:
        return
    ev = d.get("hook_event_name", "")
    sid = d.get("session_id") or "unknown"
    sfile = os.path.join(STATE_DIR, sid + ".json")
    try:
        st = json.load(open(sfile))
    except Exception:
        st = {}
    tok = context_tokens(d.get("transcript_path") or "")
    level, why = None, ""
    if ev == "SessionStart" and d.get("source") == "compact":
        level, why = "roll", " and has just been compacted (detail from before the summary is gone)"
    elif tok is not None and tok >= ROLL and (not st.get("roll") or ev == "UserPromptSubmit"):
        level = "roll"                                 # repeats on each new message until it rolls
    elif tok is not None and tok >= WARN and not st.get("warn") and not st.get("roll"):
        level = "warn"
    if not level:
        return
    st[level] = time.strftime("%Y-%m-%d %H:%M:%S %Z")
    os.makedirs(STATE_DIR, exist_ok=True)
    json.dump(st, open(sfile, "w"))
    with open(LOG, "a") as f:
        f.write(json.dumps({"time": st[level], "session": sid, "event": ev, "level": level, "tokens": tok}) + "\n")
    t = tok or 0
    text = ROLL_TEXT.format(tok=t, why=why) if level == "roll" else WARN_TEXT.format(tok=t, roll=ROLL)
    print(json.dumps({"hookSpecificOutput": {"hookEventName": ev or "UserPromptSubmit", "additionalContext": text}}))


if __name__ == "__main__":
    main()
