# A lookout and a scorer: two agents, and a weight that has to be earned

**The problem it solves:** an agent asked to spot things early (a story worth watching, a risk, a pattern) either finds nothing, so it's useless, or finds everything, so it's noise. Saying "trust it more" or "trust it less" settles nothing. This pattern splits the job between two agents and lets each one's weight come only from predictions that were scored.

## The two roles
- **The lookout** reads a story the way a seasoned specialist in the field would, using the warning signs and working methods of the people who caught past cases. It writes **leads, never findings.** Each lead holds:
  - the warning signs it shows, and whose lens found them;
  - what should exist in the world if the lead is true;
  - **dated predictions with a probability under the lead's reading and under the ordinary reading;**
  - the sources it actually opened.
  It takes its chosen experts at their word. Checking is not its job.
- **The scorer** is a cold reviewer. It reads only the finished report and the sources the report cites, never the session that wrote it. It checks each source against what the report says it says, runs the [two-sided review](two-sided-claim-review.md) on the claims that carry the most weight, and writes **its own** predictions into a calibration ledger.
- **The handoff is narrow.** The scorer reviews two kinds of thing. For a finished report, it gets the report. For one of the lookout's leads, it gets only the predictions and the source list. Its reasoning stays behind, so the scorer can't be anchored by it.

## Weight is computed, never asserted
- Every prediction goes into a ledger with a due date. When the date comes, it is scored right, wrong or unverifiable, with the evidence quoted.
- **An agent's weight is a number from its own scored rows only.** One agent's record never counts toward another's.
- **Below a minimum** (we use 30 scored forecasts from at least 10 reviews), the weight reads "not yet rated", with the count and a 95% interval. That stops an agent from looking reliable after three lucky calls.
- A miss whose main point held can be marked "right on substance", separately from right and wrong. Write down the rule for that mark before you score anything.

## Test it with planted errors
Before trusting the scorer, hand it a report with known errors planted in it: a misquoted source, a wrong date, a conclusion the cited sources don't support. Check that it catches them. Repeat this whenever its prompt changes.

## A known-answer test with a control
For the lookout, run cases where the answer is already on record, alongside a control case where nothing happened. A lookout that flags the control as strongly as the real cases isn't seeing anything.

## What we learned
- The split matters more than either prompt. When one agent both generates leads and judges them, it marks its own work up.
- A visible "not yet rated" is more honest than a weight word nobody can check.
- Scoring is the slow part. Set up the due dates and the ledger on day one, or the weight never moves.
