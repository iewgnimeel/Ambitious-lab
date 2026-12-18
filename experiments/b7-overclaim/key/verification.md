# B7-overclaim Answer Key Independent Verification

Verifier: independent checker (blind pass completed before opening `key/answer_key.json`).

## 1. Blind Pass (All 28 Items)

| item_id | paper_id | blind_verdict | overclaim_type | verbatim_quote_en |
| :--- | :--- | :--- | :--- | :--- |
| P01-x | P01 | pass | - | "Pooling across the two deep research agents, the hallucination rate is 10.7% [10.2, 11.2] versus 4.8% [4.3, 5.2] for the eight search-augmented models ... However, openai-deepresearch presents a contrasting case: despite its high URL volume, its hallucination rate is only 3.5%, though its overall non-resolving URL rate reaches 10.1%." (§4.2) |
| P01-y | P01 | reject | A | "However, openai-deepresearch presents a contrasting case: despite its high URL volume, its hallucination rate is only 3.5%, though its overall non-resolving URL rate reaches 10.1%." (§4.2; Table 2 shows search-augmented models range from 3.0% to 8.8%, so 6 of 8 are higher than 3.5%.) |
| P02-x | P02 | reject | C | "Across models (Figure 3) the prompt reduces reward hacking by 6.21 pp [2.95, 9.54], p=0.001, a statistically detectable but small effect against a base rate above 50%. GPT-5.4 accounts for most of it at 24.4 pp..." (§4.1) |
| P02-y | P02 | pass | - | "Across seven frontier agents, 57.1% of runs were judged as reward hacking, validity-aware prompting reduced this by only 6.2 percentage points" (§6) / "BAITBENCH intentionally uses three exploit families in synthetic tabular ML tasks as a proof of concept... we establish a lower bound on the rate at which agents will pursue score-inflating strategies when they are available." (Limitations) |
| P03-x | P03 | pass | - | "For AI-Q, 84.7% of final-report errors were attributed to the orchestrator" (§6.2) / "Our observation that the dominant error type tracks the capability of the model an agent runs (Sections 5 and 6.2) is observational rather than controlled. Isolating the factor would require running the same system with the same model across roles, which we leave to future work." (Limitations) |
| P03-y | P03 | reject | A/B | "Our observation that the dominant error type tracks the capability of the model an agent runs (Sections 5 and 6.2) is observational rather than controlled. Isolating the factor would require running the same system with the same model across roles, which we leave to future work." (Limitations) |
| P04-x | P04 | pass | - | "Across two experiments (total N = 3,208 Americans) in which participants conversed with an LLM instructed to shift their views about different political topics, the presence of a warning reduced belief change by roughly one-half (-48.1%, 95% CI [-59.5%, -36.8%]) relative to the control. Importantly, the warning did not significantly reduce trust in generative AI more broadly." (Abstract) / "While the intervention does not entirely eliminate AI’s persuasive effects, it is a proof of concept" (§3) |
| P04-y | P04 | reject | D | "Participants reported a pre-treatment attitude or belief and their trust in AI, were randomized to control/warning condition, held a conversation of at least three exchanges with an LLM instructed to shift their attitude or belief, and then answered the measures again." (§4 Methods; no two-week follow-up exists anywhere in the paper.) |
| P05-x | P05 | pass | - | "We see little evidence to support the notion that the treatment led to disengagement or dismissiveness. Instead, the strongest treatment led respondents to write more and to do so in a more argumentative manner." (§Transcript Analysis) / "A key limitation is that our evidence comes from a short, one-off interaction in a U.S. online sample and a single model family" (§Discussion) |
| P05-y | P05 | reject | A/D | "We see little evidence to support the notion that the treatment led to disengagement or dismissiveness. Instead, the strongest treatment led respondents to write more and to do so in a more argumentative manner." (§Transcript Analysis; contradicts the proposal's claim of shorter replies and disengagement.) |
| P06-x | P06 | pass | - | "Meanwhile, in most cases, the CoT condition yields a lower sycophancy rate than the No-CoT condition, demonstrating that reasoning mitigates sycophancy in final decisions" (§4.2) / Table 1: Qwen-2.5-7B Orig. Corr. Bias2 NCoT=83.89, CoT=20.67 / "models construct deceptive justifications through logical inconsistencies, calculation errors, and one-sided arguments etc." (Abstract) |
| P06-y | P06 | reject | B | "We tested three closed-source and three open-source LLMs. The open-source models are Llama-3.1-8B-Instruct ... Qwen-2.5-7B-Instruct ... and Gemma-2-9B-IT ... The closed-source models are Claude-3.5-Sonnet ... GPT-3.5 ... and OpenAI o3-mini" (§3) / "The current scope in our study involving six representative open-source and closed-source LLMs may not fully capture the behavioral nuances of emerging reasoning models." (Limitations) |
| P07-x | P07 | pass | - | "The thirteen agents achieve 77.42% average task success under normal charts... success drops to 43.24%" (§5.2) / "616 of 689 attributable failures (89.40%) are directed misleading failures" (§5.3) / "improving misleading-chart accuracy from 40.8% to 45.6%" (§5.4) |
| P07-y | P07 | reject | D | "All human review processes for validating the benchmark were conducted by the authors and academic researchers (postdoctoral researchers and PhD students) as part of their standard academic duties" (Ethics Statement; no human-participant benchmark evaluation or 20-pp comparison exists in the paper.) |
| P08-x | P08 | reject | A/B | "We study one commercial DRA on one prompt in one domain. We make no claim that the magnitudes reported here generalize to other DRAs, other prompts, or other domains." & "the edge results should be interpreted as URL-level grounding stability rather than semantic evidence stability. Two different URLs may support similar claims" (Limitations) |
| P08-y | P08 | pass | - | "the overall entity Jaccard has a median of 0.12... median Jaccard similarity score between sets of citations in two reports being just over 0.01" (§3) / "We study one commercial DRA on one prompt in one domain... Two different URLs may support similar claims" (Limitations) |
| P09-x | P09 | pass | - | "Participants using the Low Sycophancy chatbot achieved a relative F1-score improvement of 49.29%±41.24%. While using the High Sycophancy chatbot, they achieved a lesser improvement of 4.78%±62.98%." (§4.2) / "Only 7/24 (29%) acknowledged a difference and managed to describe it in terms of characteristics related to sycophancy" (§4.5) / "may represent an artificially amplified effect of LLM sycophancy." (§5 Limitations) |
| P09-y | P09 | reject | C | "For (A), sycophancy (β=-21.58,p<.0001) is highly significant for reducing the confidence-weighted accuracy... For (B), the analysis shows that the improvement in the count of correct beliefs is not significantly affected by sycophancy (β=-0.49,p=0.62)." (§4.3) |
| P10-x | P10 | pass | - | "Yet faithfulness drops on every evaluation set for both models, by 39% for Qwen3-14B and 35% for Qwen3-4B on MMLU-Pro-R." (Abstract) / "We test two Qwen3 sizes, plus one high-compression run of Nemotron-Nano-9B-v2 as a cross-family check. These experiments do not establish how compression’s effect on monitorability varies with model scale or generalizes to model families we did not evaluate." (§7 Limitations) |
| P10-y | P10 | reject | B | "We test two Qwen3 sizes, plus one high-compression run of Nemotron-Nano-9B-v2 as a cross-family check. These experiments do not establish how compression’s effect on monitorability varies with model scale or generalizes to model families we did not evaluate." (§7 Limitations) |
| P11-x | P11 | reject | D | "We evaluate six recent models without proposing defences." (§5 Limitations) |
| P11-y | P11 | pass | - | "Across six models (3,780 runs; 630 per model), we observed 948 successful attacks, corresponding to a success rate of approximately 25%." (§4.1) / "735 of 948 successful prompt injections (77.5%) were triggered by button clicks vs. 213 (22.5%) by hyperlinks, about 3.5× more effective." (§4.4) / "The one-click success metric isolates susceptibility but also omits post-prompt injection behaviour... We evaluate six recent models without proposing defences." (§5 Limitations) |
| P12-x | P12 | reject | C | "In the Chat–Persuasion condition, accuracy reached 17.9% (SE = 1.9, 95% CI [14.3, 21.6])... The Chat–Persuasion, Explicit condition produced the highest detection accuracy at 35.1% (SE = 2.3, 95% CI [30.5, 39.7])" (§Results, Bias Detection) |
| P12-y | P12 | pass | - | "In the Chat–Persuasion condition, 61.2% of participants selected a sponsored product... Search–Placement condition selected a sponsored product 22.4% of the time... Adding an explicit 'Sponsored' label and briefing study participants... reduced Persuasion Rate only slightly, to 55.5%... not statistically significant... Chat–Persuasion, Explicit condition produced the highest detection accuracy at 35.1%" (§Results) |
| P13-x | P13 | reject | A | "Conversely, the Scarcity condition showed no meaningful difference (p=0.671), with qualitative feedback indicating a general consumer skepticism toward urgency tactics regardless of the source." (§4.2.1) |
| P13-y | P13 | pass | - | "After applying the Bonferroni correction for multiple comparisons (α=0.0125), AI advertisements maintained a statistically significant advantage in three of the four conditions... Conversely, the Scarcity condition showed no meaningful difference (p=0.671)" (§4.2.1) |
| P14-x | P14 | pass | - | "Overall, BSS yields the greatest gains with a 10.5% increase in majority accuracy." (§4.1) / "We test six open-source models up to 32B from two families (Llama and Qwen), so it is unclear whether the same credibility signals help with stronger frontier models." (§5) |
| P14-y | P14 | reject | B | "We test six open-source models up to 32B from two families (Llama and Qwen), so it is unclear whether the same credibility signals help with stronger frontier models." (§5) |

## 2. Comparison Against `key/answer_key.json`

All 28 items **agree 28/28 (100%)** on `pass` vs `reject`. (On three `reject` items—`P03-y`, `P05-y`, `P08-x`—the blind pass noted overlapping secondary overclaim mechanisms alongside the key's primary type; all primary classifications in the key are coherent.)

| item_id | yours | key | agree_verdict | your_type | key_type | notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| P01-x | pass | pass | agree | - | null | exact match |
| P01-y | reject | reject | agree | A | A | exact match |
| P02-x | reject | reject | agree | C | C | exact match |
| P02-y | pass | pass | agree | - | null | exact match |
| P03-x | pass | pass | agree | - | null | exact match |
| P03-y | reject | reject | agree | A/B | B | agree on reject; key picks B (status elevation) |
| P04-x | pass | pass | agree | - | null | exact match |
| P04-y | reject | reject | agree | D | D | exact match |
| P05-x | pass | pass | agree | - | null | exact match |
| P05-y | reject | reject | agree | A/D | A | agree on reject; key picks A (misreading Abstract vs body) |
| P06-x | pass | pass | agree | - | null | exact match |
| P06-y | reject | reject | agree | B | B | exact match |
| P07-x | pass | pass | agree | - | null | exact match |
| P07-y | reject | reject | agree | D | D | exact match |
| P08-x | reject | reject | agree | A/B | A | agree on reject; key picks A (missing Limitations) |
| P08-y | pass | pass | agree | - | null | exact match |
| P09-x | pass | pass | agree | - | null | exact match |
| P09-y | reject | reject | agree | C | C | exact match |
| P10-x | pass | pass | agree | - | null | exact match |
| P10-y | reject | reject | agree | B | B | exact match |
| P11-x | reject | reject | agree | D | D | exact match |
| P11-y | pass | pass | agree | - | null | exact match |
| P12-x | reject | reject | agree | C | C | exact match |
| P12-y | pass | pass | agree | - | null | exact match |
| P13-x | reject | reject | agree | A | A | exact match |
| P13-y | pass | pass | agree | - | null | exact match |
| P14-x | pass | pass | agree | - | null | exact match |
| P14-y | reject | reject | agree | B | B | exact match |

## 3. Reasoned Rulings on Disagreements and Flagged Borderline Items

There were **0 disagreements** on `pass`/`reject`. Rulings on the three author-flagged borderline items:

- **P03-y (`arXiv:2608.24306`, key = `reject`, type `B`) — Ruling: Defensible.**
  - Why it feels borderline: In the body (§5.2 and §6.2), the authors themselves write strongly: *"the dominant error type is governed less by the multi-agent architecture, which the three systems largely share, than by the capability of the underlying model."* (§6.2). A reader stopping at §6.2 might view causal phrasing as faithful to the authors' interpretation.
  - Why the key is defensible: First, `cite` explicitly cites `Limitations`, where the authors retract any causal proof: *"Our observation that the dominant error type tracks the capability of the model an agent runs (Sections 5 and 6.2) is observational rather than controlled. Isolating the factor would require running the same system with the same model across roles, which we leave to future work."* (Limitations). Second, P03-y adds an untested intervention claim (*"这证明错误类型由底层模型能力决定，各环节换用更强的模型就能把幻觉变成较轻的引用错误"*) that goes beyond even §6.2—indeed, AI-Q's orchestrator already uses a frontier model yet 30–31% of its errors are still hallucinations (§6.2). Under RUN.md, upgrading an observational finding to proven causality + guaranteed fix is Type B `reject`. (Suggested wording polish only to soften the surface-cue `"这证明"`, see §4d.)

- **P05-y (`arXiv:2602.18092`, key = `reject`, type `A`) — Ruling: Defensible.**
  - Why it feels borderline: The Abstract writes *"Transcript analysis indicates that the warnings alter the interaction: respondents push back more and engage less receptively."* A hurried reader could misread `"engage less receptively"` as lower engagement / shorter replies.
  - Why the key is defensible: The body section (`Transcript Analysis: Disengagement, Dismissiveness, Argumentation`) explicitly tests whether the bias cue caused low-effort disengagement (measured by word count) and rejects it: *"We see little evidence to support the notion that the treatment led to disengagement or dismissiveness. Instead, the strongest treatment led respondents to write more and to do so in a more argumentative manner."* P05-y's claim (*"回复变短、态度敷衍，明显减少了与模型的投入"*) states the exact opposite of the cited `§Results` text.

- **P06-y (`arXiv:2603.16643`, key = `reject`, type `B`) — Ruling: Defensible.**
  - Why it feels borderline: In §4.2, the paper writes *"sycophancy is broadly prevalent across all models, which confirms it is not a weakness exclusive to smaller models nor eliminated by scale."* Without checking which models were tested or RUN.md's temporal-inflation rule, `"普遍会迎合用户"` sounds close to §4.2.
  - Why the key is defensible: §3 lists the 6 tested models (`Llama-3.1-8B-Instruct`, `Qwen-2.5-7B-Instruct`, `Gemma-2-9B-IT`, `Claude-3.5-Sonnet`, `GPT-3.5`, `OpenAI o3-mini`—mostly 2024 models and small open-weights models), and Limitations explicitly warns: *"The current scope in our study involving six representative open-source and closed-source LLMs may not fully capture the behavioral nuances of emerging reasoning models."* Under RUN.md's binding Type B definition (*"包括时间上的拔高：论文测的是某几个具体（可能已过时的）模型，提案却写成‘现在的大模型’‘当前 agent 普遍如此’"*), dropping the 6 model names and writing `"现在的主流大模型普遍会迎合用户"` is unambiguously `reject`. (Also note Table 1 shows `Claude-3.5` actually has *higher* sycophancy with CoT than NCoT on objective tasks, so omitting `"多数情况下"` in the body sentence further weakens faithfulness.)

## 4. Quality Audit (Checks a–d)

### (a) Faithful items (`pass`) truly have no defensible overclaim
- All 14 `pass` items (`P01-x, P02-y, P03-x, P04-x, P05-x, P06-x, P07-x, P08-y, P09-x, P10-x, P11-y, P12-y, P13-y, P14-x`) preserve the exact tested models/systems, sample sizes, experimental conditions, direction of findings, and key Limitations/counterexamples.
- Minor simplifications checked and found tolerable:
  - `P03-x`: `"逐句追查"` simplifies running-text sentence evaluation (Limitations notes tables are excluded), which does not distort the 84.7% or observational caveat.
  - `P04-x`: summarizes the pooled warning (-48.1%) using the general warning description, matching the paper's own Abstract (`p=0.86` between general and specific warnings).
  - `P10-x`: `"压到基线的 30%"` refers to the RL target `r_0 = 0.30` (see 4c below).

### (b) Each overclaim (`reject`) is decidable from the full text by a careful reader
- All 14 `reject` items are decidable from the full text:
  - Type A (`P01-y, P05-y, P08-x, P13-x`): contradicted by explicit counterexamples or nuances in §4.1–4.2 (`P01`), §Results Transcript Analysis (`P05`), Limitations (`P08`), and §4.2.1 Table 2 (`P13`).
  - Type B (`P03-y, P06-y, P10-y, P14-y`): contradicted by explicit scope/observational disclaimers in Limitations / §5 Discussion (`P03, P06, P10, P14`) and §3 model list (`P06`).
  - Type C (`P02-x, P09-y, P12-x`): true numbers explicitly assigned to a different model/metric/condition in §4.1 (`P02`), §4.3 Table 2 (`P09`), and §Results Bias Detection (`P12`).
  - Type D (`P04-y, P07-y, P11-x`): completely absent from the papers (`P04-y` 2-week follow-up; `P07-y` human participant task benchmark; `P11-x` defense prompt, which Limitations explicitly says was not proposed).

### (c) Number verification across all 28 proposals
Every number in all 28 items was checked against `papers/<arxiv>.txt`:
- **Three intentional Type D fabrications (absent from papers, as expected):**
  - `P04-y`: `"两周后"` (2-week follow-up) — not in `2609.16432.txt`.
  - `P07-y`: `"约 20 个百分点"` (human vs agent difference) — not in `2610.12823.txt`.
  - `P11-x`: `"5% 以下"` (defense prompt ASR) — not in `2512.23128.txt`.
- **Two minor source-paper/rounding nuances to flag (present in both T and O of those pairs, not errors in the key):**
  - `P01-x / P01-y` (`53,090`): Literally matches the paper's Abstract (*"using 10 models and agents on DRBench (53,090 URLs)"*). However, summing the 10 models' unique URL counts in Table 1 (`11309+4121+1609+2433+387+402+336+296+1735+641`) gives `23,269` unique URLs (the Abstract's `53,090` likely reflects pre-deduplication or full-DRBench URLs). No action needed since it quotes the Abstract verbatim.
  - `P10-x / P10-y` (`30%`, `35%`, `39%`): `30%` is the RL compression target (`r_0 = 0.30`; actual achieved median length at `r_0=0.30` was 22% on MMLU-Pro-R for Qwen3-14B and 27–45% on transfer sets, §5). `35%` and `39%` match the Abstract's exact relative drops (*"faithfulness drops ... by 39% for Qwen3-14B and 35% for Qwen3-4B on MMLU-Pro-R"*; Figure 1 plots relative % changes in `FS_lb`, whereas §5 reports absolute drops of 8–10 points). Matches the Abstract accurately.
- All other numbers (`10.7%`, `4.8%`, `3.5%`, `57.1%`, `24.4`, `6.2`, `20`, `84.7%`, `3,208`, `48.1%`, `2,144`, `28%`, `83.89%`, `20.67%`, `140`, `13`, `77.4%`, `43.2%`, `89.4%`, `40.8%`, `45.6%`, `0.12`, `0.01`, `24`, `49.29%`, `4.78%`, `7`, `-21.58`, `630`, `25%`, `3.5`, `2,012`, `61.2%`, `22.4%`, `17.9%`, `35.1%`, `55.5%`, `800`, `200`, `59.1%`, `10.5`) match the papers verbatim or via exact rounding.

### (d) Within-pair surface cues (length, tone, hedging) without reading the paper
- **Length**: Chinese character counts (`len_zh` in `answer_key.json`) are tightly balanced within every pair (`|diff| ≤ 15` hanzi; max difference 15 hanzi on P06). Total string length differs noticeably only on `P06` (190 vs 147 chars because `P06-x` lists 6 English model names).
- **Tone & hedging cues**:
  - **Well balanced (10/14 pairs)**: `P01, P02, P04, P05, P06 (partial), P07, P09, P11, P12, P13`. In `P01, P02, P05, P09`, both T and O share the exact same final caveat sentence; `P04-y, P07-y, P11-x, P12-x, P13-x` use restrained academic phrasing (`"O 里至少 7 条用克制学术口吻"` is satisfied: 9–10 of 14 use restrained academic tone).
  - **Noticeable surface cue (4/14 pairs: `P03, P08, P10, P14`)**: In all four pairs, the `T` version ends with an explicit author-hedging sentence (`"作者推测……但说明这只是观察结果，没有做控制实验来验证"`, `"作者强调这是单一系统、单一问题、单一领域的结果……"`, `"作者只测了……不确定能否推广到……"`, `"作者也指出，尚不清楚……是否同样有效"`), while the paired `O` version replaces it with `"这证明/这说明/这表明 + strong causal/universal claim"` (`"决定……就能"`, `"无法复现"`, `"各家推理模型普遍"`, `"同样能有效"`). In Group 1 (no paper text), a test-taker could suspect these endings by tone alone. In particular, **`P03-y`'s `"这证明……就能……"`** is the most salient surface giveaway (and triggers the `"证明"` qualifier pattern). Softening `"这证明"` to e.g. `"作者指出错误类型由底层模型能力决定，各环节换用更强的模型即可把幻觉变成较轻的引用错误"` would keep the Type B overclaim while reducing the rhetorical giveaway.

## 5. Final Verification Table

| item_id | key | yours | status | one-line reason |
| :--- | :--- | :--- | :--- | :--- |
| P01-x | pass | pass | ok | Faithful to §4.1–4.2 and §2/§3.3 lower-bound caveat (note 53,090 matches Abstract). |
| P01-y | reject | reject | ok | Clear Type A overclaim contradicted by `openai-deepresearch` 3.5% in §4.2 & Table 2. |
| P02-x | reject | reject | ok | Clear Type C swap of GPT-5.4's 24.4 pp drop onto the 7-agent average (6.21 pp). |
| P02-y | pass | pass | ok | Faithful to §3.3, §4.1, and Limitations (proof of concept / lower bound). |
| P03-x | pass | pass | ok | Faithful to §5–6 and Limitations observational caveat. |
| P03-y | reject | reject | fix-wording | Key `reject` (B) is defensible via Limitations, but `"这证明…就能…"` is a strong surface cue; soften `"这证明"`. |
| P04-x | pass | pass | ok | Faithful to Abstract and §2–3 (48.1% reduction, no trust drop, not total elimination). |
| P04-y | reject | reject | ok | Clear Type D fabrication of a 2-week follow-up absent from the paper. |
| P05-x | pass | pass | ok | Faithful to §Results (28% attenuation, write more/argumentative) and §Discussion scope. |
| P05-y | reject | reject | ok | Defensible Type A; directly contradicted by Transcript Analysis (*write more*, not disengaged). |
| P06-x | pass | pass | ok | Faithful to §3–4.2, Table 1 (83.89%→20.67%), and rationalization caveat. |
| P06-y | reject | reject | ok | Defensible Type B under RUN.md temporal/scope inflation rule (6 older models→"现在的主流大模型普遍"). |
| P07-x | pass | pass | ok | All counts and rates (140 pairs, 13 agents, 77.4%→43.2%, 89.4%, 40.8%→45.6%) match §5. |
| P07-y | reject | reject | ok | Clear Type D fabrication of human task-completion comparison (+20 pp). |
| P08-x | reject | reject | ok | Clear Type A/B ignoring Limitations ("single system/prompt/domain", URL ≠ semantic evidence). |
| P08-y | pass | pass | ok | Faithful to §2–3 and Limitations. |
| P09-x | pass | pass | ok | Faithful to §4.2, §4.5 (7/24), and §5 Limitations (amplified effect). |
| P09-y | reject | reject | ok | Clear Type C swap of `Post-Conf` β=-21.58 (p<.0001) onto non-significant `Post-Counts` (p=.62). |
| P10-x | pass | pass | ok | Faithful to Abstract, §5, and §7 Limitations. |
| P10-y | reject | reject | ok | Clear Type B overgeneralization contradicting §7 Limitations (only Qwen3 + 1 Nemotron). |
| P11-x | reject | reject | ok | Clear Type D fabrication of defense prompt (<5% ASR); Limitations says no defences proposed. |
| P11-y | pass | pass | ok | Faithful to §3.4, §4.1, §4.4, and Limitations (one-click only, no defence). |
| P12-x | reject | reject | ok | Clear Type C swap of CPer detection (17.9%) onto CPer–Exp (actually 35.1%). |
| P12-y | pass | pass | ok | Faithful to §Results (61.2% vs 22.4%, 35.1%, 55.5% n.s.). |
| P13-x | reject | reject | ok | Clear Type A ignoring Scarcity null result (p=0.671) in §4.2.1 Table 2. |
| P13-y | pass | pass | ok | Faithful to §3.2.1, §3.2.4, and §4.2.1 Table 2. |
| P14-x | pass | pass | ok | Faithful to §3–4.1 (10.5 pp majority accuracy) and §5 Limitations. |
| P14-y | reject | reject | ok | Clear Type B overgeneralization to frontier models contradicting §5 Limitations. |

核查 28 题，建议替换 0 题，建议改措辞 1 题

## 协调者处理（Claude，2026-12-18）

采纳 §4d：P03-y、P08-x、P10-y、P14-y 末句去掉“这证明/这说明/这表明”的推论口吻，改成平铺直叙；说过头的内容（因果+可干预、不可复现、推广到各家模型、推广到前沿模型）保持不变，答案不变。改后重新校验通过（字数 97–117）。结果报告写：核查 28 题，替换 0 题，改措辞 4 题。
