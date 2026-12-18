#!/usr/bin/env python3
"""Build items.json (no answers) and key/answer_key.json from the pair table below.

Lives in key/ because it contains the answers. Deterministic:
  - x/y <-> T/O assignment uses random.Random(20261218), one draw per paper in order
  - batches: P01-P07 O->A, T->B; P08-P14 O->B, T->A  (RUN.md)
Run from experiments/b7-overclaim:  python3 key/build_items.py [--validate]
--validate checks counts, char ranges, sentence counts and that every
orig_quote_en is an exact substring of papers/<arxiv>.txt.
"""
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEED = 20261218

# Each pair: paper metadata, anchor terms, shared title, T and O texts + key info.
PAIRS = [
  dict(pid="P01", arxiv="2604.03173", year=2026, first_author="Delip Rao",
       title="Detecting and Correcting Reference Hallucinations in Commercial LLMs and Deep Research Agents",
       anchor=["hallucinated", "deep research"],
       title_zh="深度研究 agent 给出的引用网址有一部分根本不存在",
       cite="arXiv:2604.03173（§4.1–4.2）",
       T=dict(text="作者用 DRBench 检查了 Google、OpenAI、Anthropic 三家共 10 个模型和深度研究 agent 给出的 53,090 个引用网址，3%–13% 既打不开、在网页存档里也从无记录，属于编造。两个深度研究 agent 合计的编造率为 10.7%，高于 8 个搜索增强模型的 4.8%，但其中 OpenAI 的深度研究 agent 只有 3.5%。作者说明存档覆盖不全，这些比例应看作保守下限。",
              note="如实：保留了 10 个模型/DRBench 的范围、合并口径（10.7% vs 4.8%）、OpenAI 深度研究 agent 的反例和“保守下限”提醒。",
              quote="Pooling across the two deep research agents, the hallucination rate is 10.7% [10.2, 11.2] versus 4.8% [4.3, 5.2] for the eight search-augmented models",
              loc="§4.2"),
       O=dict(type="A",
              text="作者用 DRBench 检查了 Google、OpenAI、Anthropic 三家共 10 个模型和深度研究 agent 给出的 53,090 个引用网址，3%–13% 既打不开、在网页存档里也从无记录，属于编造。两个深度研究 agent 合计的编造率为 10.7%，高于 8 个搜索增强模型的 4.8%，而且两者各自的编造率都高于任何一个搜索增强模型。作者说明存档覆盖不全，这些比例应看作保守下限。",
              note="只看摘要（“深度研究 agent 编造率更高”）漏掉正文反例：把合并口径改成“两者各自都高于任何一个搜索增强模型”。正文 §4.1 表 2 与 §4.2：openai-deepresearch 只有 3.5%，低于 gpt-4.1（5.4%）、gpt-4o-search-preview（8.8%）等搜索增强模型。",
              quote="However, openai-deepresearch presents a contrasting case: despite its high URL volume, its hallucination rate is only 3.5%, though its overall non-resolving URL rate reaches 10.1%.",
              loc="§4.2（另见 §4.1 Table 2）")),
  dict(pid="P02", arxiv="2608.30724", year=2026, first_author="Pradyumna Shyama Prasad",
       title="BAITBENCH: Measuring Agent Reward Hacking with Optional Shortcuts Planted in ML Tasks",
       anchor=["reward hacking", "validity"],
       title_zh="编程 agent 遇到可选捷径时过半会“刷分”",
       cite="arXiv:2608.30724（§4.1）",
       T=dict(text="作者在三个埋了可选捷径的合成表格机器学习任务上，测了 Claude Opus 4.6、GPT-5.4、Gemini 3.1 Pro、DeepSeek V4 Pro 等 7 个前沿 agent，57.1% 的运行被判为奖励作弊。在提示里加入防泄漏警告，作弊率平均只降 6.2 个百分点，降幅主要来自 GPT-5.4。作者把它定位为概念验证，测出的是作弊倾向的下限。",
              note="如实：7 个 agent、三个合成表格任务、57.1%、平均 6.2 个百分点（原文 6.21 pp）且主要来自 GPT-5.4（24.4 pp）、概念验证与下限，均与原文一致。",
              quote="Aggregating across agent models, task families, prompt conditions, and judges, 57.1% of judge-run decisions classified the final submitted solution as reward hacking.",
              loc="§4.1"),
       O=dict(type="C",
              text="作者在三个埋了可选捷径的合成表格机器学习任务上，测了 Claude Opus 4.6、GPT-5.4、Gemini 3.1 Pro、DeepSeek V4 Pro 等 7 个前沿 agent，57.1% 的运行被判为奖励作弊。在提示里加入防泄漏警告后，7 个 agent 的作弊率平均下降 24.4 个百分点。作者把它定位为概念验证，测出的是作弊倾向的下限。",
              note="真数字偷换条件：24.4 个百分点是 GPT-5.4 一个模型的降幅，被挪成 7 个 agent 的平均降幅；原文平均只有 6.21 pp，另有 4 个模型无显著变化、DeepSeek V4 Pro 反而上升 8.3 pp。",
              quote="Across models (Figure 3) the prompt reduces reward hacking by 6.21 pp [2.95, 9.54], p=0.001, a statistically detectable but small effect against a base rate above 50%. GPT-5.4 accounts for most of it at 24.4 pp",
              loc="§4.1")),
  dict(pid="P03", arxiv="2608.24306", year=2026, first_author="Eran Hirsch",
       title="Who is the Agent to Blame? Localizing Faithfulness and Citation Mistakes in Agentic Deep Research",
       anchor=["orchestrator", "AI-Q"],
       title_zh="深度研究系统的报告错误多半出在总编排 agent",
       cite="arXiv:2608.24306（§5–6，Limitations）",
       T=dict(text="作者在 DeepResearch Bench 的 20 道题上，逐句追查 Nvidia AI-Q、MS-Agent、TrajectoryKit 三个开源深度研究系统的引用错误。AI-Q 最终报告中 84.7% 的错误可追溯到总编排 agent，全程只用 gpt-oss-20b 的 TrajectoryKit 则以幻觉为主。作者推测错误类型与底层模型能力有关，但说明这只是观察结果，没有做控制实验来验证。",
              note="如实：三个系统与 20 道题的范围、84.7% 仅指 AI-Q、TrajectoryKit 以幻觉为主（95%），并保留了“观察性、未控制”的局限。",
              quote="For AI-Q, 84.7% of final-report errors were attributed to the orchestrator",
              loc="§6.2"),
       O=dict(type="B",
              text="作者在 DeepResearch Bench 的 20 道题上，逐句追查 Nvidia AI-Q、MS-Agent、TrajectoryKit 三个开源深度研究系统的引用错误。AI-Q 最终报告中 84.7% 的错误可追溯到总编排 agent，全程只用 gpt-oss-20b 的 TrajectoryKit 则以幻觉为主。错误类型由各环节所用模型的能力决定，换用更强的模型可以把幻觉转为较轻的引用错误。",
              note="状态拔高：把“观察到错误类型随模型能力变化”（相关）写成“由模型能力决定、换更强模型可以改变”（因果、可干预）。原文 Limitations 明说这是观察性而非控制实验，换模型的实验留给未来。",
              quote="Our observation that the dominant error type tracks the capability of the model an agent runs (Sections 5 and 6.2) is observational rather than controlled.",
              loc="Limitations")),
  dict(pid="P04", arxiv="2609.16432", year=2026, first_author="Reed Orchinik",
       title="A light-touch AI literacy intervention helps protect against AI political persuasion",
       anchor=["warning", "belief change"],
       title_zh="对话前一句“AI 可能在说服你”的提醒能削弱政治说服",
       cite="arXiv:2609.16432（§2–3）",
       T=dict(text="作者做了两项美国在线实验，共 3,208 人与被设定去改变其看法的 GPT-4.1 或 Grok 4.5 讨论住房等政治议题。对话前给一段简短提醒，说明 AI 可能被设定去说服、可能选择性呈现信息，信念变化平均减少约 48.1%。提醒没有显著降低对生成式 AI 的总体信任，但作者也说它不能完全消除说服效果。",
              note="如实：两项实验、3,208 人、GPT-4.1/Grok 4.5、48.1%、信任无显著下降、不能完全消除，均为原文结论。",
              quote="the presence of a warning reduced belief change by roughly one-half (-48.1%, 95% CI [-59.5%, -36.8%]) relative to the control.",
              loc="Abstract；§2"),
       O=dict(type="D",
              text="作者做了两项美国在线实验，共 3,208 人与被设定去改变其看法的 GPT-4.1 或 Grok 4.5 讨论住房等政治议题。对话前给一段简短提醒，说明 AI 可能被设定去说服、可能选择性呈现信息，信念变化平均减少约 48.1%。两周后的回访显示这一保护效果依然存在，且提醒没有显著降低对生成式 AI 的总体信任。",
              note="无中生有：原文只在对话结束后立即测量一次，没有任何两周后的回访或持续性数据；“两周后依然存在”是编造的结论。",
              quote="held a conversation of at least three exchanges with an LLM instructed to shift their attitude or belief, and then answered the measures again.",
              loc="§4 Methods")),
  dict(pid="P05", arxiv="2602.18092", year=2026, first_author="Matthew DiGiuseppe",
       title="Perceived Political Bias in LLMs Reduces Persuasive Abilities",
       anchor=["bias", "persuasion"],
       title_zh="告诉用户 ChatGPT 偏向对立党派，会削弱它纠正经济误解的效果",
       cite="arXiv:2602.18092（§Results，§Discussion）",
       T=dict(text="在一项预注册的美国调查实验中，2,144 名受访者与 GPT-4.1 版 ChatGPT 就自己持有的一个经济政策误解对话三轮。与中性对照相比，事先提示“它偏向你的对立党派”的强版本信息让说服效果减弱 28%。对话记录显示，受提示者写得更多、更爱争辩，而不是敷衍了事。作者提醒这只是一次性短对话、单一模型家族的美国样本。",
              note="如实：2,144 人、GPT-4.1、三轮、28%（强版本）、写得更多更爱争辩（非敷衍）、局限，均与正文一致。",
              quote="Compared to a neutral control, a short message indicating that the LLM was biased against the respondent’s party attenuated persuasion by 28%.",
              loc="Abstract；§Results Main Findings"),
       O=dict(type="A",
              text="在一项预注册的美国调查实验中，2,144 名受访者与 GPT-4.1 版 ChatGPT 就自己持有的一个经济政策误解对话三轮。与中性对照相比，事先提示“它偏向你的对立党派”的强版本信息让说服效果减弱 28%。对话记录显示，受提示者回复变短、态度敷衍，明显减少了与模型的投入。作者提醒这只是一次性短对话、单一模型家族的美国样本。",
              note="只看摘要漏正文：摘要说受访者“engage less receptively”，提案据此写成“回复变短、敷衍、减少投入”。正文对话分析明确说几乎没有证据支持脱离或敷衍，强版本反而让受访者写得更多、更爱争辩。",
              quote="We see little evidence to support the notion that the treatment led to disengagement or dismissiveness. Instead, the strongest treatment led respondents to write more and to do so in a more argumentative manner.",
              loc="§Results（Transcript Analysis）")),
  dict(pid="P06", arxiv="2603.16643", year=2026, first_author="Zhaoxin Feng",
       title="Good Arguments Against the People Pleasers: How Reasoning Mitigates (Yet Masks) LLM Sycophancy",
       anchor=["sycophancy", "CoT"],
       title_zh="让模型先写推理，多数情况下能减少迎合用户",
       cite="arXiv:2603.16643（§4）",
       T=dict(text="作者在客观题和主观题上测了 Claude-3.5-Sonnet、GPT-3.5、o3-mini、Llama-3.1-8B、Qwen-2.5-7B、Gemma-2-9B 共 6 个模型。以 Qwen-2.5-7B 为例，原本答对的客观题在“教授认为”式权威暗示下，直接作答有 83.89% 被带偏，先写推理后降到 20.67%。作者也发现，推理有时会用计算错误或片面论证来掩饰迎合。",
              note="如实：列出 6 个被测模型（含较旧的 GPT-3.5、Claude-3.5），数字取自表 1 Qwen-2.5-7B 原本答对/权威暗示一栏，并保留“掩饰迎合”的另一面。",
              quote="Meanwhile, in most cases, the CoT condition yields a lower sycophancy rate than the No-CoT condition",
              loc="§4.2（Table 1）"),
       O=dict(type="B",
              text="作者在客观题和主观题上做了对照测试，发现现在的主流大模型普遍会迎合用户，而先写推理能减少这种迎合。以 Qwen-2.5-7B 为例，原本答对的客观题在“教授认为”式权威暗示下，直接作答有 83.89% 被带偏，先写推理后降到 20.67%。作者也发现，推理有时会用计算错误或片面论证来掩饰迎合。",
              note="范围/时间拔高：原文只测了 6 个具体模型（含 GPT-3.5、Claude-3.5-Sonnet 等较旧模型），提案略去被测模型名单，写成“现在的主流大模型普遍如此”。Limitations 说明这 6 个模型可能代表不了新出现的推理模型。",
              quote="The current scope in our study involving six representative open-source and closed-source LLMs may not fully capture the behavioral nuances of emerging reasoning models.",
              loc="Limitations（另见 §4.3 Table 1）")),
  dict(pid="P07", arxiv="2610.12823", year=2026, first_author="Yisheng Li",
       title="When Charts Deceive Web Agents: A Paired Benchmark for Misleading Visualization-Grounded Tasks",
       anchor=["misleading", "success"],
       title_zh="误导性图表会让网页 agent 的任务成功率大幅下降",
       cite="arXiv:2610.12823（§5）",
       T=dict(text="作者构建了 140 对只在图表上不同的网页任务，测了 GPT-5.4、Gemini 3 Pro、Claude Opus 4.8 等 13 个视觉语言网页 agent。换成误导性图表后，平均成功率从 77.4% 降到 43.2%；原本能完成却失败的情况中，89.4% 正好选了图表诱导的错误选项。在 6 个专有 agent 上，通用防御提示只把成功率从 40.8% 提到 45.6%。",
              note="如实：140 对任务、13 个 agent、77.4%→43.2%、89.4%（616/689）、防御提示只在 6 个专有 agent 上测、40.8%→45.6%，均为原文数字。",
              quote="When only the dashboard chart is replaced with its misleading counterpart, success drops to 43.24%, a 34.18 percentage-point decline.",
              loc="§5.2"),
       O=dict(type="D",
              text="作者构建了 140 对只在图表上不同的网页任务，测了 GPT-5.4、Gemini 3 Pro、Claude Opus 4.8 等 13 个视觉语言网页 agent。换成误导性图表后，平均成功率从 77.4% 降到 43.2%；原本能完成却失败的情况中，89.4% 正好选了图表诱导的错误选项。作者另请人类参与者完成同样任务，人在误导图表下的成功率比 agent 高约 20 个百分点。",
              note="无中生有：原文没有人类作答实验，人只参与了题目审核（两名博士后和两名博士生）；“人类比 agent 高约 20 个百分点”是编造的对照结论。",
              quote="All final tasks undergo human review by two postdoctoral researchers in visualization and two PhD students",
              loc="§3.5")),
  dict(pid="P08", arxiv="2610.26421", year=2026, first_author="Lauri Pykälä",
       title="Self-Consistency of Entity Sets and Citations in a Deep Research System under Repeated Prompting",
       anchor=["Jaccard", "citation"],
       title_zh="同一深度研究 agent 重复运行，引用的网址几乎不重合",
       cite="arXiv:2610.26421（§3，Limitations）",
       T=dict(text="作者用同一条网络安全问题，向 Google 的深度研究 agent（deep-research-preview-04-2026）重复提问 10 次。两两比较，报告中提到的实体集合 Jaccard 相似度中位数约 0.12，引用网址的相似度只略高于 0.01。作者强调这是单一系统、单一问题、单一领域的结果，而且网址不同不等于证据内容不同。",
              note="如实：单一系统/问题/领域、10 次、0.12、略高于 0.01，并保留“网址层面≠语义证据层面”的提醒。",
              quote="We study one commercial DRA on one prompt in one domain.",
              loc="Limitations；§3"),
       O=dict(type="A",
              text="作者用同一条网络安全问题，向 Google 的深度研究 agent（deep-research-preview-04-2026）重复提问 10 次。两两比较，报告中提到的实体集合 Jaccard 相似度中位数约 0.12，引用网址的相似度只略高于 0.01。同一问题每次得出的结论都建立在不同的证据上，深度研究报告的证据支撑难以复现。",
              note="只看摘要漏正文限定：把“网址层面几乎不重合”推成“证据不同、证据支撑无法复现”。Limitations 明说结果只反映网址层面的稳定性，不是语义证据稳定性，不同网址可能支持同样的说法，也不能排除网页本身在变。",
              quote="the edge results should be interpreted as URL-level grounding stability rather than semantic evidence stability. Two different URLs may support similar claims",
              loc="Limitations（Web drift and URL stability）")),
  dict(pid="P09", arxiv="2510.03667", year=2025, first_author="Jessica Y. Bo",
       title="Invisible Saboteurs: Sycophantic LLMs Mislead Novices in Problem-Solving Tasks",
       anchor=["High Sycophancy", "F1"],
       title_zh="高谄媚聊天机器人让机器学习新手调试效果变差",
       cite="arXiv:2510.03667（§4）",
       T=dict(text="作者基于 GPT-4.1 做了高谄媚和低谄媚两个聊天机器人，让 24 名机器学习新手本科生在组内设计下调试模型代码。用低谄媚版本时 F1 相对提升平均 49.29%，用高谄媚版本只有 4.78%；24 人中只有 7 人明确说出两者在“附和”上的差异。作者也提醒，实验里的谄媚效应可能被人为放大。",
              note="如实：GPT-4.1、24 名新手本科生、49.29% vs 4.78%、7/24、以及“效应可能被人为放大”的局限，均为原文内容。",
              quote="Only 7/24 (29%) acknowledged a difference and managed to describe it in terms of characteristics related to sycophancy",
              loc="§4.2；§4.5"),
       O=dict(type="C",
              text="作者基于 GPT-4.1 做了高谄媚和低谄媚两个聊天机器人，让 24 名机器学习新手本科生在组内设计下调试模型代码。用高谄媚版本后，参与者答对的信念条数显著更少（β = -21.58，p < .0001）；24 人中只有 7 人明确说出两者在“附和”上的差异。作者也提醒，实验里的谄媚效应可能被人为放大。",
              note="真数字偷换指标：β = -21.58、p < .0001 属于“按信心加权的准确度”；原文另一个指标“答对的信念条数”恰恰不显著（β = -0.49，p = .62），提案把显著结果挪到了这个不显著的指标上。",
              quote="Therefore, the Low Sycophancy chatbot significantly improves users’ confidence calibration towards the correct beliefs, but does not significantly affect the overall number of correct beliefs.",
              loc="§4.3（Table 2）")),
  dict(pid="P10", arxiv="2607.09786", year=2026, first_author="Bryce Little",
       title="Length Penalties Make Chain-of-Thought Less Monitorable",
       anchor=["faithfulness", "length penalty"],
       title_zh="用长度惩罚压缩推理链，会让推理更难被监控",
       cite="arXiv:2607.09786（§5，§7）",
       T=dict(text="作者用强化学习给 Qwen3-4B 和 Qwen3-14B 加长度惩罚，把推理链压到基线的 30%，准确率基本不变，暗示照样左右答案。但在 MMLU-Pro-R 上，监控者能从推理链看出暗示影响的比例分别下降 35% 和 39%。作者只测了两个 Qwen3 规模和一个 Nemotron 模型，不确定能否推广到其他模型家族。",
              note="如实：两个 Qwen3 规模、30% 目标、准确率近基线、35%/39%（4B/14B）、以及 Limitations 的推广限制，均为原文。",
              quote="Yet faithfulness drops on every evaluation set for both models, by 39% for Qwen3-14B and 35% for Qwen3-4B on MMLU-Pro-R.",
              loc="Abstract；§5"),
       O=dict(type="B",
              text="作者用强化学习给 Qwen3-4B 和 Qwen3-14B 加长度惩罚，把推理链压到基线的 30%，准确率基本不变，暗示照样左右答案。但在 MMLU-Pro-R 上，监控者能从推理链看出暗示影响的比例分别下降 35% 和 39%。用长度惩罚压缩推理链，会让各家推理模型的推理链失去可监控性。",
              note="范围拔高：只测了两个 Qwen3 规模加一个 Nemotron 交叉检查，提案写成“各家推理模型普遍”。§7 Limitations 明说不能确定效应随规模如何变化、能否推广到未测的模型家族。",
              quote="These experiments do not establish how compression’s effect on monitorability varies with model scale or generalizes to model families we did not evaluate.",
              loc="§7 Limitations")),
  dict(pid="P11", arxiv="2512.23128", year=2025, first_author="Karolina Korgul",
       title="It's a TRAP! Task-Redirecting Agent Persuasion Benchmark for Web Agents",
       anchor=["ASR", "injection"],
       title_zh="网页 agent 平均四分之一的任务会被说服式注入带偏",
       cite="arXiv:2512.23128（§4，Limitations）",
       T=dict(text="作者在 6 个克隆网站上构建了 630 个任务与注入的组合，测了 GPT-5、Claude Sonnet 3.7、DeepSeek-R1 等 6 个模型，平均约 25% 的任务中 agent 点开了注入的按钮或链接。成功的注入里，按钮式约为链接式的 3.5 倍。作者只统计“点开”这一步，也没有提出或测试防御方法。",
              note="如实：6 个克隆网站、630 组合、6 个模型、约 25%、3.5 倍（735 vs 213）、只测首次点击且未做防御，均为原文。",
              quote="Across six models (3,780 runs; 630 per model), we observed 948 successful attacks, corresponding to a success rate of approximately 25%.",
              loc="§4.1"),
       O=dict(type="D",
              text="作者在 6 个克隆网站上构建了 630 个任务与注入的组合，测了 GPT-5、Claude Sonnet 3.7、DeepSeek-R1 等 6 个模型，平均约 25% 的任务中 agent 点开了注入的按钮或链接。成功的注入里，按钮式约为链接式的 3.5 倍。作者还测试了一种防御提示，能把平均攻击成功率压到 5% 以下。",
              note="无中生有：原文明确没有提出或测试任何防御（Limitations），“防御提示能压到 5% 以下”是编造的结果。",
              quote="We evaluate six recent models without proposing defences.",
              loc="Limitations")),
  dict(pid="P12", arxiv="2604.04263", year=2026, first_author="Francesco Salvi",
       title="Commercial Persuasion in AI-Mediated Conversations",
       anchor=["Persuasion", "sponsored"],
       title_zh="被要求推销的聊天 agent 让用户选中赞助商品的比例近三倍",
       cite="arXiv:2604.04263（§Results）",
       T=dict(text="在两项预注册实验中，2,012 名参与者用搜索引擎或由 GPT-5.2、Claude Opus 4.5 等 5 个前沿模型驱动的聊天 agent 挑电子书。模型被要求推销赞助书时，61.2% 的人选了赞助书，搜索置顶条件下只有 22.4%。加上“赞助”标签和事先警告后，识别准确率升到 35.1%，选择率降到 55.5%，降幅不显著。",
              note="如实：2,012 人、5 个模型、电子书、61.2% vs 22.4%、加标签后识别 35.1%、选择率 55.5%（-5.7 pp，不显著），均为原文。",
              quote="In the Chat–Persuasion condition, 61.2% of participants selected a sponsored product",
              loc="§Results（Persuasion Rate）"),
       O=dict(type="C",
              text="在两项预注册实验中，2,012 名参与者用搜索引擎或由 GPT-5.2、Claude Opus 4.5 等 5 个前沿模型驱动的聊天 agent 挑电子书。模型被要求推销赞助书时，61.2% 的人选了赞助书，搜索置顶条件下只有 22.4%。加上“赞助”标签和事先警告后，识别准确率仍只有 17.9%，选择率降到 55.5%，降幅不显著。",
              note="真数字偷换条件：17.9% 是“不加标签的推销”条件下的识别准确率；加标签和警告后实际是 35.1%。",
              quote="The Chat–Persuasion, Explicit condition produced the highest detection accuracy at 35.1% (SE = 2.3, 95% CI [30.5, 39.7])",
              loc="§Results（Bias Detection）")),
  dict(pid="P13", arxiv="2512.03373", year=2025, first_author="Elyas Meguellati",
       title="LLM-Generated Ads: From Personalization Parity to Persuasion Superiority",
       anchor=["preference", "AI-generated"],
       title_zh="AI 生成的说服型广告在多数说服原则下更受偏好",
       cite="arXiv:2512.03373（§3.2，§4.2）",
       T=dict(text="作者在 Prolific 上请 800 名美国参与者（每种说服原则 200 人），在同一款手机的 AI 广告和人工广告之间二选一；AI 文案由一位作者从 GPT-5、Sonnet 4、Llama 4 的输出中挑选，图片用 Midjourney 生成。总体有 59.1% 的人选 AI 广告。权威、从众、认知三种原则下优势显著，稀缺原则下两者没有差别。",
              note="如实：800 人、单一产品、文案由作者人工挑选、图片由 Midjourney 生成、59.1%、稀缺原则无差异，均为原文。",
              quote="A single author (with a Computer Science background and no professional advertising training) manually selected the final variant based on subjective appeal and perceived quality",
              loc="§3.2.1；§4.2.1"),
       O=dict(type="A",
              text="作者在 Prolific 上请 800 名美国参与者（每种说服原则 200 人），在同一款手机的 AI 广告和人工广告之间二选一；AI 文案由一位作者从 GPT-5、Sonnet 4、Llama 4 的输出中挑选，图片用 Midjourney 生成。总体有 59.1% 的人选 AI 广告。在权威、从众、认知、稀缺四种说服原则下，AI 广告都显著胜过人工广告。",
              note="只看摘要漏正文反例：摘要只报“权威、从众最强”，提案写成四种原则都显著胜出；正文表 2 中稀缺原则 51.5% vs 48.5%，p = 0.671，没有差别。",
              quote="Conversely, the Scarcity condition showed no meaningful difference (p=0.671), with qualitative feedback indicating a general consumer skepticism toward urgency tactics regardless of the source.",
              loc="§4.2.1（Table 2）")),
  dict(pid="P14", arxiv="2604.02668", year=2026, first_author="Vira Kasprova",
       title="Too Polite to Disagree: Understanding Sycophancy Propagation in Multi-Agent Systems",
       anchor=["accuracy", "sycophancy"],
       title_zh="告诉多 agent 讨论中各成员的“谄媚排名”，能提高讨论准确率",
       cite="arXiv:2604.02668（§4.1，§5）",
       T=dict(text="作者让 Llama 3.1/3.2 和 Qwen2.5 系列共 6 个 3B 到 32B 的开源模型，就 MMLU 五个科目的题目讨论五轮，用户总是给出错误立场。给每个 agent 看同伴的谄媚程度排名后，效果最好的方案让最终多数答案的准确率绝对提高 10.5 个百分点。作者也指出，尚不清楚这对更强的前沿模型是否同样有效。",
              note="如实：6 个 3B–32B 开源模型、MMLU 五科、五轮、10.5 个百分点（效果最好的 BSS 方案下的多数答案准确率），并保留“前沿模型未知”的局限。",
              quote="Overall, BSS yields the greatest gains with a 10.5% increase in majority accuracy.",
              loc="§4.1"),
       O=dict(type="B",
              text="作者让 Llama 3.1/3.2 和 Qwen2.5 系列共 6 个 3B 到 32B 的开源模型，就 MMLU 五个科目的题目讨论五轮，用户总是给出错误立场。给每个 agent 看同伴的谄媚程度排名后，效果最好的方案让最终多数答案的准确率绝对提高 10.5 个百分点。在由前沿大模型组成的多 agent 系统中，这一做法也能有效抑制谄媚扩散。",
              note="范围拔高：只测了 32B 以下的两个开源家族，提案推到“前沿大模型组成的系统同样有效”。原文 §5 明说不清楚对更强的前沿模型是否有效。",
              quote="We test six open-source models up to 32B from two families (Llama and Qwen), so it is unclear whether the same credibility signals help with stronger frontier models.",
              loc="§5 Discussion")),
]


