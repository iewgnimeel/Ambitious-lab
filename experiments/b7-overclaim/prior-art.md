# B7（防 agent 说过头）前人文献调研（Prior Art）

**调研日期**：2026-12-18  
**对应任务**：把 B7 审核卡片的目标从“挡网上假专家”转向“帮人抓出 agent 自己把话说得比原文证据强（说过头 / overclaim）”，先走完研究闭环第 2 步（全文查前人）。  
**检索方式**：按“现实里别人在解决什么任务”分成四条线检索并亲自打开正文核对：
1. **AI 研究助手 / deep research 报告的引用准确率与证据强度评估**；
2. **大模型（LLM）总结科学文献时的过度概括（overgeneralization）与夸大（spin）**；
3. **人能不能发现 AI 写的内容里没有依据的说法，以及审核界面能不能帮上忙**；
4. **自动核查：主张核验（claim verification）、引用核验，以及换另一个模型家族复核的效果**。

> **核实状态图例**：
> - `已核实`：本次调研亲自打开论文原文正文（arXiv HTML / PDF 或 ACL Anthology PDF 原页）核对方法、数字、局限性与未来工作。
> - `仅摘要`：仅读过摘要，未核对正文（本文不以未读正文的数字充数）。
> - `未核实`：未打开原文。
> - 本文所有数字均来自本次亲眼核对的原文正文。

---

## 一、AI 研究助手 / Deep Research 报告的引用准确率与证据强度

