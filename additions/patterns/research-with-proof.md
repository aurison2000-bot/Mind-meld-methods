# Research with the proof shown

**The problem it solves:** asked to "research" something, Claude often answers from memory, or reads only the docs, and presents the result with the same confidence as a real check. Our user's words: "when I say research something, research it." This method spells out what "research it" means, and it pairs with the research trigger hook in the main package.

## Before searching
- **Read your own record first:** your notes and past sessions on the topic. Count the hits, and distrust a clean negative, because the search may have missed.
- **Scale the effort to the question.** A one-fact lookup gets a quick search. A decision gets several sources, and a long dive gets stopping rules set in advance.
- **Say whether live access works.** If the web is blocked from where you are, say so. An empty result from a place you can't reach is a limit, not a finding.

## While searching
- Prefer practitioners (people who ran it) over sellers.
- **Check that agreeing sources are independent.** Ten pages repeating one blog post count as one source.
- Test both directions: search for the claim and for its refutation.
- **Spot-check what the answer leans on.** A link that opens is not a checked claim: confirm the page says what you say it says.

## Every research answer ends with a proof block
- **Reached:** the links you actually opened.
- **Who already does this:** has someone already built or solved this? Name them, so the user doesn't rebuild something that exists.
- **Not found:** what you searched for and didn't find, or "nothing missing".
- **Checked** (for a tool, a setup or a step the user will take): `docs … · bugs … · users … · my test …`. That is the docs, known bug reports, someone actually running it, and your own test. Say which you couldn't do, and why.

## Why the four-part check matters
In our case, a step was handed to the user after only the docs were read. It failed on a bug that was already reported three times. The "bugs" and "users" checks would have caught it. A hook in the main package (the claim gate's STEP check) now blocks a handed-over step that lacks the line. Measured on 610 past replies before the hook existed, about 1 in 5 handed over a step with no such line.

## Research first, then talk it through, then agree, then build
When the research is for a decision, bring the findings and your recommendation, talk them through, and get a yes before building. A build that starts before that talk usually has to be redone.
