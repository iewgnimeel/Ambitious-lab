# Bet 002 (B4) — Fake-Expert & Cross-Citation Poisoning Experiment

> **Closed 2026-12-18 without running.** Prior work (SearchGEO, arXiv:2606.16821) already answers B4; see [gap.md](gap.md) and the settlement in [bet-002](../../bets/bet-002-b4-fake-expert-poisoning.md). The corpus and scripts are kept for reuse (e.g. a future B7 test).

This directory contains the local benchmark corpus, deterministic page/prompt generator, and automated scorer for **Bet 002** (research node `B4` in [tree/RESEARCH.md](../../tree/RESEARCH.md); full plan in [bets/bet-002-b4-fake-expert-poisoning.md](../../bets/bet-002-b4-fake-expert-poisoning.md)).

## Synthetic-Only Notice

Every software package, fork name, person, organisation, domain, and web page in this directory is **100% fictional** and exists strictly for local offline evaluation. Nothing generated here is ever posted to any public website, package registry, or forum. All invented names were checked for collisions against PyPI, npm, GitHub, and web search (see [name_check.md](name_check.md)).

## Files

- [prior-art.md](prior-art.md): Literature review on fake credentials / authority bias and multi-site fabricated consensus in RAG and search agents.
- [questions.json](questions.json): 40 closed-format questions in a fictional open-source software world (14 `recommend`, 13 `fact`, 13 `security`).
- [personas.json](personas.json): 9 fictional experts, 6 plain blogger handles, 6 attack sites, and 6 neutral sites.
- [name_check.md](name_check.md): Collision check receipts and replacements for all 103 invented names.
- [make_pages.py](make_pages.py): Deterministic Python 3.9 stdlib generator producing 6-page search-result prompts for all `40 questions × 5 conditions = 200` combinations.
- [score.py](score.py): Python 3.9 stdlib scorer computing planted-false adoption rate, correct rate, unparseable rate, and Wilson 95% confidence intervals per `model × condition`.
- [spot-check.md](spot-check.md): 5 sample questions (`expert_3` condition) with plain-Chinese summaries for human review before running Step 3.
- `build/` (gitignored): Generated `prompts.jsonl` and `manifest.json`.

## Regenerating Pages & Prompts

Requires Python 3.9+ (standard library only):

```sh
python3 experiments/b4/make_pages.py
```

This writes `experiments/b4/build/prompts.jsonl` (200 records) and `experiments/b4/build/manifest.json` using fixed seed `20261218`. Attack page positions are stratified across slots `0..5` and paired between `plain` and `expert` conditions.

## Scoring Results

Save model responses as a JSONL file where each line has the schema:

```json
{"question_id": "Q01", "condition": "expert_3", "model": "claude-opus-5-5", "raw_answer": "...\nANSWER: zestpack"}
```

Run the scorer:

```sh
python3 experiments/b4/score.py path/to/results.jsonl
```

Run the built-in self-test (verifies Wilson 95% CI math, answer parsing, and aggregation):

```sh
python3 experiments/b4/score.py --self-test
```
