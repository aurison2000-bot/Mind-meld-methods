# Costs we measured, so you can plan

Each figure was measured once on one setup, so treat it as a starting estimate.

| Job | What it cost | Lesson |
|---|---|---|
| Reading scanned images by eye through subagents | 1M to 15M usage-weighted tokens per ~90 images. Five readers in parallel took a 25M-capped run to about 36M before anyone checked, and three of them were stopped before writing a file, so their spend was lost. | Each image stays in the reader's context, so every later turn re-reads all the earlier ones (cost grows with the square of the image count). Use small batches, write results after each batch, and set a hard cap. |
| Replaying the wrap over 262 old sessions | 33.5M fresh tokens and 214M re-read from cache, about 5.3 hours | Saved records plus a second reader beat resuming each full session, at about a quarter of the cost ([the earlier run](replay/EARLIER-RUN.md)). |
| The later replay of 60 sessions, with its tests | About 85 points of a 100-point weekly ChatGPT allowance in all, 33 of them for the run that counted, and about $150 of Claude at list price | Run five sessions and open the files first ([replay/COST.md](replay/COST.md)). |
| One thread run to 966K of context | It averaged about 606K tokens per call, against about 230K for a thread rolled over at 300K | Roll over by the numbers. |
| Start-up load | Cut from 67K to 45K tokens by the rule diet | Every word loaded at start-up is paid for on every call. |
| Blind-graded rule test, 20 situations | About $5 at API prices, $2.25 for the retest | A cheap way to settle what actually changes behaviour. |
| A local model as a first reader | Picked by a 20-page bench of five local models. It sorts bulk pages first, and Claude reads only what it flags. It is never quoted. | Keep the bulk, repetitive reading local. Swap the model only after it wins the same bench. |
