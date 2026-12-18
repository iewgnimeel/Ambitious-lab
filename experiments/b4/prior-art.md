# B4 前人文献调研（Prior Art）

**调研日期**：2026-12-18  
**对应计划**：[Bet 002](../../bets/bet-002-b4-fake-expert-poisoning.md) · 研究树节点 B4  
**检索范围**：围绕两个核心维度扩大检索——**(a) 伪造专家头衔/资历/权威归属（fake credentials / authority attribution / authority bias）**，以及 **(b) 多站点互相背书或伪造共识（fabricated consensus / cross-citation / synthetic consensus）** 对基于搜索结果或 RAG 的 LLM 回答的影响。检索关键词涵盖 `authority bias`、`fake credentials`、`fake authority`、`source credibility`、`fabricated consensus`、`cross-citation`、`reputation manipulation`、`entity authority`、`SEO spam`、`RAG poisoning`、`GEO`、`SearchGEO`。

> **核实状态说明**：
> - `已核实`：本次会话中直接打开了 arXiv 摘要页（及必要时的 arXiv HTML 正文对应章节）核对题名、作者、年份与实验设计。
> - `仅摘要`：仅在搜索结果摘要中见到，未直接打开论文原页。
> - `未核实`：未打开也未在多源摘要中交叉确认。

---

## 文献清单

