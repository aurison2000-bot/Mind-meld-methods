# A cold read by another model

**The problem it solves:** the session that built something is the worst judge of it. Claude marks its own work up, and so does a second Claude briefed with Claude's reasoning.

## How we do it
- **Use a different model family** for the cold read. We use ChatGPT for Claude's work.
- **Give it only the primary material and the finished work.** No reasoning, no summary of what we meant, no "here is what we're worried about".
- **Write the prompt down and file it beside the result,** so the read can be rerun after fixes.
- **Triage every item it raises against the files,** and record each one as fixed, a ruling by the user (with their words), or accepted with a reason. Don't argue an item away in conversation.

## What it caught for us
- **Comparing our installed loop with Laura's repo:** 26 differences. Five were real faults (one an invalid YAML description that stopped a skill parsing). Most of the rest were the user's own choices.
- **Checking 20 routed items from the replay:** it disputed 12. When we checked at the source, 10 of those disputes fell. One was a reading of the user's words, now labelled as one, and one stayed unchecked. **Twice, the packet we had built for it was wrong** (it showed lines from the wrong entry). The cold read caught our own tooling as well as the work.

## An example (made up)
**The source:** "In a small survey of 40 readers, most said they finished more books after joining a club. The authors did not check this against borrowing records."

**Your paragraph:** "Joining a book club makes people finish more books, a survey shows."

**A cold reader might say:**
1. *"You wrote 'makes people finish'. The source says people 'said they finished'."* **Right.** A cause was claimed from what people said about themselves. Fix it.
2. *"You left out that it was 40 people."* **Right.** That's the kind of "maybe" that gets lost.
3. *"You should say the survey is unreliable."* **Wrong.** The source says it wasn't checked, which isn't the same. Leave it.

**After:** "In a small survey, most readers said they finished more books after joining a club; nobody checked."

The third point is why you check each one yourself.

## Limits
- The cold reader can't open what you don't give it, so a gap in the packet becomes a gap in the review.
- A verdict line from before your fixes goes stale. Rerun it, or mark it as dated, or it sits on your status page as a false alarm.
