# Rolling a session over by the numbers

**Rule:** warn at 300,000 tokens of context and roll over at 400,000, or right after any compaction. Rolling over means: finish the step, run the wrap, write a START-HERE file for the next session, and tell the user in one line. The hook is [../hooks/context_watch.py](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/checks/hooks/context_watch.py).

## How context is measured
Context = the input side of the latest model call: `input_tokens + cache_creation_input_tokens + cache_read_input_tokens`. That is the same formula as Claude Code's status line.

## Why
- **Cost.** Every call re-sends the whole conversation. One of our threads ran to 966K and averaged about 606K tokens per call (398.5M tokens over 657 calls, measured). Rolling over keeps the average near 230K per call, roughly 2.5 times cheaper. That's a rough figure that ignores the difference in cache rates.
- **Idle compaction.** Claude Code's docs say a session past about 200K tokens that sits idle gets compacted shortly before its cache expires. A user who works in bursts loses detail without noticing. We treat any compaction as a rollover trigger.
- **Quality.** Chroma's context-rot study found performance "grows increasingly unreliable as input length grows". Lost in the Middle found the middle of a long input is used worst. Neither gives a safe number, and both say shorter is better.
- **Room to work.** Measure your own start-up load first: ours was 158K in our working threads before the [rule diet](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/rules/rule-diet.md). That's a different measure from rule-diet.md's 67K, which was a fresh `claude -p` session. A roll at 400K leaves enough room for one real task.

## History
We started at 250K and 300K. After a break-even check on 22 threads, plus what other practitioners reported, we raised it to 300K and 400K the same day.

**A useful finding:** a restart in the same thread did *not* reread the old conversation. Every restart, same thread or new, began at the start-up load. So "rolling over" doesn't need a new thread, only a fresh session with a good START-HERE file.
