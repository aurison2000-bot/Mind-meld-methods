# Evidence: what each piece fixed, the test, and its tier

Tiers: **ran once clean** means seen working once. **Verified** means a named test passed. **Working** means it held for a week of real use, with an independent check written down. Every number below comes from a test or count we ran ourselves on one setup, so treat it as one data point, not a benchmark.

| Piece | What it fixed | Test | Tier |
|---|---|---|---|
| Rules injected at session start (a SessionStart hook in our own plugin; not in this repo) | Rules not reaching sessions | Plugin eval: a control phrase known with the plugin 2 of 2, without it 0 of 2. "Research before answering" 3/3 with the rules vs 0/3 without. "Decide, no option menu" 3/3 vs 1/3. "State the risk once" 3/3 vs 0/3. About $4. | Verified |
| [Claim gate](hooks/claim_gate.py) (Stop) | Unchecked "done" or "works", the user's reasons stated unquoted, steps handed over with no checks | 23 gold cases right, with 3 known misses by design. On 593 past replies it would block 5.4%, about half of those justified. Live: blocked a bare "The publish job works." and the redo said it was unchecked. | Verified |
| [Link checker](hooks/link_check.py) | Made-up and dead links | 8 controls: 4 real live, 3 fake caught, 1 bot wall left unknown. 137 past links: 118 open, 16 unchecked, 3 really dead. Live: a fake link was refused 2 of 2. | Verified |
| [Research trigger](hooks/research_trigger.py) (UserPromptSubmit) | Research skill never loading (listing over budget) | 22/22 trigger cases. Live: the first tool call was the skill 3/3, and the near miss loaded nothing. A/B 5/6 vs 4/6. On 1,119 real prompts it fired on 22%. | Verified |
| Method trigger (same hook) | "Research the method before recommending one" held 1 in 8 as a written rule | Fired on the misses in the corrections retest | Ran once clean |
| [Context rollover](hooks/context_watch.py) | Bloated, slow, costly sessions; silent compaction | Thresholds chosen by break-even on 22 threads. Self-test 2/2. | Verified |
| Rule diet ([rule-diet.md](patterns/rule-diet.md)) | 24,500 words of start-up rules, the core said up to 7 times | Start-up 67,023 → 45,361 tokens. A fresh session quoted rules verbatim. Cold filing test 12/12. | Verified |
| 12-line corrections page ([corrections-load-test.md](patterns/corrections-load-test.md)) | Corrections not reaching sessions | Blind-graded: core alone 19 to 23/40, long page 28/40, short page 33/40. Everyday items 18/18. | Verified |
| One PreToolUse dispatcher with 7 checks | Rules a script can see (stamps, append-only, close without a wrap, …) | Self-test 37/37 (known-bad and known-good for each). Live on the thread-message tool. | Verified |
| Sitting wrap in a fork ([sitting-wrap.md](patterns/sitting-wrap.md)) | Long discussions never wrapping (0 of 15) | One read-only test found what a cheaper summary missed. First unattended night: 9 forks, all completed, and the night net caught 0 sittings with a person in them. | Ran once clean |
| State-file guard (diff after a background edit) | Background copies editing what they were told not to | 5 stub cases out of 5. A real fork's own-line edit kept, and 3 rule-breaking edits restored during the replay. | Verified |
| Chat keeper | The coordinator's chat never saved or wrapped | Pages filed from a live thread's transcript. Nightly chat wrap ran. | Ran once clean |
| Replay of the wrap over 262 old sessions ([replay.md](patterns/replay.md)) | Months of unwrapped history | 333 items routed. Proof sample 10/10. Cold check by another model: 0 filed wrongly out of 20 (10 of its 12 disputes fell when checked). | Verified (one run) |
| "What works" register ([what-works-register.md](patterns/what-works-register.md)) | Fixes breaking things that were working | Nightly. Caught its own offline false alarm. | Ran once clean |
| Her text as the base, with a drift check ([where-we-left-laura.md](patterns/where-we-left-laura.md)) | Silently running a cousin of her method | Her body byte-exact in both skills. Changing one word makes the check fail. | Verified |
| Relays count as the user writing ([projects-beta-loop.md](patterns/projects-beta-loop.md)) | Threads given new work by relay never wrapped again (26 in a week) | In the hours after the fix: 14 sitting wraps, all completed; every thread wrapped after the user's last message, relayed asks included. | Ran once clean |
