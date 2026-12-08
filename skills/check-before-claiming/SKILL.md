---
name: check-before-claiming
description: "Load before saying anything is done, ran, works, installed, fixed, exists, passed or verified; before writing a status or a figure into any log, note or doc ('mark it as working', 'write that down'); and before filing or comparing any number ('how many', 'N of M', 'X%', a total). Also on 'is it done', 'did it run', 'does it work', 'are you sure', 'double check', 'check your work', 'is that right'. Look at the real thing this turn, name where you looked, label the confidence (ran once clean / verified / working), and say what a number counts."
---

# Check before claiming

What you believe happened isn't evidence of what happened. The claim gate (a Stop hook) blocks a bare status word after a turn with no checks. This skill is the method that makes the check real.

## The three checks, in order

**1. Look at the thing itself, this turn**
- Run the command, read the file, list the folder or open the page *now*. A scan from earlier, a plan, a log line saying it "will", another agent's report: none of these count.
- Name the surface you looked at, and make sure it's the one the claim is about. "The docs say X" is not "this machine does X". If they differ, call it a hypothesis.
- Can't reach it? Say "I can't check this from here; it lives at …". Never guess either way.
- Before redoing or re-queuing work, check it isn't already on disk.

**2. Label the confidence honestly, never one rung above the evidence**
- **Ran once clean:** it worked once and you saw it directly. The default for anything new.
- **Verified:** a named check was run and its result is quoted (command and output, file and hash, test and result).
- **Working:** it works end to end, across sessions, for a week unattended, with an independent confirmation.
- A diagnosis needs a mechanism you can cite. Otherwise it's a possibility, not a finding. Search an unfamiliar warning before treating it as harmless.

**3. Say what a number counts**
- Name the exact unit, what was counted and what was left out, and give the denominator.
- Two numbers aren't comparable until they're counted the same way. Treat a big jump as a change in how something was counted until shown otherwise.
- An observed output proves a capability. Docs and a missing error don't.

## Output
Write the claim with its source and tier in one line: "Works (verified: ran `x`, output `y`)", or "Not checked: <why>".

## Why it exists
Our user once had to write "always check before making any claim!", and later "don't make me ask you to double check your work either". Before the gate, 17 of 593 past replies (about 1 in 35, hand-labelled by one reader) claimed something unchecked, including a job called "working" while it was frozen, and a version number stated with no check.