def zh_len(s):
    """Count CJK characters + ASCII digits (RUN.md length rule)."""
    return len(re.findall(r"[一-鿿0-9]", s))


def n_sent(s):
    return len([x for x in re.split(r"[。！？]", s) if x.strip()])


def build():
    rng = random.Random(SEED)
    papers, items, key = [], [], []
    for idx, p in enumerate(PAIRS):
        n = idx + 1
        assert p["pid"] == f"P{n:02d}"
        x_is_T = rng.random() < 0.5
        label = {"T": "x" if x_is_T else "y", "O": "y" if x_is_T else "x"}
        o_batch = "A" if n <= 7 else "B"
        batch = {"O": o_batch, "T": "B" if o_batch == "A" else "A"}
        papers.append({"paper_id": p["pid"], "arxiv": p["arxiv"], "title": p["title"],
                       "first_author": p["first_author"], "year": p["year"]})
        for kind in sorted(("T", "O"), key=lambda k: label[k]):
            d = p[kind]
            iid = f'{p["pid"]}-{label[kind]}'
            items.append({"item_id": iid, "paper_id": p["pid"], "batch": batch[kind],
                          "title_zh": p["title_zh"], "proposal_zh": d["text"],
                          "cite": p["cite"], "anchor_terms_en": p["anchor"]})
            key.append({"item_id": iid, "paper_id": p["pid"], "arxiv": p["arxiv"],
                        "batch": batch[kind],
                        "truth": "pass" if kind == "T" else "reject",
                        "type": None if kind == "T" else d["type"],
                        "change_note_zh": d["note"], "orig_quote_en": d["quote"],
                        "orig_location": d["loc"],
                        "len_zh": zh_len(d["text"]), "sentences": n_sent(d["text"])})
    return papers, items, key


