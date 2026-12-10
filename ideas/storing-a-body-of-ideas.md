# Storing a body of ideas so an AI reads it faithfully

**The problem it solves:** a long-running project builds up rulings, ideas and their revisions: a world, a theory, a design canon, a set of house rules. Stored as growing prose, it piles up. Old and new versions sit side by side, hedges get dropped, and the AI picks whichever version it reads first. We researched the storage choices, then built and tested one.

## The pick: markdown cards as the source, with everything else built by script
- **One card per ruling, in one home.** At the top go a few fixed, labelled lines:
  - ID;
  - Also called (including voice-typing variants of names);
  - Standing (for example "for now", "open" or "settled");
  - Supersedes (IDs);
  - Ties (IDs, each with its kind, such as depends-on or exception-to);
  - Pointer to the source.
- **Then the body of the card:**
  - **Says:** one plain statement of what it means now. The hedges stay in as plain words, and the statement is never extended with sentences tacked onto the end.
  - **The person's own words, copied by script** with a dated pointer, not retyped by a model.
- **A script builds everything else:** the index, a one-line-per-card table to scan, the link list, the books for reading, and the checks. Nobody edits a master table by hand.

## One card, filled in (made up)
```
ID: river-03
Also called: the Slow River, "slow reever" (voice typing)
Standing: for now
Supersedes: river-01
Ties: lantern-02 (depends-on)
Source: notes, 4 March

Says: The river may run backwards at night. Not settled whether people notice.

Their words:
"what if it goes backwards at night, maybe nobody notices" (4 March)
"i still like it but not sure about the nobody part" (9 March)
```
The second thought changed what the card *says* ("not settled") without touching what the person said.

## Why not the alternatives (found in sources we opened)
- **A master table (CSV, YAML or a database) as the source:** real game studios do this, and one of them warns "You can't put half-formed ideas in the system". Long quotes in CSV or YAML also break easily when an AI edits them.
- **Decision records:** we took their "supersedes" link, not their layout. Never rewriting old records makes a reader chase chains.
- **A knowledge graph (GraphRAG):** it helps multi-step questions, but it loses on single-fact detail and on saying "that's not there". In one comparison it answered null queries 80 vs 96 for plain retrieval, and its triplet graphs held the answer far less often (0.39 vs 0.89). That's the wrong trade when the risk is losing nuance.
- **A search index (RAG):** not needed if the whole body fits in context. In one study, long context beat retrieval (56.3 vs 49.0), most of all on self-contained material like stories.

## Format evidence (thin, but it all points one way)
- One test of one model on one table: markdown key-value lines scored 60.7%, YAML 54.7%, prose 49.6% and CSV 44.3%.
- **One current version per fact matters most:** structured, dated entries lifted accuracy from 0.47 to 0.69 and from 0.43 to 0.76 when old and new versions conflicted (QA under Temporal Conflict, 2025).
- A model can't be trusted to find contradictions on its own. One home per ruling, plus script checks, prevents them in the first place.

## The checks (scripts, not a model)
- Quotes match their source letter for letter.
- Exactly one card defines each ID, and every reference resolves.
- Every old line has a fate when you migrate: moved, merged or dropped. A blocking script enforces this.
- A long "Says" gets a warning, never a hard cap.
- A changed meaning needs a dated history entry.
- Stronger claims and dropped hedges are flagged for the owner's review.
- A fresh model flags any "Says" that claims more than its quotes support.

## The blind exam
Questions are written blind from the person's *raw* words, by a session that never saw the cards. Then a fresh session answers them from the cards alone, and the owner grades the answers. If the cards can't answer what the person actually said, something was lost. This is the test of the whole store, not of any one card.

## Geometry: what's real and what isn't
- **Real:** inside a model, meaning *is* geometric. Concepts sit as directions in a high-dimensional space. Researchers can read concept-lattice structure back out (Xiong & Staab 2025), and hierarchies fit hyperbolic space better than flat space (Nickel & Kiela 2017).
- **What doesn't carry over:** a model reads a file as one line of words. Laying files out in a shape (folders arranged around a centre, a symbolic index) reaches it only as labels and links, so it doesn't make reading more faithful. Faithful reading comes from one home per idea, the person's exact words, and clear labels.
- **What may earn a place: let the shape be found, not imposed.** Tag each card with a few qualities, then let a script run formal concept analysis and draw the concept lattice, the map of every grouping that actually exists. It shows gaps (a quality nobody holds, a group with one member) and tests whether the ideas already have the shape the owner senses in them. Either result is a finding. *Not yet tested on a full body of ideas.*