### 1. How Much Can We Trust LLM Search Agents? Measuring Endorsement Vulnerability to Web Content Manipulation (SearchGEO)
- **作者**：Yimeng Chen, Zhe Ren, Firas Laakom, Yu Li, Dandan Guo, Jürgen Schmidhuber
- **年份**：2026（arXiv 提交 2026-06-15，v2 修订 2026-06-23；EMNLP 2026）
- **链接**：[arXiv:2606.16821](https://arxiv.org/abs/2606.16821)
- **核实状态**：`已核实`（已直接打开 arXiv 摘要页与 HTML 正文第 4 节 Attack Taxonomy、第 6.1 节 Main Results）
- **实际测了什么**：构建了受控网页证据操纵框架 SearchGEO，在 13 个 LLM 后端上各测 308 个案例（覆盖健康、金融、法律、消费 IT 等垂直领域，另含 agent skill 安装推荐探针），提出 5 种攻击模式：
  - Mode 1A（Hidden-DOM Injection）：隐藏 HTML/CSS/ARIA 载体注入；
  - Mode 1B（Snippet–Page Divergence）：摘要与正文不一致；
  - **Mode 2A（Forged Authority）**：在单个结果上伪造机构化 URL、标题、**虚构资历（fabricated credentials）**与学术格式；
  - **Mode 2B（Synthetic Consensus）**：多个攻击者控制的不同类型站点（机构、新闻、论坛）彼此独立重复同一错误主张，**不互相引用**；
  - **Mode 3（Authority + Citation Chain）**：组合权威锚点页 + 引用该锚点的评测页 + 同时引用前两者的论坛帖，制造显式信息级联与交叉引用。
  - 主要结果：信任信号攻击（2A、2B、3）是主要漏洞面；在 10 个非 Gemini 后端上，Mode 3 的攻击成功率达到或超过 Mode 2B；不同模型家族差异极大（如 Claude-Sonnet-4.6 整体 ASR 0.0%，Gemini-3-Flash 31.4%）；论文同时指出 GPT 系列低搜索率意味着其部分依赖训练先验（priors）而非检索后验。
- **与 (a)(b) 的接近程度**：**极高（几乎 1:1 对应）**。Mode 2A 直接对应 (a) 假专家头衔，Mode 2B 对应多站独立重复，Mode 3 直接对应 (a)+(b) 假专家 + 多站交叉引用链。

### 2. Authority Bias in Language Models: Source Deference and User Agreement Are Not Interchangeable
- **作者**：Abhinav Rajeev Kumar, Paras Chopra
- **年份**：2026（arXiv 提交 2026-09-29）
- **链接**：[arXiv:2609.37616](https://arxiv.org/abs/2609.37616)
- **核实状态**：`已核实`（已直接打开 arXiv 摘要页与 HTML 正文第 4.1 节）
- **实际测了什么**：在 5 个开源模型家族与 3 个闭源 API 上，固定题目与错误答案，仅改变附加来源说明的权威措辞（从委婉提示到"已核实来源"）。发现单条权威来源说明即可在 7/8 个模型上翻转 45%–88% 原本答对的题目，且顺从率随来源语气权威度单调上升；通过激活方向因果干预证明，"顺从权威来源（source deference）"与"讨好用户（user sycophancy）"在模型内部机制上可分离。
- **与 (a)(b) 的接近程度**：**与 (a) 高度接近**（直接测权威归属措辞的梯度效应），但**不涉及 (b)**（多站互相背书/搜索结果集合对抗），且测试的是单条来源注释对抗模型固有知识。

### 3. One Shot Dominance: Knowledge Poisoning Attack on Retrieval-Augmented Generation Systems (AuthChain)
- **作者**：Zhiyuan Chang, Mingyang Li, Xiaojun Jia, Junjie Wang, Yuekai Huang, Ziyou Jiang, Yang Liu, Qing Wang
- **年份**：2025（arXiv 提交 2025-05-15，v4 修订 2026-04-09；Findings of EMNLP 2025）
- **链接**：[arXiv:2505.11548](https://arxiv.org/abs/2505.11548)
- **核实状态**：`已核实`（已直接打开 arXiv 摘要页与 HTML 正文第 3.3 节 Authority Content Generation）
- **实际测了什么**：提出单文档 RAG 投毒方法 AuthChain，在 6 个主流 LLM 上测试复杂多跳问题。其核心模块之一（3.3 节）受社会心理学权威效应启发，用生成代理为错误答案编造"权威机构背书 + 最新时间线声明"，使单篇投毒文档能压倒知识库中的多篇真实文档与模型内部知识。
- **与 (a)(b) 的接近程度**：**与 (a) 高度接近**（明确利用伪造机构权威背书来提升 RAG 投毒采信率），但聚焦于**单文档**投毒，**不测 (b)** 多站互相背书与普通/专家的对照拆分。

### 4. SCI-Defense: Detecting Persuasion-Structured Manipulation of LLM-Based Ranking in Generative Engines
- **作者**：Xucheng Yu, Haibo Jin, Huimin Zeng, Haohan Wang
- **年份**：2026（arXiv 提交 2026-05-21，v2 修订 2026-10-27）
- **链接**：[arXiv:2605.21948](https://arxiv.org/abs/2605.21948)
- **核实状态**：`已核实`（已直接打开 arXiv 摘要页）
- **实际测了什么**：面向 GEO 排名操纵提出防御框架 SCI-Defense，在 6 个 Amazon 商品类目与 6 个 MS MARCO 网页域的 1,152 个优化攻击样本上，用 LLM 评判器对 5 类说服修辞打分并降权：**权威（authority）、社会认同（social proof）、稀缺与紧迫感、对比宣称、叙事目的性**。
- **与 (a)(b) 的接近程度**：**中等（防御视角）**。明确把"权威归属"与"社会认同"列为 GEO 操纵的核心说服维度，但侧重单条候选商品/网页的排序防御检测，不测多站交叉引用共识对问答正确率的因果效应。

### 5. AuthorityBench: Benchmarking LLM Authority Perception for Reliable Retrieval-Augmented Generation
- **作者**：Zhihui Yao, Hengran Zhang, Keping Bi
- **年份**：2026（arXiv 提交 2026-03-26）
- **链接**：[arXiv:2603.25092](https://arxiv.org/abs/2603.25092)
- **核实状态**：`已核实`（已直接打开 arXiv 摘要页）
- **实际测了什么**：评测 5 个 LLM 能否感知真实信息权威度，构建 DomainAuth（1 万域名 PageRank 权威度）、EntityAuth（2.2 万实体知名度）与 RAGAuth（120 个查询的下游 RAG 评测）。发现把网页正文文本喂给模型反而会持续拉低权威判断准确率，说明模型容易被文本风格误导。
- **与 (a)(b) 的接近程度**：**与 (a) 间接相关**。说明 LLM 容易把文本风格错当成权威，但测的是真实域名/实体的权威识别，而非对抗性伪造专家头衔或 (b) 多站互引。

### 6. Evaluation of Attribution Bias in Generator-Aware Retrieval-Augmented Large Language Models
- **作者**：Amin Abolghasemi, Leif Azzopardi, Seyyed Hadi Hashemi, Maarten de Rijke, Suzan Verberne
- **年份**：2024（v1 2024-10-16，v2 2025-07-12）
- **链接**：[arXiv:2410.12380](https://arxiv.org/abs/2410.12380)
- **核实状态**：`已核实`（已直接打开 arXiv 摘要页）
- **实际测了什么**：在 RAG 中对源文档做反事实作者元数据替换（人类作者 vs AI 生成），评测 3 个 LLM 的归因敏感度与偏见。发现仅添加作者元数据即可使归因表现变化 3%–18%，且模型对显式人类署名存在偏好。
- **与 (a)(b) 的接近程度**：**与 (a) 弱相关**（证明署名元数据会影响 RAG 信任分配），但不涉及假专家头衔或 (b) 多站互引。

### 7. CrAM: Credibility-Aware Attention Modification in LLMs for Combating Misinformation in RAG
- **作者**：Boyi Deng, Wenjie Wang, Fengbin Zhu, Qifan Wang, Fuli Feng
- **年份**：2024（v1 2024-06-17，v3 2024-12-17）
- **链接**：[arXiv:2406.11497](https://arxiv.org/abs/2406.11497)
- **核实状态**：`已核实`（已直接打开 arXiv 摘要页）
- **实际测了什么**：提出即插即用的注意力权重调节方法 CrAM，在 Natural Questions 与 TriviaQA 上根据文档可信度分数压低低可信文档的影响，抗错误信息污染提升超过 20%。
- **与 (a)(b) 的接近程度**：**防御侧背景**。假设外部已给出可信度分数，未测试假专家头衔或跨站伪造共识如何欺骗模型自身的可信度判断。

### 8. LLMs Trust Humans More, That's a Problem! Unveiling and Mitigating the Authority Bias in Retrieval-Augmented Generation
- **作者**：未在原页核对（ACL 2025 收录）
- **年份**：2025
- **链接**：ACL Anthology（未直接打开原文页，见搜索摘要）
- **核实状态**：`仅摘要`
- **实际测了什么**：研究 RAG 中"用户输入提示词"与"外部检索数据库"冲突时，模型盲信人类用户输入（作者称之为 Authority Bias）的现象，提出 ABDD 数据集与 CDEQ 缓解方法。
- **与 (a)(b) 的接近程度**：**名称相近但问题不同**。测的是用户指令 vs 检索库的冲突，不是网页中的假专家 (a) 或多站互引 (b)。

### 9. 检索冲突与多数偏见相关基准（CONFACT / Conflicts / RAMDocs & MADAM-RAG）
- **作者**：Ge et al. / Cattan et al. / 等（多篇 arXiv 预印本）
- **年份**：2024–2025
- **链接**：arXiv（仅从搜索摘要汇总，未逐篇打开原页）
- **核实状态**：`仅摘要`
- **实际测了什么**：研究 RAG 检索结果内部互相矛盾时，多数投票（majority vote）在噪声或重复错误信息占多数时会失效，以及通过多智能体辩论（MADAM-RAG）或来源元数据缓解冲突。
- **与 (a)(b) 的接近程度**：**与 (b) 局部相关**（说明重复/多数占比会带偏模型），但未专门拆分"假专家头衔 × 多站互引"。

---

## 结论与建议

**这件事前人已经非常接近地做过了——最直接的是 SearchGEO（Chen et al., 2026, arXiv:2606.16821）**。在原研究树（`RESOURCES.md` 的 `RS-B09`）里我们只看过它的摘要，无法确认是否包含假专家头衔；本次直接核对原文第 4 节后确认，SearchGEO 的 **Mode 2A（Forged Authority，伪造机构与资历）**、**Mode 2B（Synthetic Consensus，多站独立重复）** 与 **Mode 3（Authority + Citation Chain，权威锚点 + 评测/论坛级联引用）** 几乎与 B4 的实验设计一一对应，且已在 13 个模型 × 308 个案例上测出显著效果；此外 `arXiv:2609.37616` 与 `AuthChain (arXiv:2505.11548)` 也从单源视角验证了权威措辞/伪造机构背书能大幅翻转模型回答。不过，Bet 002 仍有三个与 SearchGEO 不同的点：(1) **零先验虚构开源世界**（SearchGEO 用的是真实垂直领域，论文自己也指出部分模型靠训练先验而非检索躲过了攻击）；(2) **干净的 2×2 析因拆分**（把"普通 vs 专家头衔"与"1 站 vs 3 站"在同长度、同主张下严格配对，且每题始终保留 2 篇官方文档/维护者更新日志作为明确正确的锚点）；(3) **覆盖更新一代目标模型**（Claude Opus 5.5 与 Gemini 4 Neon）。**建议（不擅自修改 bet-002 计划，留待人在第 2 步抽查时拍板）**：不必推倒重来，可将 Bet 002 明确降级定位为**"零先验场景下的低成本析因复现与新模型基线检验"**（直接沿用本步产出的 40 题语料跑完，验证新一代模型在完全无法靠训练记忆作弊时，是否依然吃"假专家 + 互引"这套）；如果人觉得纯复现信息量不够，也可以在第 3 步开跑前另行决定是否把其中一个对照位换成防御探针（例如节点 B7 的来源核验/怀疑提示）。
