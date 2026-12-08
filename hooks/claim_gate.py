#!/usr/bin/env python3
"""Stop hook: a reply may not claim what this turn did not check.

Plain text matching, no model. At the end of a reply it blocks ONCE (stop_hook_active
stops loops) with a reason, so Claude redoes the reply. Checks:

  STATUS  a sentence says verified / works / passed / done / installed / running / fixed /
          exists, and this turn made no tool call. (Idea from Daniel Miessler's LifeOS
          VerificationGate: "the message is a claim; the transcript is the evidence".
          It proves a check happened, not that the claim is true.)
  USER    a sentence states what the user wants, means or does, or their reasons, without
          quoting their words and without asking.
  STEP    a step handed to the user ("your step", "run this", a "!" or "/command" line)
          without a "Checked:" line saying what was checked first.
  LINK    a cited link that doesn't open: made up, or dead (link_check.py).
  PROOF   three or more links cited and no "Not found:" line.
  DISMISS a comparison summed up as "little overlap" / "not much connection" with no bound
          on what was searched.

Every block goes to a ledger, so you can measure the wrong-block rate on real sessions.
Our numbers (one machine, one labeller): it would have blocked 5.4% of 593 past replies;
about half of those blocks were justified. A wrong block costs one redo, not the user's time.

Configure: CLAIM_GATE_LEDGER (default ~/.claude/hook-state/claim-gate-ledger.jsonl),
CLAIM_GATE_USER (what to call the user in messages, default "the user").
Test: claim_gate.py --text "reply text" [--tools N] [--no-links]
Python 3.9+, standard library only.
"""
import json, os, re, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import link_check

LEDGER = os.path.expanduser(os.environ.get("CLAIM_GATE_LEDGER", "~/.claude/hook-state/claim-gate-ledger.jsonl"))
USER = os.environ.get("CLAIM_GATE_USER", "the user")

STATUS = re.compile(
    r"\b(verified|confirmed|passed|PASSED|works|working now|is running|are running|"
    r"installed|fixed|is done|are done|it's done|exists|is live|succeeded)\b")
NEGATED = re.compile(r"\b(not|n't|never|un|no longer|unverified|until|once|if|when|whether|should|would|could|will|to be)\b", re.I)

HIS = re.compile(
    r"\byou(?:'ve| have|'re| are)?\s+(?:"
    r"(?:don't|do not|didn't|did not|never|always|usually|rarely)\s+(?:read|use|check|look|open|want|like|care|trust|mean)"
    r"|prefer|prefers|wanted|meant|ignore|ignored|ignoring|avoid|avoided|stopped|forgot|hate|dislike|distrust|gave up)\b", re.I)
HIS_REASON = re.compile(r"\b(because you|your reason|why you (?:did|do|stopped|don't|didn't)|you're trying to|you are trying to)\b", re.I)
CONDITIONAL = re.compile(r"\b(if|when|whenever|unless|in case|so|so that|until|however|what|whatever|whichever|as)\s+(?:\w+\s+){0,2}$", re.I)
QUOTED = re.compile(r"[\"“”‘’][^\"“”]{3,}[\"“”‘’]|your words|you said|you wrote", re.I)

STEP = re.compile(
    r"your (?:one |next |first )?step|your test|you run|type this|run this|paste this|"
    r"^\s*! \S|^\s*/[a-z][\w-]+ \S", re.I | re.M)
CHECKED = re.compile(r"Checked:", re.I)

DISMISS = re.compile(
    r"\b(?:little|less|not much|not a lot of|hardly any|barely any|minimal|limited|thin|no real|few)\s+"
    r"(?:\w+\s+){0,2}(?:overlap|overlaps|connection|connections|crossover|intersection|common ground)\b"
    r"|\boverlaps?\b[^.]{0,40}\bless than\b"
    r"|\bnothing (?:much )?(?:connects|in common)\b", re.I)
BOUNDED = re.compile(r"\b(?:searched|search(?:es)? (?:of|in|for)|not found in|bounded|as far as searched)\b", re.I)

PROOF_MIN_LINKS = 3
NOT_FOUND = re.compile(r"not found\s*:", re.I)


def sentences(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)        # code blocks are not claims
    text = re.sub(r"`[^`]*`", "CODE", text)
    for part in re.split(r"(?<=[.!?])\s+|\n+", text):
        s = part.strip(" -*#>|")
        if len(s) > 3:
            yield s