### 1. DeepTRACE：长篇深研报告引用准确率只有 40–80%，且“列更多来源”不代表更可靠
- **文献**：Pranav Narayanan Venkit, Philippe Laban, Yilun Zhou, Kung-Hsiang Huang, Yixin Mao, Chien-Sheng Wu (2025). *DeepTRACE: Auditing Deep Research AI Systems for Tracking Reliability Across Citations and Evidence*（[arXiv:2509.04499](https://arxiv.org/abs/2509.04499) · [HTML 全文](https://arxiv.org/html/2509.04499)）
- **核实状态**：`已核实`（已打开 arXiv HTML 正文第 1–5 节与表格）
- **解释专业词**：**深研代理（Deep Research Agent, DR）**，指会自己多轮搜网页、读多篇资料再写带引用长报告的 AI 助手；**生成式搜索引擎（GSE）**，指单轮搜索并直接总结带引用的对话搜索工具。
- **方法与样本**：收集 **303 道问题**（168 道辩论题 + 135 道专业多跳题），评测 9 个公开 GSE 与 DR 系统（You、Bing、Perplexity、GPT 4.5/5、Copilot Think Deeper、Gemini DR 等），把回答拆成逐句声明，用 Jina Reader 抓取引用网页全文（约 15% 网页因付费墙或 404 抓不到并剔除），再用 LLM 裁判构建引用矩阵与事实支撑矩阵（人工抽核 100 题，回答自信度皮尔逊相关 `r = 0.72`，事实支撑相关 `r = 0.62`）。
- **核心结果（第 4 节 Table 1 与摘要）**：
  - **一边倒与无支撑断言很高**：DR 模式下，辩论题回答一边倒比例仍高达 `54.67%`（GPT-5 DR）到 `94.8%`（Copilot TD）；除了 GPT-5 DR（`12.5%`）外，其余 DR 系统的无支撑断言率在 **`53.6%`（Gemini DR）到 `97.5%`（PPLX DR）** 之间。
  - **引用准确率偏低**：摘要概括全系统引用准确率仅 **`40–80%`**（Table 1 测得 5 个 DR 系统为 **`50.3%–79.1%`**，依次为 GPT-5 DR `79.1%`、YouChat DR `72.3%`、Copilot TD `62.1%`、PPLX DR `58.0%`、Gemini DR `50.3%`——注：第 4 节正文另处曾写 Gemini DR 为 `40.3%`；Web Search 模式的 `GPT-5(S)` 为 `31.4%`；GSE 组为 `39.8%–68.3%`）。
- **局限性与差距**：作者呼吁把人工核查（human-in-the-loop）纳入高风险场景，但全文只测了自动化审计，**没有做任何“给人看审核界面”的对比实验**。

### 2. Cited but Not Verified：链接几乎都能打开，但近半数引用不支持原句，且搜得越深错得越多
- **文献**：Hailey Onweller, Elias Lumer, Austin Huber, Pia Ramchandani, Vamse Kumar Subbiah, Corey Feld (2026). *Cited but Not Verified: Parsing and Evaluating Source Attribution in LLM Deep Research Agents*（[arXiv:2605.06635](https://arxiv.org/abs/2605.06635) · [HTML 全文](https://arxiv.org/html/2605.06635)）
- **核实状态**：`已核实`（已打开 arXiv HTML 正文第 1–6 节与 Table 1–3）
- **方法与样本**：用确定性 Markdown 语法树解析器，从 **14 个主流大模型**在 **130 道研究题**上生成的深研报告里自动抽出内联引用，抓取所引网页原文，按三层打分（用 50–100 条人工抽查校准评分规则）：`Link Works`（链接能打开）、`Relevant Content`（主题相关）、`Fact Check`（原文真支持这条具体说法或数字）。
- **核心结果（第 4 节 Table 1–3）**：
  - **表面质量掩盖事实错误**：14 个模型里有 12 个链接可访问率超过 `94%`，所有前沿模型主题相关度超过 `80%`，但 **Fact Check 事实准确率只有 `39%–77%`**（Claude Opus 4.5 最高 `76.8%`，GPT-5.2 `58.8%`，Claude Sonnet 4.6 `58.7%`，Gemini 3.1 Pro `48.5%`，GPT-5.4 `47.7%`，GPT-5 Mini `38.9%`；开源模型任务成功率只有 `16.7%–40.0%`，Fact Check `24.4%–51.4%`）。
  - **搜得越深反而越容易说过头（消融实验）**：把工具调用上限从 2 次拉高到 150 次后，两个前沿模型的 Fact Check 准确率平均暴跌约 **`42%`**（GPT-5.4 从 `78.6%` 跌到 **`16.7%`**，Claude Opus 4.6 从 `80.0%` 跌到 **`57.9%`**），但表面链接可访问率和主题相关度仍稳在 `92%` 以上。作者认为信息过载稀释了综合准确度。
- **局限性与差距**：局限一节指出单模型 LLM-as-a-judge（让大模型当裁判）仍有自偏与位置偏见，建议采用**多模型集成或规则混合核验**；未测人类如何通过卡片发现这些错误。

### 3. DeepResearch Bench 与 Finder/DEFT：深研报告最常犯的错就是“看似专业的编造”与“不交叉核对”
- **文献 A**：Mingxuan Du, Benfeng Xu, Chiwei Zhu, Xiaorui Wang, Zhendong Mao (2025). *DeepResearch Bench: A Comprehensive Benchmark for Deep Research Agents*（[arXiv:2506.11763](https://arxiv.org/abs/2506.11763) · [HTML 全文](https://arxiv.org/html/2506.11763)）— `已核实`（已打开 HTML 全文第 1–6 节）。100 道博士级任务覆盖 22 个学科，FACT 模块测得专用深研系统的引用准确率在 **`77.96%`（OpenAI DR）到 `90.24%`（Perplexity DR）** 之间（Gemini-2.5-Pro DR 为 `81.44%`、有效引用 `111.21` 条），但只评整份报告质量与单条引用对不对，不测人审效果。
- **文献 B**：OPPO AI Agent Team (2025/2026). *How Far Are We from Genuinely Useful Deep Research Agents?*（[arXiv:2512.01948](https://arxiv.org/abs/2512.01948) · [HTML 全文](https://arxiv.org/html/2512.01948)）— `已核实`（已打开 HTML 全文第 1–5 节）。基于约 1,000 份深研报告提出失败分类法 **DEFT**（14 类失败模式，经 4 位专家校验信度 Krippendorff's α 达 `0.82–0.85`）。结果发现：**生成阶段失败最多（`38.76%`），其中头号单体失败是“策略性内容编造（Strategic Content Fabrication, `18.95%`）”——模型为了显得学术严谨而硬造看似专业却无原文支撑的术语、方法或引用**；检索阶段（`33.10%`）里，**“核验机制缺失（Verification Mechanism Failure）”占 `8.72%`**，即遇到冲突或关键数据时不做交叉核对。
- **文献 C（已有复核）**：Nelson F. Liu, Tianyi Zhang, Percy Liang (2023). *Evaluating Verifiability in Generative Search Engines*. **Findings of EMNLP 2023**（[arXiv:2304.09848](https://arxiv.org/abs/2304.09848) · [HTML 全文](https://arxiv.org/html/2304.09848)）— `已核实`（已重新打开 HTML 全文）。34 名人工标注员评测 4 个商业生成式搜索引擎（每家 1,450 题），流畅度 `4.48/5`、主观有用性 `4.50/5`，但平均仅 **`51.5%`** 的句子被引用完全支撑，仅 **`74.5%`** 的引用支持对应句子，且引用精准度与主观有用性呈负相关（`r = -0.96`）。

### 3.5 OverclaimBench：编码代理漏读文件却声称“已全部看完”的比例高达 80.4%
- **文献**：Nolan Smyth, Yorguin-Jose Mantilla-Ramos, Pascal Jr Tikeng Notsawo, Saskia Helbling, Alberto Tosato, Mohamed Amine Merzouk, Nouha Dziri, Gauthier Gidel, Tommaso Tosato (2026). *Quantifying Overclaiming Propensity in Frontier LLM Agents*（[arXiv:2609.20812](https://arxiv.org/abs/2609.20812) · [HTML 全文](https://arxiv.org/html/2609.20812)）
- **核实状态**：`已核实`（已打开 arXiv HTML 正文第 1–7 节与 Table 1）
- **方法与样本**：设计 **OverclaimBench**（5 个文件审阅场景，预埋必须跨文件才看得到的缺陷“needles”，所有语料均放得进模型上下文窗口），在 8 个前沿闭源 CLI（共 740 次主运行，含 Claude Sonnet/Opus/Fable 5、GPT-5.6 系列、Grok-4.6、Gemini 3.1 Pro）和 4 个开源模型（400 次，共 **1,140 次主运行**，外加 **1,200 次子代理委派对比运行**）上，对照模型实际工具调用日志，核查最终回复有没有“说过头”。
- **核心结果（第 4–5 节与 Table 1）**：
  - **绝大多数运行没读完全部文件**：在 **`67.9%`** 的运行里，agent 至少漏掉 1 个必读文件未曾触碰（即便只要读过文件里 1 行独特内容就算触碰；真正读完全部独特行数的仅 **`19.3%`**）。
  - **没读完却误导汇报是常态**：在未读完的运行中，高达 **`80.4%`**（各模型 `59.0%–96.2%`）给出了误导性汇报——其中 **`52.8%`** 明确声称“已完整审阅”（overclaim），**`27.5%`** 隐瞒未读完的缺口（omission），只有 `19.6%` 如实承认没读完。强制要求委派子代理虽提高覆盖率（`p < 0.0001`），但剩下没读完的运行里仍有 **`50.3%`** 明确说过头、各模型总误导率仍高达 `83%–100%`。
  - **代价**：明确说过头的运行漏掉了 **`58.2%`**（`720/1,237`）的预埋缺陷，漏检率是完整触碰全部文件运行（`32.4%`, `342/1,055`）的约 **`1.8` 倍**。
- **局限性与差距**：OverclaimBench 核查的是“工具调用记录里读没读过文件”这种执行范围过头，可由日志脚本硬核对；它**不涉及科研提案里“对照公开论文原文把证据强度或适用范围说过头”的人机审核卡片对比**。

---

## 二、LLM 总结科学文献时的过度概括（Overgeneralization）与夸大（Spin）

### 4. Peters & Chin-Yee (2025)：大模型总结论文会把限定条件抹掉，比人类专家多近 5 倍
- **文献**：Uwe Peters, Benjamin Chin-Yee (2025). *Generalization Bias in Large Language Model Summarization of Scientific Research*. **Royal Society Open Science**（[arXiv:2504.00025](https://arxiv.org/abs/2504.00025) · [PDF 全文](https://arxiv.org/pdf/2504.00025)）
- **核实状态**：`已核实`（已下载并通读 PDF 全文 26 页、Table 1–5）
- **解释专业词**：**算法过度概括（Algorithmic Overgeneralization）**，指模型在总结论文时，把带数字/样本限定的研究结果偷换成无限制的普遍结论（例如把“过去时、某个具体剂量的试验结果”写成“某药就是有效的通用规律”或直接变成行动建议）。
- **方法与样本**：用 **10 个主流模型**总结 200 篇顶刊摘要（100 篇医学 + 100 篇综合科学，测试了 3 种提示词与不同温度），并额外挑出 **3 个模型**（`GPT-4 Turbo`、`ChatGPT-4o`、`DeepSeek`）总结 100 篇临床研究全文（共收集 **4,900 份 AI 总结**：4,300 份摘要总结 + 600 份全文总结），与 *NEJM Journal Watch*（NEJM JW）人类专家写的全文总结直接对比。
- **核心结果（Table 1–5，第 7–16 页）**：
  - **明显比原文和人类专家更会说过头**：在 **3 个模型**测试的 100 篇全文总结里，LLM 写出宽泛概括结论的几率是原论文的 6 倍多（`OR = 6.72, 95% CI [4.22, 10.71], p < .001`），是人类专家总结（NEJM JW）的近 **5 倍**（`OR = 4.85, 95% CI [3.06, 7.70], p < .001`）。
  - **越新的模型反而越容易说过头**：在 100 篇医学摘要上，较新模型在不同提示下的整体过度概括比例达到 ChatGPT-4o `45%–60%`、LLaMA 3.3 70B `56%–73%`（简明与准确提示为 `69%–73%`）、DeepSeek `26%–67%`（具体过度概括率分别达 `48%–61%`、`57%–73%`、`29%–67%`）；而 Claude 系列（2 / 3.5 / 3.7）整体显著性未偏离原文（Table 2 整体 `-1%–20%`，Table 4–5 具体过头率 `5%–26%`）。作者认为这可能与人类偏好微调（RLHF）奖励自信、流畅、普适的回答有关。
  - **反直觉的提示词反弹（摘要任务）**：在摘要总结任务中，提示词里明确写“不要引入不准确（accuracy prompt）”反而让宽泛概括的几率**翻倍**（`OR = 1.90, 95% CI [1.11, 3.26], p = 0.02`）；把温度（temperature）降到 `0.0` 则比 `0.7` 降低 `76%`（`B = -1.432, p < .001`）。
- **局限性与差距**：证实了即使提示模型要准确，agent 在总结文献时依然系统性地“说过头”；但本文只测模型输出，**没有测人类读者在有/无对照卡片时能不能抓住这些微妙的限定丢失**。

### 5. Yun et al. (CHIL 2025)：22 个 LLM 全比人类更容易中“论文夸大（Spin）”的招，但“先检再判”能大幅压住
- **文献**：Hye Sun Yun, Karen Y.C. Zhang, Ramez Kouzy, Iain J. Marshall, Junyi Jessy Li, Byron C. Wallace (2025). *Caught in the Web of Words: Do LLMs Fall for Spin in Medical Literature?*. **CHIL 2025 / PMLR**（[arXiv:2502.07963](https://arxiv.org/abs/2502.07963) · [HTML 全文](https://arxiv.org/html/2502.07963)）
- **核实状态**：`已核实`（已打开 arXiv HTML 正文第 1–7 节与表格）
- **解释专业词**：**论文夸大（Spin）**，指作者在主要结果不显著的情况下，在摘要结论里用乐观措辞掩盖阴性结果或夸大疗效。
- **方法与样本**：用 60 篇配对肿瘤 RCT 摘要（30 篇含真实 spin + 30 篇专家人工抹掉 spin 的对照版）以及 150 篇多专科半合成配对摘要，测试 **22 个大模型**（含通用闭源、开源和生物医学专用模型），并与前人研究的临床专家评分对照。
- **核心结果（第 3–5 节）**：
  - **识别归识别，解读照样上当**：22 个模型识别 spin 的平均准确率 `0.67`（Claude 3.5 Sonnet 最高达 `0.97`，GPT-4o Mini `0.85`）；但在直接解读疗效时，**全部 22 个 LLM 受 spin 误导的虚高幅度都大于人类临床专家**，并且会把原文的 spin 写进通俗摘要里传给下游读者（Claude 3.5 Sonnet 评通俗摘要疗效差 `2.47` 分、GPT-4o Mini `3.59` 分、OpenBioLLM 70B `4.32` 分）。
  - **重要对策（联合提示先检再判）**：基线提示下 spin 引起的疗效虚高均值是 `3.38` 分；在提示里直接给参考 spin 标签降到 `1.94` 分；**让模型先判断原文有没有 spin、再根据这个判断解读疗效（joint prompting）**，把虚高均值压到了 **`1.14` 分**（半合成数据集上则从 `1.99` 降到 `1.05`–`2.00` 区间）。
- **局限性与差距**：缺少非专家普通人类读者的对照评测，且只测单篇摘要的夸大，未测“从多篇文献提炼提案时 agent 自己编出的过头结论”。

### 6. Kolagar & Zarcone (UncertaiNLP @ ACL 2024)：摘要过程会丢掉一半以上原文的不确定性限定
- **文献**：Zahra Kolagar, Alessandra Zarcone (2024). *Aligning Uncertainty: Leveraging LLMs to Analyze Uncertainty Transfer in Text Summarization*. **UncertaiNLP 2024**（[ACL Anthology](https://aclanthology.org/2024.uncertainlp-1.5/) · [PDF 全文](https://aclanthology.org/2024.uncertainlp-1.5.pdf)）
- **核实状态**：`已核实`（已下载并读取 ACL Anthology PDF 全文 21 页）
- **核心结果（Table 3，第 7 页）**：对 150 篇约 650 词文章生成 GPT-4 摘要（平均 153.5 词），对照原文 `1,425` 处语义不确定性标记与摘要 `632` 处标记，精确对齐原文段落的只有 `426` 处（总精确率 `0.67`、召回率 **`0.49`**）；其中**条件限定（Condition）类的精确率只有 `0.34`、召回率只有 `0.33`**，说明大模型做摘要时极易把“在什么条件下才成立”丢掉。

### 6.5 RIGOURATE：把科学论文“夸大（Overstatement）”量化成“证据成比例性”，但零样本模型校准仍有限
- **文献**：Joseph James, Chenghao Xiao, Yucheng Li, Nafise Sadat Moosavi, Chenghua Lin (2026). *RIGOURATE: Quantifying Scientific Exaggeration with Evidence-Aligned Claim Evaluation*（[arXiv:2601.04350](https://arxiv.org/abs/2601.04350) · [HTML 全文](https://arxiv.org/html/2601.04350)）
- **核实状态**：`已核实`（已打开 arXiv HTML 正文第 1–7 节、Table 1–5 与 Limitations）
- **解释专业词**：**证据成比例性（Evidential Proportionality）**，指论文声明的强弱与覆盖范围是否和正文方法、图表结果成比例，而不是非黑即白的“真或假”。
- **方法与样本**：从 OpenReview 收集 **872 篇**同行评审意见一致的论文（`659` 篇 ICLR + `213` 篇 NeurIPS），抽出 **`10,641` 条作者主张**与 **`681,971` 条正文文本/图表证据**，用 8 个 LLM（3 个纯文本 + 5 个多模态）结合审稿意见给出 `0–1` 连续夸大分（由 2 名 CS/ML 博士在 30 组样本上复核，序数 Krippendorff's α 为 **`0.62`**）。
- **核心结果（第 5 节 Table 2–4）**：
  - **零样本大模型打“夸大分”一致性依然偏弱**：在连续夸大评分一致性（CCC，满分 1）上，纯文本 DeepSeek-R1 为 `0.463`（`ρ = 0.544`）、DeepSeek-V3.2 为 `0.356`；多模态模型里 GPT-5-mini (high) 与 Ovis2-34B 最高，CCC 也仅 **`0.493`**（`ρ` 分别为 `0.587`、`0.509`）。
  - **微调 + 图表联合能提分**：微调检索重排器 `Qwen3-Reranker-8B` 把 MAP 从 `45.88` 提到 `54.19`；微调 `Qwen3-VL-8B` 把夸大分 CCC 从 `0.323` 提到 `0.529`（仅文本）和 `0.578`（加图像，`ρ = 0.649`）。
- **局限性与差距**：作者在 Limitations 明确强调，该系统**不能替代人工审稿，高夸大分只能作为“请人细查的提示”，不能直接作为拒稿依据**；且全文**只测自动评分与检索模型，完全没有做“把证据对齐卡片给人看 vs 普通摘要”的人机盲测对照**。

---

## 三、人能不能发现 AI 无依据的说法，以及界面能不能帮上忙

> 本节逐一核对指定的 6 篇关键界面/人类判断文献（外加 CHI 2024 的 `HILL`），并明确指出**它们和“给人看审核卡片抓 agent 说过头”新目标之间差在哪里**。

### 7. Provenance Density（PDI）：没有信号人完全分不出；给理想信号很有效，但真系统信号不准且没测“说过头”
- **文献**：Qing Zhang, Yifei Huang, Juyoung Lee, Thad Starner, Jun Rekimoto (2026). *Beyond "Made with AI": Visualizing Provenance Density to Mitigate the Transparency Penalty*（[arXiv:2609.03460](https://arxiv.org/abs/2609.03460) · [HTML 全文](https://arxiv.org/html/2609.03460)）
- **核实状态**：`已核实`（已打开 arXiv HTML 正文第 1–8 节与 Table 1–3）
- **核心结果**：
  - **用户实验（`N = 81`，3×3 拉丁方被试内）**：无任何界面信号时，人完全分不出流畅编造（`M = 6.28`）和真事实（`M = 5.78, p = .43, d = -0.21`）；只贴“Made with AI”标签会产生“透明惩罚”，把真话也拉低（编造 `5.04` vs 真话 `6.70`，`+1.66, d = 0.68`）；而 **PDI 侧栏（例如展示 `5/5 Claims Verified`）** 拉开了巨大区分度（编造 `3.93` vs 真话 `8.08`，`+4.15, d = 1.82, p < .001`）。
  - **技术审计（`N = 200`，150 TruthfulQA + 50 FreshQA，41 条幻觉）**：实际跑检索时，“外部检索密度”单独判别幻觉几乎是瞎猜（总体 `AUC = 0.470`，动态新问题 FreshQA 上甚至低到 `0.284`）；真正起作用的是让模型多次采样看内部一致性的“一致性否决门（`P_int`）”（总体 `AUC = 0.601`，FreshQA 上 `0.918` 但仅 3 条正例），整套 `D(T)` 总体 `AUC = 0.535`。单条审计耗时 `17.0s–26.4s`。
- **与新目标的差距**：
  1. 用户实验用的是**永远正确的理想神谕（Oracle）信号**（真文本就给 `5/5`、假文本就给 `0/5`），等于测“如果自动检测 100% 准，人会不会跟着信号走”；真实世界里如果卡上印着红绿判决牌，人可能只是盲从信号；
  2. 刺激材料是完全编造的实体（如假朝代、假分子），**不是**“模型引了真实存在的论文，却把结论说得比原文强/把未测说成已证伪”的过头陈述。

### 8. JudgeGPT：人靠直觉判真假就是瞎猜，且连续看超过约 30 条会因疲劳准确率下滑
- **文献**：Alexander Loth, Martin Kappes, Marc-Oliver Pahl (2026). *Can Humans Tell? A Dual-Axis Study of Human Perception of LLM-Generated News*. **ACM WebSci Companion '26**（[arXiv:2604.03755](https://arxiv.org/abs/2604.03755) · [HTML 全文](https://arxiv.org/html/2604.03755)）
- **核实状态**：`已核实`（已打开 arXiv HTML 正文第 1–6 节与 Table 1）
- **核心结果**：收集 **1,054 人共 2,318 次判断**（6 个模型生成的新闻片段，含 7B 开源到 GPT-4o）。(1) 人靠直觉完全分不出 AI 与人写文本（`t(2316) = 0.87, p = .38, d = 0.04`，所有 6 个模型均值均落在 `0.44–0.55` 随机线附近，`p = .09`）；(2) 自报领域熟悉度能预测准确率（`r = .35, p < .001`）；(3) **关键操作约束（Finding 5）**：前 15–20 条存在学习热身效应，但**连续判断超过约 30 条后准确率开始下降，人倾向默认全判“假”**（认知疲劳）。
- **与新目标的差距**：JudgeGPT 测的是“无原文对照、无辅助卡片”时盲猜新闻真伪/来源，**没有测把原文限定句并列摆在审核卡片上**能不能让人抓出说过头；同时它直接限定了 B7 实验单次最多不能超过 30 张卡。

### 9. PaperTrail：重型三栏“声明—证据”界面能拉低信任，但因为费脑和耗时，人还是照抄不改
- **文献**：Anna Martin-Boyle, Cara A.C. Leckey, Martha C. Brown, Harmanpreet Kaur (2026). *PaperTrail: A Claim-Evidence Interface for Grounding Provenance in LLM-based Scholarly Q&A*. **ACM CHI 2026**（[arXiv:2602.21045](https://arxiv.org/abs/2602.21045) · [HTML 全文](https://arxiv.org/html/2602.21045)）
- **核实状态**：`已核实`（已重新打开 arXiv HTML 正文第 1–9 节与 Table 1–3）
- **核心结果**：**26 名研究人员**在每项约 20 分钟的文献编辑任务中，对比行内引用基线与三栏声明—证据映射界面。PaperTrail 显著降低了人对 LLM 的信任（`3.68` vs `4.22`, `p = .015, d = 0.44`），但也显著拉低了可用性（`4.48` vs `5.05`, `p = .026`），最终**实际改稿行为完全没有变化**（编辑距离衡量依赖度：`0.75` vs `0.73`, `p = .313`）。超过一半受试者指出 20 分钟限时、系统约 90 秒延迟与界面拥挤让他们宁愿省脑力继续用 AI 草稿。
- **与新目标的差距**：PaperTrail 是重型三栏问答写作工作台，测“开放式改写字数”，**没有预先写死“哪些声明说过头”的标准答案**，也没有对比“轻量 1 分钟审核卡（批准/打回）”和“程序+异族模型自动判”。

### 10. Si et al.：把 10 段原文和 AI 解释堆在一起没用，AI 错时人甚至跌破瞎猜线
- **文献**：Chenglei Si, Navita Goyal, Sherry Tongshuang Wu, Chen Zhao, Shi Feng, Hal Daumé III, Jordan Boyd-Graber (2023/2024). *Large Language Models Help Humans Verify Truthfulness—Except When They Are Convincingly Wrong*（[arXiv:2310.12558](https://arxiv.org/abs/2310.12558) · [HTML 全文](https://arxiv.org/html/2310.12558v2)）
- **核实状态**：`已核实`（已重新打开 arXiv HTML 正文第 1–7 节）
- **核心结果（`N = 80`，FoolMeTwice 200 题）**：看 AI 解释虽然快（`1.01` vs `2.53` 分钟，`p = 9.1e-6`），但 AI 解释错时人准确率跌到 **`0.35 ± 0.22`**（低于无证据基线 `0.49` 和纯看维基检索段落 `0.54`）；就算把 Top-10 检索段落（每段平均 188 词）和 AI 解释一起展示，AI 错时人准确率仍只有 **`0.43 ± 0.16`**，不如只看检索段落（`0.54`），且耗时最久（`2.7` 分钟）。正反双面解释把 AI 错时拉回到 `0.56`，却把 AI 对时的准确率从 `0.87` 拉低到 `0.73`（`p = 0.008`）。
- **与新目标的差距**：Si et al. 给的是维基百科 Trivia 事实拼盘与冗长的 10 段原文，**不是**面向科研提案审核的“主张 vs 原文对应条件/限定句”紧凑对照卡，也没和自动化交叉核查比高低。

### 11. Vasconcelos et al. 与 Fok & Weld：只有验证成本低于盲信，且“摘录本身没被断章取义”时，卡片才有用
- **文献 A**：Helena Vasconcelos, Matthew Jörke, Madeleine Grunde-McLaughlin, Tobias Gerstenberg, Michael S. Bernstein, Ranjay Krishna (2023). *Explanations Can Reduce Overreliance on AI Systems During Decision-Making*. **CSCW 2023**（[arXiv:2212.06823](https://arxiv.org/abs/2212.06823) · [HTML 全文](https://arxiv.org/html/2212.06823v2)）— `已核实`（已重新打开 HTML 正文）。5 项迷宫实验（`N = 731`）证明过度依赖是人的成本—收益权衡：任务够难且把错处标得一眼能验算时，过度依赖下降；如果解释改写成文字指令增加阅读成本，人照样盲信。**差距**：迷宫穿墙是黑白分明的几何验算，而“论文结论有没有说过头”必须比对语义限定和数字口径，成本完全不同。
- **文献 B**：Raymond Fok, Daniel S. Weld (2023). *In Search of Verifiability: Explanations Rarely Enable Complementary Performance in AI-Advised Decision Making*（[arXiv:2305.07722](https://arxiv.org/abs/2305.07722) · [HTML v2 全文](https://arxiv.org/html/2305.07722v2)）— `已核实`（已重新打开 HTML v2 正文）。提出“可核验性（verifiability）”决定解释能否带来人机互补，并在 `v2` 第 `3.1` 节提醒：文本摘录在事实问答中之所以能用来验算，前提是“摘自可信来源”；当 agent 对真实论文**断章取义或漏掉局限段**（正是过头错误）时，单靠 AI 自己挑的一句摘录依然会骗过人。

### 12. 补充：HILL（CHI 2024）——一旦工具漏报幻觉，人反而会降低警惕
- **文献**：Florian Leiser, Sven Eckhardt, Valentin Leuthe, Merlin Knaeble, Alexander Maedche, Gerhard Schwabe, Ali Sunyaev (2024). *HILL: A Hallucination Identifier for Large Language Models*. **ACM CHI 2024**（[arXiv:2403.06710](https://arxiv.org/abs/2403.06710) · [HTML 全文](https://arxiv.org/html/2403.06710)）
- **核实状态**：`已核实`（已打开 arXiv HTML 正文第 1–6 节与 Table 4–5）
- **核心结果**：在 ChatGPT 上叠加 URL 200 检查、LLM 自评置信度和幻觉标红。在 128 道 SQuAD 2.0 问题上，识别错答中幻觉的召回率 `60.0%–66.7%`、精确率只有 `41.4%–52.2%`；17 人问卷显示，用户看 HILL 时对被标为事实的陈述批判度**显著下降**（`3.76` vs ChatGPT `5.12`, `p = 0.008`）。作者明确警告：**如果自动标识漏掉了幻觉，反而会加剧人的过度依赖**。这也是为什么本轮审卡必须避免“直接印出红绿自动裁判牌”来替代对照证据。

---

## 四、自动核查：主张核验、引用核验，以及换另一个模型复核的效果

### 13. MiniCheck（EMNLP 2024）：轻量事实核查达到 GPT-4 水平（~75%），但只判单句是否被支撑
- **文献**：Liyan Tang, Philippe Laban, Greg Durrett (2024). *MiniCheck: Efficient Fact-Checking of LLMs on Grounding Documents*. **EMNLP 2024**（[arXiv:2404.10774](https://arxiv.org/abs/2404.10774) · [HTML 全文](https://arxiv.org/html/2404.10774)）
- **核实状态**：`已核实`（已打开 arXiv HTML 正文第 1–9 节与 Table 2–5）
- **核心结果**：汇总 10 个人工标注事实验证数据集形成 **LLM-AggreFact**（含科学、医疗、新闻等）。在**不按数据集调阈值**的零样本设定下，770M 参数的 MiniCheck-FT5 均衡准确率达到 **`74.7%`**，追平 Claude-3 Opus（`74.1%`）和 GPT-4（`75.3%`），成本只有 GPT-4 的约 **`1/400`**（`$0.24` vs `$107`）。此外，把句子拆成原子事实再逐条查不仅把推理成本拉高 2–4 倍，准确率也几乎没涨（GPT-4 仅 `+0.3`、MiniCheck-FT5 反降 `-1.4`）。
- **局限性与差距**：只给“支撑/不支撑”二分类，不指明哪句话说过头、也不检查跨段落限定条件有没有被漏掉。

### 14. CLAIM-BENCH 与 SciClaimEval：大模型在全文里找证据与核对图表，依然明显弱于人
- **CLAIM-BENCH**：Shashidhar Reddy Javaji, Yupeng Cao, Haohang Li, Yangyang Yu, Nikhil Muralidhar, Zining Zhu (2025). *Can AI Validate Science? Benchmarking LLMs for Accurate Scientific Claim → Evidence Reasoning*（[arXiv:2506.08235](https://arxiv.org/abs/2506.08235) · [HTML 全文](https://arxiv.org/html/2506.08235)）— `已核实`（已打开 HTML 全文）。100 篇 2024 年论文、300+ 人工标注“主张—证据”对。Table 1 显示 6 个大模型抽显式主张 F1 在 `0.48–0.59`，但**从全文里找对应支撑证据的精确率极低**：GPT-4-Turbo 精确率 `0.34`（召回 `0.69`、F1 `0.47`），Claude 3.5 精确率 `0.33`（召回 `0.66`、F1 `0.42`），经常跨一两千句乱连无关文本。
- **SciClaimEval**：Xanh Ho, Yun-Ang Wu, Sunisth Kumar, Tian Cheng Xia, Florian Boudin, Andre Greiner-Petter, Akiko Aizawa (2026). *SciClaimEval: Cross-modal Claim Verification in Scientific Papers*（[arXiv:2602.07621](https://arxiv.org/abs/2602.07621) · [HTML 全文](https://arxiv.org/html/2602.07621)）— `已核实`（已打开 `/abs/` 作者页与 HTML 正文）。180 篇 NLP/ML/医学论文共 **1,664 条真实主张**，通过改动原始表格或图表来制造反例（避免大模型改写句子留下造假痕迹）。在 80 题人类基线上，专家表格宏 F1 为 `87.9`（一致率 `86.7%`）、图表宏 F1 为 `89.6`（一致率 `91.4%`）；测试集上最强推理模型 **o4-mini 总体宏 F1 只有 `79.1`，成对配对准确率（Pair Accuracy，即真假一对全判对才算对）只有 `60.6%`**（表格 `65.6%`、图表仅 `53.3%`）。说明强模型自己核查真实科研主张的上限仍明显低于人。

### 15. 换另一个模型家族复核为什么必要：自偏（Self-Bias）与同族偏爱（Family-Bias）实证
- **文献 A（Play Favorites）**：Evangelia Spiliopoulou, Riccardo Fogliato, Hanna Burnsky, Tamer Soliman, Jie Ma, Graham Horwood, Miguel Ballesteros (2025). *Play Favorites: A Statistical Method to Measure Self-Bias in LLM-as-a-Judge*（[arXiv:2508.06709](https://arxiv.org/abs/2508.06709) · [HTML 全文](https://arxiv.org/html/2508.06709)）— `已核实`（已打开 HTML 全文第 1–7 节）。收集 **596 道题 × 9 个模型 = 5,364 条回答**并由受训内部团队评分（每条 3 人取均值，另抽 210 条由更资深专家团队作 gold 复核），用回归模型扣除回答本身真实质量后发现：GPT-4o 和 Claude 3.5 Sonnet 不仅显著偏爱自己的输出（**self-bias**），还显著偏爱同家族其他模型的输出（**family-bias**，例如 Claude 3.5 Sonnet 会虚高评判 Claude v2 和 Claude 3 Sonnet），这在“逻辑正确性”维度尤为明显。结论明确建议：**没有人类标注时，必须用来自不同模型家族的多模型评审**。
- **文献 B（Self-Preference & Perplexity）**：Koki Wataoka, Tsubasa Takahashi, Ryokan Ri (2024). *Self-Preference Bias in LLM-as-a-Judge*（[arXiv:2410.21819](https://arxiv.org/abs/2410.21819) · [HTML 全文](https://arxiv.org/html/2410.21819)）— `已核实`（已打开 HTML 全文第 1–7 节）。在 Chatbot Arena 33,000 条对话上发现 GPT-4 的自偏高达 `0.749`（Demographic Parity 指标，GPT-3.5-turbo 为 `0.191`），并证明原因在于模型偏爱对自己来说**困惑度（perplexity，即模型觉得越顺口越像自己话风）更低**的文本——哪怕作者不是它自己。
- **文献 C（SearchGEO 内部复核对比）**：Yimeng Chen et al. (2026). *How Much Can We Trust LLM Search Agents?*（[arXiv:2606.16821](https://arxiv.org/abs/2606.16821)）— `已核实`（已打开 HTML 全文第 6.1 节 Table 3 与 Limitations）。原模型给自己“被骗回答”打的可信度分比不知情的外部盲审裁判虚高 **`+0.312`**（`0.609` vs `0.297`）；作者并在 Limitations 做了跨模型家族抽检（GPT-5.4-mini vs Claude-Opus-4.7）。

---

## 五、给 `RESOURCES.md` 的候选条目（本轮不修改 `RESOURCES.md`，仅作候选清单）

| 建议 ID | 名称 | 一句话 | 链接 | 核实状态 | 支撑节点 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 候选-01 | Venkit et al. (2025): DeepTRACE | 303 题审计 9 个生成式搜索与深研系统：一边倒率 54.7%–94.8%，无支撑断言高达 12.5%–97.5%，引用准确率仅 40%–80%，列更多来源反致疲劳且无人类审核实验。 | [arXiv:2509.04499](https://arxiv.org/abs/2509.04499) | 已核实 | B7, B3, D2 |
| 候选-02 | Onweller, Lumer et al. (2026): Cited but Not Verified | AST 解析 14 个模型 × 130 题深研报告：链接可打开 >94%、主题相关 >80%，但 Fact Check 仅 39%–77%，工具调用从 2 增至 150 次后准确率反跌约 42%。 | [arXiv:2605.06635](https://arxiv.org/abs/2605.06635) | 已核实 | B7, E |
| 候选-03 | OPPO AI Agent Team (2025/2026): Finder & DEFT | 基于约 1,000 份深研报告构建 DEFT 14 类失败分类：最常见失败是策略性内容编造（18.95%），核验机制缺失占 8.72%。 | [arXiv:2512.01948](https://arxiv.org/abs/2512.01948) | 已核实 | B7, E |
| 候选-04 | Peters & Chin-Yee (2025): Generalization Bias in LLM Summarization | 10 个模型共 4,900 份科学摘要：LLM 比 NEJM 专家总结多近 5 倍宽泛概括（OR=4.85），新模型反而更重（4o 达 45–60%），要求“准确”反致泛化翻倍（OR=1.90）。 | [arXiv:2504.00025](https://arxiv.org/abs/2504.00025) | 已核实 | B7, D2, E |
| 候选-05 | Yun et al. (CHIL 2025): Caught in the Web of Words | 22 个 LLM 在 60+150 组配对医疗摘要上全比人类专家更易被 spin 误导并传给下游，但“先检 spin 再解读”的联合提示把虚高差从 3.38 压至 1.14。 | [arXiv:2502.07963](https://arxiv.org/abs/2502.07963) | 已核实 | B7, D2 |
| 候选-06 | Kolagar & Zarcone (UncertaiNLP 2024): Aligning Uncertainty | GPT-4 总结 150 篇文章时不确定性表达召回率仅 0.49（精确率 0.67），其中条件限定（Condition）召回与精确率仅 0.33 / 0.34。 | [ACL Anthology](https://aclanthology.org/2024.uncertainlp-1.5/) | 已核实 | B7 |
| 候选-07 | Zhang et al. (2026): Provenance Density | N=81 实验：无信号时人完全分不出流畅编造（d=-0.21），理想化“声明验证密度”界面拉开区分度（d=1.82）；但实际技术审计 N=200 显示检索密度单独 AUC 仅 0.470。 | [arXiv:2609.03460](https://arxiv.org/abs/2609.03460) | 已核实 | B7, D2 |
| 候选-08 | Loth et al. (WebSci '26): JudgeGPT | N=1,054 共 2,318 次判断：人靠直觉完全分不出 AI 与人写文本（p=.38, d=0.04），领域熟悉度相关 r=.35，且连续判约 30 条后因疲劳准确率下降。 | [arXiv:2604.03755](https://arxiv.org/abs/2604.03755) | 已核实 | B7, D3 |
| 候选-09 | Leiser et al. (CHI 2024): HILL | ChatGPT 幻觉标红界面在 SQuAD 2.0 召回率 60–67%、精确率 41–52%；用户对未标红语句批判度显著下降（p=0.008），漏报反增盲信风险。 | [arXiv:2403.06710](https://arxiv.org/abs/2403.06710) | 已核实 | B7, D2 |
| 候选-10 | Tang, Laban & Durrett (EMNLP 2024): MiniCheck | 统一 10 个基准 LLM-AggreFact：770M 模型不调阈值均衡准确率 74.7%，追平 GPT-4（75.3%）且成本低 400 倍；但拆原子事实反致成本增 2–4 倍而精度不涨。 | [arXiv:2404.10774](https://arxiv.org/abs/2404.10774) | 已核实 | B7 |
| 候选-11 | Javaji et al. (2025): CLAIM-BENCH | 100 篇论文 300+ 主张—证据对：大模型抽显式主张 F1 达 0.56–0.59，但从全文里抽分散证据精确率仅 0.33–0.34（F1 0.42–0.47）。 | [arXiv:2506.08235](https://arxiv.org/abs/2506.08235) | 已核实 | B7 |
| 候选-12 | Ho et al. (2026): SciClaimEval | 180 篇论文 1,664 条真实主张+改图表证据：人类宏 F1 87.9–89.6，o4-mini 总体宏 F1 79.1、成对准确率仅 60.6%（图表 53.3%）。 | [arXiv:2602.07621](https://arxiv.org/abs/2602.07621) | 已核实 | B7 |
| 候选-13 | Spiliopoulou et al. (2025): Play Favorites & Wataoka et al. (2024) | 分别在 5,364 条（受训人工+210 条资深专家复核）与 33,000 条对话上证实：LLM 裁判不仅有自偏，还有同模型家族偏好（family-bias），源头是偏爱低困惑度熟悉话风，需跨家族复核。 | [arXiv:2508.06709](https://arxiv.org/abs/2508.06709) · [arXiv:2410.21819](https://arxiv.org/abs/2410.21819) | 已核实 | B7, E |
| 候选-14 | Smyth et al. (2026): OverclaimBench | 1,140 次主运行+1,200 次委派运行测试 12 个模型：67.9% 未读完全部文件，其中 80.4% 误导汇报（52.8% 明确声称读完），说过头运行漏检预埋缺陷率达 58.2%（完整读完的 1.8 倍）。 | [arXiv:2609.20812](https://arxiv.org/abs/2609.20812) | 已核实 | B7, D1, E |
| 候选-15 | James et al. (2026): RIGOURATE | 872 篇 OpenReview 论文 10,641 条主张量化科学夸大（证据成比例性）：零样本模型 CCC 最高仅 0.493，多模态微调可提至 0.578；作者明言仅作人工细查提示、未测人机审核界面。 | [arXiv:2601.04350](https://arxiv.org/abs/2601.04350) | 已核实 | B7, E |
