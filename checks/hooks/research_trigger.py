#!/usr/bin/env python3
"""UserPromptSubmit hook: on a research request, tell Claude to load your research skill.

Why a hook and not just a good skill description:
  - When you have many skills, Claude Code drops skill descriptions once the listing is
    over its budget (we saw "Skill listing over budget: 94 skills, 58713 chars > 30000" in
    the debug log). A skill then reaches the model as a bare name and rarely fires.
  - Even with a description, Claude skips skills for tasks it thinks it can do alone.
    Public measurements (scottspence.com, 2025-2026): no hook 50-55% activation, a
    UserPromptSubmit hook 84-100%.
Ours, live: the first tool call was the research skill in 3 of 3 research prompts; a near
miss loaded nothing. On the user's real prompts from 60 sessions it fired on 22%.

It matches the user's own wording (add their typos), ignores pasted text, never blocks,
and adds one line of context. A second line fires on "how should we best do X" asks:
research the method before recommending one (a plain rule line for this held 1 time in 8
in our tests; the trigger fixed it).

Configure: RESEARCH_SKILL (default "research"). RESEARCH_TRIGGER=off disables it (A/B tests).
Test: research_trigger.py --text "prompt"
"""
import json, os, re, sys

SKILL = os.environ.get("RESEARCH_SKILL", "research")

RESEARCH = re.compile(
    r"\b(?:re?se?a?rch|reserach|ressearch|reaserch)\w*"
    r"|\blook(?:ing)? (?:into|up|for (?:who|what|how|examples|sources|solutions))"
    r"|\bfind out\b|\bfigure out (?:if|whether|who|what|how)\b"
    r"|\b(?:go|went|dig|dive|digging) (?:deep|deeper|into)\b|\bdeep[- ]dive\b"
    r"|\bsources? (?:for|on)\b|\bscour\b"
    r"|\bwhat'?s out there\b|\bwho(?:'s| is| else)? (?:already )?(?:doing|does|built|running)\b"
    r"|\bis (?:anyone|anybody|someone) (?:doing|running|using)\b"
    r"|\bbest (?:way|practice|examples?|tools?|options?) (?:to|for|of)\b"
    r"|\b(?:latest|newest|current) (?:version|release|model|tools?|price|pricing)\b"
    r"|\bwhat shipped\b|\bdoes (?:it|this|that|\w+) (?:still )?work\b"
    r"|\bfact[- ]?check\b|\binvestigate\b|\bdon'?t guess\b|\bno guessing\b",
    re.I)
METHOD = re.compile(
    r"\b(?:most|more) (?:efficient|effective|reliable|accurate) way\b"
    r"|\bwhat'?s the (?:cheapest|fastest|simplest|easiest|right|best) way\b"
    r"|\bhow (?:should|would|do|can) (?:we|i|you) (?:best )?(?:do|compare|build|set up|run|test|measure|check)\b"
    r"|\bbest way (?:to|for|of)\b", re.I)
NOT_A_REQUEST = re.compile(r"^\s*/\S+|\b(?:close|wrap up|log) (?:the|this) session\b", re.I)
PASTED = re.compile(r"<pasted_content\b.*?</pasted_content>", re.S | re.I)

INSTRUCTION = (f"Research trigger: this prompt asks for research or a present-day fact. Before any other tool call, "
               f"load Skill(\"{SKILL}\") and follow it (read your own notes first, search live, cite only pages you "
               f"opened, say what you searched for and did not find). If it is plainly not a research request, ignore this line.")
METHOD_INSTRUCTION = (f"Method trigger: this message asks how best to do a job. Don't recommend a method from memory. "
                      f"Load Skill(\"{SKILL}\"), find out how the job is best done and who already does it, try the "
                      f"leading method on a small sample, then recommend, with one line: \"Method checked: <what> · "
                      f"<sources> · <tested on what>\".")


def match(prompt):
    prompt = PASTED.sub(" ", prompt or "")
    if not prompt.strip() or NOT_A_REQUEST.search(prompt):
        return None
    if METHOD.search(prompt):
        return METHOD_INSTRUCTION
    if RESEARCH.search(prompt):
        return INSTRUCTION
    return None


def main():
    if len(sys.argv) > 2 and sys.argv[1] == "--text":
        print("MATCH" if match(sys.argv[2]) else "no match")
        return
    if os.environ.get("RESEARCH_TRIGGER") == "off":
        return
    try:
        event = json.load(sys.stdin)
    except Exception:
        return
    text = match(event.get("prompt", ""))
    if text:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": text}}))


if __name__ == "__main__":
    main()