def check(text, tool_calls, links=True):
    hits = []
    for s in sentences(text):
        if s.endswith("?"):
            continue
        if tool_calls == 0:
            m = STATUS.search(s)
            if m and not NEGATED.search(s[:m.start()][-40:]):
                hits.append({"kind": "STATUS", "word": m.group(0), "sentence": s[:200]})
        m = DISMISS.search(re.sub(r"[\"“][^\"“”]*[\"”]", " ", s))
        if m and not BOUNDED.search(s):
            hits.append({"kind": "DISMISS", "word": m.group(0), "sentence": s[:200]})
        m = HIS.search(s) or HIS_REASON.search(s)
        if m and not QUOTED.search(s) and not CONDITIONAL.search(s[:m.start()]):
            hits.append({"kind": "USER", "sentence": s[:200]})
    m = STEP.search(text)
    if m and not CHECKED.search(text):
        hits.append({"kind": "STEP", "sentence": m.group(0).strip()[:200]})
    urls = link_check.find_urls(text)
    if len(urls) >= PROOF_MIN_LINKS and not NOT_FOUND.search(text):
        hits.append({"kind": "PROOF", "sentence": f"{len(urls)} links cited"})
    if links and urls:
        for r in link_check.inspect_all(urls):
            if r["url_status"] == "UNREACHABLE":
                hits.append({"kind": "UNCHECKED", "url": r["url"], "sentence": r["url"]})
            if r["url_status"] in ("LIKELY_HALLUCINATED", "DEAD"):
                hits.append({"kind": "LINK", "url": r["url"], "status": r["url_status"],
                             "code": r["status_code"], "wayback": r["wayback_url"], "sentence": r["url"]})
    return hits


def tool_calls_this_turn(transcript_path):
    """Tool calls since the last real user message. A subagent's report counts as a check."""
    try:
        lines = open(transcript_path, encoding="utf-8", errors="replace").read().splitlines()
    except Exception:
        return None
    n = 0
    for ln in reversed(lines):
        try:
            d = json.loads(ln)
        except Exception:
            continue
        if d.get("isSidechain"):
            continue
        m = d.get("message") or {}
        c = m.get("content")
        if d.get("type") == "user":
            body = c if isinstance(c, str) else " ".join(b.get("text", "") for b in c if isinstance(b, dict))
            if "<task-notification>" in body:
                n += 1
                continue
            if isinstance(c, str) or (isinstance(c, list) and not any(b.get("type") == "tool_result" for b in c if isinstance(b, dict))):
                break
        if d.get("type") == "assistant" and isinstance(c, list):
            n += sum(1 for b in c if isinstance(b, dict) and b.get("type") == "tool_use")
    return n


def reasons(hits):
    out = []
    for h in hits[:8]:
        k = h["kind"]
        if k == "STATUS":
            out.append(f'- "{h["sentence"]}" claims "{h["word"]}" but this turn checked nothing. Check it now, or say it is unchecked.')
        elif k == "LINK":
            fix = f'cite the archived copy {h["wayback"]} instead' if h["wayback"] else "remove it, or search for the real page and cite that"
            out.append(f'- {h["url"]} does not open ({h["code"]}; {h["status"]}). Never cite a link you did not open: {fix}.')
        elif k == "UNCHECKED":
            out.append(f'- {h["url"]} could not be checked from this machine. That is "couldn\'t check", not a pass. Open it, or mark it "not opened".')
        elif k == "PROOF":
            out.append('- This reply cites several links but has no "Not found:" line. Add what you searched for and did not find (or "nothing missing").')
        elif k == "STEP":
            out.append(f'- "{h["sentence"]}" hands {USER} a step with no "Checked:" line. Check the docs, known bugs and your own test first, and say so in one line.')
        elif k == "DISMISS":
            out.append(f'- "{h["sentence"]}" sums up a comparison as little or no connection. Different coverage is not absence: name what was searched, or the connections still to test.')
        else:
            out.append(f'- "{h["sentence"]}" states {USER}\'s reasons or wishes. Quote their words, or ask.')
    return "\n".join(out)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--text":
        tools = int(sys.argv[sys.argv.index("--tools") + 1]) if "--tools" in sys.argv else 0
        print(json.dumps(check(sys.argv[2], tools, links="--no-links" not in sys.argv), ensure_ascii=False))
        return 0
    try:
        ev = json.loads(sys.stdin.read())
    except Exception:
        return 0
    if ev.get("stop_hook_active") is True:
        return 0
    text = ev.get("last_assistant_message") or ""
    tools = tool_calls_this_turn(ev.get("transcript_path", ""))
    if tools is None:
        tools = 1                                   # can't read the transcript: fail open
    hits = check(text, tools)
    if not hits:
        return 0
    try:
        os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
        with open(LEDGER, "a") as f:
            f.write(json.dumps({"at": datetime.datetime.now().isoformat(timespec="seconds"),
                                "session": ev.get("session_id"), "tools": tools, "hits": hits},
                               ensure_ascii=False) + "\n")
    except Exception:
        pass
    print(json.dumps({"decision": "block", "reason": "Claim gate (check before claiming):\n" + reasons(hits)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