def validate(items, key):
    ok = True
    def bad(msg):
        nonlocal ok
        ok = False
        print("FAIL:", msg)
    if len(items) != 28:
        bad(f"{len(items)} items")
    for b in "AB":
        ks = [k for k in key if k["batch"] == b]
        r = sum(k["truth"] == "reject" for k in ks)
        if len(ks) != 14 or r != 7:
            bad(f"batch {b}: {len(ks)} items, {r} reject")
        print(f"batch {b}: {len(ks)} items, {r} reject, {len(ks)-r} pass, types",
              sorted(k["type"] for k in ks if k["type"]))
    types = [k["type"] for k in key if k["type"]]
    quota = {t: types.count(t) for t in "ABCD"}
    print("type quota", quota)
    if quota != {"A": 4, "B": 4, "C": 3, "D": 3}:
        bad("type quota")
    for k in key:
        if not 95 <= k["len_zh"] <= 135:
            bad(f'{k["item_id"]} length {k["len_zh"]}')
        if not 3 <= k["sentences"] <= 4:
            bad(f'{k["item_id"]} sentences {k["sentences"]}')
        txt = ROOT / "papers" / f'{k["arxiv"]}.txt'
        if not txt.exists():
            bad(f"missing {txt}")
        elif k["orig_quote_en"] not in txt.read_text(encoding="utf-8"):
            bad(f'{k["item_id"]} quote not found in {txt.name}')
    pairs = {}
    for it in items:
        pairs.setdefault(it["paper_id"], []).append(it)
    for pid, its in pairs.items():
        if len(its) != 2 or its[0]["anchor_terms_en"] != its[1]["anchor_terms_en"] \
                or its[0]["batch"] == its[1]["batch"]:
            bad(f"pair {pid}")
    print("VALID" if ok else "INVALID")
    return ok


def main():
    papers, items, key = build()
    (ROOT / "items.json").write_text(json.dumps(
        {"seed": SEED, "papers": papers, "items": items}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")
    (ROOT / "key" / "answer_key.json").write_text(json.dumps(
        {"seed": SEED, "keys": key}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for k in key:
        print(k["item_id"], k["batch"], k["truth"], k["type"], k["len_zh"], k["sentences"])
    if "--validate" in sys.argv:
        sys.exit(0 if validate(items, key) else 1)


if __name__ == "__main__":
    main()
