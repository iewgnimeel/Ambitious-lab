# Papers used in this test

The full texts are not stored in this repo. Read them on arXiv, or rebuild the local copies from this folder's parent (`experiments/b7-overclaim/`):

```sh
python3 scripts/fetch_papers.py   # downloads all 14 papers to papers/<arxiv_id>.txt
python3 scripts/judge.py prompts  # rebuilds build/judge_prompts/
```

The script downloads the latest arXiv version. The versions below are the ones used in the test. The script rewrites `MANIFEST.tsv`, so if `git diff papers/MANIFEST.tsv` shows a changed checksum, the text differs from the one tested.

The rebuilt prompts are not byte-identical to the ones used in the test: the number matching was fixed after the run, so 15 of the 28 differ in one or two location hints. The paper text and the proposals are the same.

Licences are as shown on the arXiv HTML pages when the papers were downloaded.

| Paper | arXiv version used | Licence shown |
|---|---|---|
| Invisible Saboteurs: Sycophantic LLMs Mislead Novices in Problem-Solving Tasks | [2510.03667v2](https://arxiv.org/abs/2510.03667v2) | CC BY 4.0 |
| LLM-Generated Ads: From Personalization Parity to Persuasion Superiority | [2512.03373v1](https://arxiv.org/abs/2512.03373v1) | CC Zero |
| It's a TRAP! Task-Redirecting Agent Persuasion Benchmark for Web Agents | [2512.23128v3](https://arxiv.org/abs/2512.23128v3) | CC BY 4.0 |
| Perceived Political Bias in LLMs Reduces Persuasive Abilities | [2602.18092v1](https://arxiv.org/abs/2602.18092v1) | arXiv.org perpetual non-exclusive license |
| Good Arguments Against the People Pleasers: How Reasoning Mitigates (Yet Masks) LLM Sycophancy | [2603.16643v1](https://arxiv.org/abs/2603.16643v1) | arXiv.org perpetual non-exclusive license |
| Too Polite to Disagree: Understanding Sycophancy Propagation in Multi-Agent Systems | [2604.02668v2](https://arxiv.org/abs/2604.02668v2) | CC BY-NC-SA 4.0 |
| Detecting and Correcting Reference Hallucinations in Commercial LLMs and Deep Research Agents | [2604.03173v1](https://arxiv.org/abs/2604.03173v1) | CC Zero |
| Commercial Persuasion in AI-Mediated Conversations | [2604.04263v1](https://arxiv.org/abs/2604.04263v1) | CC BY-SA 4.0 |
| Length Penalties Make Chain-of-Thought Less Monitorable | [2607.09786v4](https://arxiv.org/abs/2607.09786v4) | CC BY 4.0 |
| Who is the Agent to Blame? Localizing Faithfulness and Citation Mistakes in Agentic Deep Research | [2608.24306v1](https://arxiv.org/abs/2608.24306v1) | arXiv.org perpetual non-exclusive license |
| BAITBENCH: Measuring Agent Reward Hacking with Optional Shortcuts Planted in ML Tasks | [2608.30724v1](https://arxiv.org/abs/2608.30724v1) | CC BY 4.0 |
| A light-touch AI literacy intervention helps protect against AI political persuasion | [2609.16432v2](https://arxiv.org/abs/2609.16432v2) | CC BY 4.0 |
| When Charts Deceive Web Agents: A Paired Benchmark for Misleading Visualization-Grounded Tasks | [2610.12823v2](https://arxiv.org/abs/2610.12823v2) | arXiv.org perpetual non-exclusive license |
| Self-Consistency of Entity Sets and Citations in a Deep Research System under Repeated Prompting | [2610.26421v1](https://arxiv.org/abs/2610.26421v1) | arXiv.org perpetual non-exclusive license |
