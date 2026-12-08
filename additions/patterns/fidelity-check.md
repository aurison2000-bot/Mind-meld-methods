# Fidelity check: proving a summary carries everything, middle included

**The problem it solves:** our user said: "You read the beginning and the end of things and then miss everything in the middle." Summaries, digests, handoffs and "everything is covered" claims lose points from the middle of long sources, and nobody notices.

## The rule
Nothing is called complete, closed or "covered" until this check has run and its table is filed beside the document. A model never grades its own family's work: if one model drafted it, a different one judges, because judges share their family's blind spots.

## How
1. **Number the source first.** Break it into units, one point, ruling, quote or item each. Split long entries with overlap, so no unit drops a middle. **Never ask a judge "is anything missing?" of a whole document.** That fails: in published studies, whole-document completeness judging agreed poorly with humans (G-Eval 0.31), while checking a numbered list came close to human-to-human agreement (FineSurE α 0.65 against 0.66).
2. **Use small pieces on both sides.** Each call checks one chunk of about 50 units against one section of about 15K of the target. A unit is MISSING only if no section carries it. Accuracy falls with length (in NoLiMa, 11 of 13 models fell below half their baseline at 32K), so never pass a whole long document in one call.
3. **Search the whole draft before calling anything MISSING:** look for the unit's exact words, or several of its rare words in one paragraph, then judge it again against those passages.
4. **Every flag says what a reader would get wrong without the unit.** Units outside the document's stated scope are out of scope, not missing.
5. **Check quotes by script, never by a model.** Use a normalized substring match, and check `...` splits part by part.
6. **Write fixes in the source's own words,** appended under a stamped heading, never as rewrites.
7. **Report a table for each chunk** (units, covered, partly, missing, distorted, out of scope), so the reader can see the middle was checked.

## Control the instrument
- Before trusting a new use, plant defects in a copy and see them caught. Our first proof: two cut quotes moved from COVERED to PARTLY, and one meaning flip moved from PARTLY to DISTORTED.
- Planted controls before each run:
  - a duplicated unit id must stop the run;
  - a correct quote under the wrong speaker must come back DISTORTED.
- **The instrument failed once:** an early run silently cut 42 of 102 entries at a character limit. Check the unit list itself for truncation before you run.
