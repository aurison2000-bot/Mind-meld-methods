# A "what works" register: so a fix doesn't break something that was working

> **Described, not included:** the register script runs our own checks, so it is not in this repo. The pattern is what is shared.

**The problem:** our build log recorded what *changed*. Nothing recorded what had to *keep* working. Before changing a file, a session saw that file's last five changes, but not what already worked or how to tell whether it still did. So each fix was tested only against the problem it was fixing.

We already had checks, but in eight separate places, each with its own trigger:
- a self-test of every gate;
- a gold set of the user's past corrections;
- a pre-commit check that the records agree;
- a daily health check of services;
- and others.

Nothing ran them all after a change.

## What we built
- **One script runs every check and prints one line per item:** each thing the user asked for that is supposed to be working, and its result tonight. It runs nightly and on demand.
- **The confidence tiers** (*ran once clean*, *verified*, *working*) are written into the register. Nothing gets called *working* until it has held for a week of real use with an independent confirmation.
- **Before a session changes a rule, hook, skill or script,** a gate shows it the change history of that file. The wrap logs every such change.

## A lesson from running it
One row went red because the check had run offline inside a sandbox that couldn't reach GitHub. The result was cached for 20 hours, so a false alarm sat at the top of the status page all day. **An instrument that can't reach its target must say "couldn't check", never pass or fail.**
