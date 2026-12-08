# Continuity across chats

**Draft v0 — 2026-12-09, not decided**

The recurring problem may be continuity, rather than a shortage of ideas. Several failure modes seem related but distinct:

- **Fragmentation:** the same discussion happens in many chats.
- **Bloat and compaction loss:** a long chat grows hard to use, and compaction can lose its own earlier answer.
- **Intent drift:** an agent overfits to the latest message and forgets the broader aim.
- **Unrecorded decisions:** a choice is made in chat but never written down or later remembered.
- **Stranded artifacts:** useful work stays in provider folders or scratchpads instead of a durable repo.

## A two-layer idea

Could continuity use two layers, somewhat like event sourcing?

1. **Raw layer:** append-only source records, kept out of the default session context. This preserves what happened without loading everything each time.
2. **Distilled layer:** short, maintained notes read at every session start. These might hold current intent, active questions, decisions, and links to raw records.

Possible session-start reading list: a single page at most, with links to the current intent, active bet (if any), recent decisions, and relevant source records. Is one page enough, and what earns a place on it?

Possible session-end step: distill new context and record any decisions, uncertainties, or artifact locations. **Who does this is OPEN:** the agent, a hook, or a weekly human pass? Could responsibility vary by kind of information?

## Related ideas to examine

ADRs and decision records preserve choices and rationale. Lab notebooks keep dated observations and experiments. Zettelkasten links small notes. RFCs invite review before a proposal settles. Nonaka’s SECI model describes knowledge moving between tacit and explicit forms. These are points of comparison, not yet a design prescription.

## Open questions

- What exactly belongs in the raw layer, and where should it live?
- How can notes preserve provenance without copying private or sensitive material into a public repo?
- What is the smallest useful session-start page?
- How are corrections, reversals, and stale summaries represented?
- Who performs the end-of-session distillation, and how is it checked?
- Could this be tested in one project before it becomes a general method?
