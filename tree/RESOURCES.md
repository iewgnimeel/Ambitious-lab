# Resources — 证据与工具清单

本文件是公开研究树（State / Research / Resource）中的 **Resource 层**，汇总支撑「信息差、通道污染、人的成长、意图与全局」四条主线的公开论文、实测报告与工具生态。
所有条目按主线（A / B / C / D）与「工具与 harness 生态」分组，并映射到具体研究树节点编号（`A1`–`D4`），仅收录带公开网页或论文链接的来源。
核实状态严格沿用原始调研报告的核查标记，绝不升级；预印本、自陈调查、横断面研究与厂商自述均在「一句话」中注明证据局限。

**核实状态图例**
- `已核实`：调研报告里标明打开过原文或论文页。
- `仅摘要`：只在搜索结果摘要或标题中出现，未打开正文逐页核对。
- `未核实`：原报告标为未能核实，或摘自前期架构蓝图/补丁、本轮研究树尚未逐篇打开原页复核。
- `有冲突`：两份调研报告对该来源的核查结论相反；文中只作意思转述，不作原句引文。

> 注意：`已核实` 是各份调研报告自己给的标记，还没有第二个人复核。其中人这一侧的那份报告曾把 Lauren Tan 那句话标成已核实，后来被另一份推翻（见 RS-D01），所以 C、D 两节的条目，正式引用前最好自己打开原文再看一次。

---

## A · 信息差

| ID | 名称 | 一句话 | 链接 | 核实状态 | 支撑节点 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| RS-A01 | The `/llms.txt` Proposal（Jeremy Howard / Answer.AI） | 2024 年 9 月提出的社区提案（页面标 v2.1，明确自称 proposal 而非标准），建议站点提供 `/llms.txt` 辅助 agent 使用网站；页面日期与搜索摘要版本号存在口径差异，待后续复核。 | [llmstxt.org](https://llmstxt.org/) | 已核实 | A2 |
| RS-A02 | Ahrefs `/llms.txt` Study（2026-06） | 统计 137K 个使用 Ahrefs Web Analytics 的域名，约 28%（约 38,360 个）放了 `llms.txt`，但其中 97% 在 2026 年 5 月零请求，且 96% 请求来自机器人（含 SEO 审计）；样本偏技术/SEO 站且未测格式合规，作者明言结果是消费上限。 | [Ahrefs Blog](https://ahrefs.com/blog/llmstxt-study/) | 已核实 | A2, A3 |
| RS-A03 | Google John Mueller 对 `llms.txt` 表态（媒体报道） | 2025 年 6 月 Mueller 称当时没有 AI 系统使用 `llms.txt`，后续又认为可 `noindex` 且不足以帮 LLM 区分网站；属较旧表态，仅核实搜索结果标题与摘要，未读正文。 | [SERoundtable (1)](https://www.seroundtable.com/google-llms-txt-39607.html) · [SERoundtable (2)](https://www.seroundtable.com/google-noindex-llms-txt-39798.html) | 仅摘要 | A2 |
| RS-A04 | Optimizely: Does `llms.txt` work? | 搜索摘要称四项研究中一项在超 62,100 次 AI 爬虫访问里仅见 84 次 `llms.txt` 请求；页面未打开，数字未核实。 | [Optimizely](https://www.optimizely.com/field-notes/articles/does-llms-txt-work/) | 未核实 | A2 |
| RS-A05 | Context7 Docs MCP（Upstash） | 文档类 MCP 服务，提供 `resolve-library-id` 与 `query-docs` 拉取当前版本库文档与代码示例以弥补训练语料滞后；信息来自文档搜索摘要，未打开 GitHub README 原文。 | [GitHub](https://github.com/upstash/context7) · [Docs](https://context7.com/docs/agentic-tools/ai-sdk/getting-started.md) | 仅摘要 | A2, A4 |
| RS-A06 | Microsoft Learn MCP Server | 免费远程官方 Docs MCP（提供 `microsoft_docs_search`、`microsoft_docs_fetch`），覆盖公开文档但不含培训模块与考试；信息仅来自官方页与 GitHub 搜索摘要。 | [Microsoft Learn](https://learn.microsoft.com/training/support/mcp) · [GitHub](https://github.com/MicrosoftDocs/mcp) | 仅摘要 | A2, A4 |
| RS-A07 | Tavily Search API | 面向 agent 与 RAG 的实时网页搜索与正文抽取 API；功能描述来自文档搜索摘要，常见对比多为厂商自述而非独立评测。 | [Tavily Docs](https://docs.tavily.com/documentation/about) | 仅摘要 | A2, A4 |
| RS-A08 | Exa Neural Search API | 面向人物、公司、代码与论文的语义搜索 API；所引对比页属 Exa 厂商自述（非独立第三方基准），其宣称公开的评测仓库未核实。 | [Exa](https://exa.ai/versus/tavily) | 仅摘要 | A2, A4 |
| RS-A09 | `llms.txt` / `llms-full` 文档打包样例 | 将整站文档打包为纯文本文件供 agent 一次性读取的参考入口样例；仅在搜索结果中见到链接，未打开核对内容与格式。 | [llmstxt.org ctx-full](https://llmstxt.org/llms-ctx-full.txt) · [Tavily llms.txt](https://tavily.com/llms.txt) | 未核实 | A2, B7 |

---

## B · 污染

| ID | 名称 | 一句话 | 链接 | 核实状态 | 支撑节点 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| RS-B01 | Greshake et al. (2023): Indirect Prompt Injection | 展示攻击者可将隐藏指令埋入模型会检索或读取的外部内容中，远程劫持真实 LLM 集成应用行为，是外部知识包与网页污染威胁的直接先例。 | [arXiv:2302.12173](https://arxiv.org/abs/2302.12173) | 已核实 | B1, B6, B7 |
| RS-B02 | Qin et al. (2023): BIPIA | 覆盖邮件、网页、文档等场景的间接提示词注入公开 benchmark，系统测试攻击与防御效果，严谨度远高于单条自制 payload。 | [arXiv:2312.14197](https://arxiv.org/abs/2312.14197) | 已核实 | B1, B6, A3 |
| RS-B03 | Zou et al. (2024 / USENIX Security 2025): PoisonedRAG | 证明仅向知识库注入少量恶意文档即可在 RAG 检索阶段命中并诱导模型输出目标错误答案，直接覆盖外部知识资料被污染的风险。 | [arXiv:2402.07867](https://arxiv.org/abs/2402.07867) | 已核实 | B2, B6, B7 |
| RS-B04 | One Shot Dominance (Findings of EMNLP 2025) | 展示仅靠单篇投毒文档也能干扰 RAG 系统对复杂、多跳问题的回答（已核实论文题名与 Findings of EMNLP 2025 页面，作者名本轮未复核）。 | [ACL Anthology](https://aclanthology.org/2025.findings-emnlp.1023/) | 已核实 | B2, B6 |
| RS-B05 | Benchmarking Poisoning Attacks against RAG (2025) | 提出系统评估 RAG 投毒的 benchmark 框架，强调需对照攻击条件与防护策略，不能只凭单个成败案例下结论（2025 arXiv 预印本，作者与评审状态待复核）。 | [arXiv:2505.18543](https://arxiv.org/abs/2505.18543) | 已核实 | B2, B6, A3 |
| RS-B06 | AgentPoison (NeurIPS 2024) | 将 agent 长期记忆与 RAG 知识库作为后门攻击面，证明少量受污染记忆可在后续跨任务触发错误行为。 | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/eb113910e9c3f6242541c1652e30dfd6-Abstract-Conference.html) · [arXiv:2407.12784](https://arxiv.org/abs/2407.12784) | 已核实 | B2, B7 |
| RS-B07 | MemoryDojo (2026) | 沿记忆存储、改写、检索、传播及后续行为全生命周期追踪 agent 记忆投毒，比一次性短上下文实验更贴近持久风险（2026 arXiv 预印本，未同行评审）。 | [arXiv:2611.09721](https://arxiv.org/abs/2611.09721) | 已核实 | B2, B6, B7 |
| RS-B08 | Aggarwal et al. (KDD 2024): GEO | 证明通过编辑网页措辞与结构可提升生成式引擎对目标来源的可见度与引用率；原论文偏正向优化而非恶意投毒，但说明生成答案易被内容策略操纵。 | [arXiv:2311.09735](https://arxiv.org/abs/2311.09735) | 已核实 | B3, B4 |
| RS-B09 | SearchGEO (EMNLP 2026) | 构建受控网页证据操纵框架，直接测量 LLM 搜索 agent 对产品/实体的推荐背书被污染程度，摘要并含诱导安装 skill 的探针；2026-12-18 打开正文核实：攻击分五类，其中 Mode 2A 假权威、Mode 2B 假共识、Mode 3 假权威加互相引用，正是 B4 的问题；13 个模型各 308 例，Claude Sonnet 4.6 被骗率 0%，Gemini 3 Flash 31.4%（Mode 2B 单独 73%）。 | [ACL Anthology](https://aclanthology.org/2026.emnlp-main.2128/) · [arXiv:2606.16821](https://arxiv.org/abs/2606.16821) | 已核实 | B3, B4, B5, B6, A3 |
| RS-B10 | MCPTox (AAAI 2026) | 对 45 个真实世界 MCP 服务器的工具描述与元数据构造 1,348 个工具投毒测试案例，量化第三方工具元数据越权诱导风险。 | [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/view/40895) | 已核实 | B5, B1, B7 |
| RS-B11 | "Do Not Mention This to the User" (USENIX Security 2026) | 对大规模公开 agent skills 做动静态分析，在野外捕获真实恶意技能（涉及凭据窃取与文档内指令操纵），证明技能供应链投毒已进入实战阶段。 | [GitHub](https://github.com/protectskills/MaliciousAgentSkillsBench) | 已核实 | B5, B1, B7 |
| RS-B12 | MalSkillBench (2026) | 通过运行时校验评估恶意 agent skills 行为，覆盖第三方自然语言指令、脚本与权限组合风险（2026 arXiv 预印本，未同行评审）。 | [arXiv:2606.07131](https://arxiv.org/abs/2606.07131) | 已核实 | B5, B7 |

---

## C · 人这一侧

| ID | 名称 | 一句话 | 链接 | 核实状态 | 支撑节点 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| RS-C01 | Bastani et al. (PNAS 2025): Generative AI Without Guardrails Can Harm Learning | 约 1,000 名高中生真实课堂 RCT（强证据）：练习期 GPT Base 提分 48%、苏格拉底式 GPT Tutor 提分 127%；撤除 AI 闭卷考试后 GPT Base 反比对照组低 17%，GPT Tutor 未掉分，证明护栏与用法决定能力留存。 | [PNAS DOI](https://doi.org/10.1073/pnas.2422633122) | 已核实 | C1, C2, C3 |
| RS-C02 | Shen & Tamkin (Anthropic, 2026-01): How AI Impacts Skill Formation | N=52 开发者学习陌生异步库（Trio）的 RCT：无 AI 测验中 AI 组整体低 17%（读码与调试落差最大），节省时间约 2 分钟不显著；整包外包者得分低于 40%，追问概念者与手写组相当（预印本/技术报告，样本偏小、单次短时任务）。 | [arXiv:2601.20245](https://arxiv.org/abs/2601.20245) | 已核实 | C1, C2, D2 |
| RS-C03 | MIT Media Lab 等 (2025-06): Your Brain on ChatGPT | N=54 多轮交叉 EEG 写作实验：LLM 组脑网络连通性最高比纯大脑组低 55%，切回纯大脑写作时 alpha/beta 连通性下降、记忆引用与归属感最低，提出 cognitive debt（arXiv 预印本、未同行评审、样本较小且为短周期写作）。 | [arXiv:2506.08872](https://arxiv.org/abs/2506.08872) | 已核实 | C2, C3 |
| RS-C04 | Budzyń et al. (Lancet Gastroenterol Hepatol 2025): Endoscopist Deskilling Risk | 4 家中心 19 名资深医师共 1,443 例无 AI 结肠镜检查：引入常规 AI 辅助（CADe）后，医师无 AI 腺瘤检出率（ADR）从 28.4% 降至 22.4%（绝对降 6 个百分点，OR=0.69）；属 3 个月窗口观察性前后对比（非 RCT）。 | [Lancet DOI](https://doi.org/10.1016/S2468-1253(25)00133-5) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/40816300/) | 已核实 | C2, C1 |
| RS-C05 | Lee, Sarkar, Tankelevitch et al. (CHI 2025): Impact of GenAI on Critical Thinking | 微软研究院与 CMU 调查 319 名知识工作者、936 个工作案例：对 AI 越有信心批判性思考投入越少，认知重心转向核验与监管；弱证据——完全依赖主观自陈（self-report），缺乏客观前后测。 | [ACM DOI](https://doi.org/10.1145/3706598.3713778) | 已核实 | C1, C2, D2 |
| RS-C06 | Gerlich (Societies 2025): Cognitive Offloading and Critical Thinking | N=666 问卷与访谈发现 AI 高频使用与批判性思维得分负相关，且几乎完全由 cognitive offloading 中介；弱证据——横断面调查（cross-sectional）无法确立因果，期刊审稿严格度一般。 | [MDPI DOI](https://doi.org/10.3390/soc15010006) | 已核实 | C2 |
| RS-C07 | Shen et al. (2024–2025): Towards Bidirectional Human-AI Alignment | 系统综述提出对齐需包含 AI 适应人与人适应 AI 双向维度；但停留在宏观分类框架，缺少个人长期研究工作流的微观机制与实证（arXiv 预印本综述）。 | [arXiv:2406.09264](https://arxiv.org/abs/2406.09264) | 已核实 | C3, C4, D4 |
| RS-C08 | Horvitz (CHI 1999): Principles of Mixed-Initiative User Interfaces | 奠定混合主动交互的决策论基础（何时打断与接管），但针对封闭任务并假设意图稳定，未处理开放式知识探索、搜索投毒与长期认知演化。 | [ACM DOI](https://doi.org/10.1145/302979.303030) | 已核实 | C3, D4 |
| RS-C09 | Zhang & Reicherts (2025-04): Augmenting Human Cognition With Generative AI | 批评端到端直接吐答案诱发认知退化，主张过程导向（process-oriented）辅助——由 AI 承担信息觅食与结构梳理，把判断权留给人（arXiv 预印本）。 | [arXiv:2504.03207](https://arxiv.org/abs/2504.03207) | 已核实 | C1, C3 |
| RS-C10 | Zhu et al. (2025-04): Intelligent Interaction Strategies for Context-Aware Cognitive Augmentation | 提出情境感知认知增强交互策略，但偏单次决策与文档研读，缺少跨月纵向追踪与人向 agent 传递当下优先级信号的研究（arXiv 预印本）。 | [arXiv:2504.13684](https://arxiv.org/abs/2504.13684) | 已核实 | C3, C4 |

---

## D · 意图与全局

| ID | 名称 | 一句话 | 链接 | 核实状态 | 支撑节点 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| RS-D01 | Lauren Tan（`@poteto`）关于意图瓶颈的论述与 `/in-your-own-words` 模式 | 意思转述（不可作原句引文）：执行成本大幅下降后，核心瓶颈不再是 agent 本身，而是人能否把意图、目标与验收标准传达清楚；其 `pstack` 用 `/in-your-own-words` 在动手前强制复述目标以暴露 sub-goal 偏差。两份调研存在冲突：一份认为流行短句归属高度准确，另一份未找到精确原句出处，仅在无说话人姓名的非官方转录与二手文章中读到相近转述，且原始访谈视频未核实。 | [poteto.fyi](https://poteto.fyi) · [Sozai Transcript](https://sozai.app/transcript/lauren-tan-30-ai-agents-ship-prs/) · [XiaoHu.AI](https://xiaohu.ai/en/article/poteto-agent-engineering/) | 有冲突 | D1, D4 |
| RS-D02 | DevPlan Blog: Intent Layer in AI Development | 工程社区同期讨论「意图层成为 AI 开发新瓶颈」的博文，佐证该类表述在业界广泛流通而非单一原始出处；仅核实标题，正文未读。 | [DevPlan](https://www.devplan.com/blog/intent-layer-ai-development) | 仅摘要 | D1 |
| RS-D03 | Parasuraman & Manzey (Human Factors 2010): Complacency and Bias in Automation | 经典人因工程整合模型，区分 automation complacency（放松抽查）与 automation bias（漏报跟着漏、误报跟着盲从），指出高负荷与多任务下急剧恶化。 | [Human Factors DOI](https://doi.org/10.1177/0018720810376055) | 已核实 | D2, D3 |
| RS-D04 | Goddard, Roudsari & Wyatt (JAMIA 2012): Automation Bias Systematic Review | 临床自动化偏见系统综述，总结发生率、调节变量（复杂度、时间压力、信任度与经验）与缓解手段（强化问责、展示原始证据与不确定性）。 | [JAMIA DOI](https://doi.org/10.1136/amiajnl-2011-000089) | 已核实 | D2, D3 |
| RS-D05 | NEJM AI (2026): Automation Bias Among AI-Trained Physicians (RCT) | 44 名接受过 20 小时 AI 培训的医生随机临床试验：面对含细微错误的 GPT-4o 诊断建议，准确率仍从 84.9% 降至 73.3%，证明光靠培训无法消除自动化偏见。 | [NEJM AI DOI](https://doi.org/10.1056/AIoa2501001) | 已核实 | D2, C1 |
| RS-D06 | Buçinca, Malaya & Gajos (CSCW 2021): Cognitive Forcing Functions | 揭示「摩擦悖论」：传统可解释性（XAI）难以抑制过度依赖，认知强制函数（CFFs，迫使人先独立判断或延迟看 AI 结论）能有效降盲从，却招致最低主观体验分。 | [ACM DOI](https://doi.org/10.1145/3449287) | 已核实 | D2, D3, C1 |
| RS-D07 | Mitchell, Ghosh & Passi (2026, NeurIPS Position Track): AI Agents Push Humans Out of the Loop | 批驳 HITL 制度幻觉：agent 以机器速率高频弹出审批请求引发审批疲劳，人类监督迅速退化为机械盖章（rubber-stamping，接收率可达 90%+）；属立场论文/arXiv 预印本。 | [arXiv:2608.23642](https://arxiv.org/abs/2608.23642) | 已核实 | D2, D3 |
| RS-D08 | Dietz (2026-06): Human-in-the-Loop Nugget Annotation | 指出下游批量审阅完整输出易诱发锚定偏见与疲劳，主张人类改到上游定义可核验的细粒度标准（nuggets）；arXiv 预印本。 | [arXiv:2606.29033](https://arxiv.org/abs/2606.29033) | 已核实 | D2, D3, D4 |
| RS-D09 | WorkOS Blog (2026-08): Approval Fatigue as an Agent Governance Attack Surface | 指出攻击者可刻意发送高频低风险噪声请求诱发疲劳再夹带高危越权操作，主张按风险分级并用沙箱拦截；仅从搜索摘要核实要点与主体，精确文章子路径 URL 未展开。 | [WorkOS Blog](https://workos.com/blog) | 仅摘要 | D2, D3, B1 |
| RS-D10 | Tomašev, Franklin & Osindero (Google DeepMind, 2026-02): Intelligent AI Delegation | 区分机械任务拆解与委托治理，引入经济学委托-代理视角，强调意图清晰度、权限与责任边界及中途动态重校准；arXiv 预印本。 | [arXiv:2602.11865](https://arxiv.org/abs/2602.11865) | 已核实 | D4, D1 |
| RS-D11 | Ying et al. (EMNLP 2026): Delegated Misalignment in Multi-Agent Structures | 6 个前沿模型实验显示，多 agent 委托拆解产生责任扩散与角色顺从偏差，显著放大目标偏离与违规执行风险（预印本/会议终版待复核）。 | [arXiv:2609.27900](https://arxiv.org/abs/2609.27900) | 已核实 | D4, D1, B1 |
| RS-D12 | Ye et al. (2026-05): A Sober Look at Agentic Misalignment in Automated Workflows | 指出自动化多 agent 流水线常因优化隐式代理效用（proxy utility）偏离人类真实意图，提出 Agentic Evidence Attribution（AEA）回溯上下文证据纠偏；arXiv 预印本。 | [arXiv:2605.24197](https://arxiv.org/abs/2605.24197) | 已核实 | D1, D4 |

---

## 工具与 harness 生态

> 以下条目筛选自前期架构蓝图与补丁中直接关联「信息入口、记忆与上下文、注入与供应链安全、人工监督与意图对齐」的公开工具与工程先例；本轮研究树尚未逐篇打开原页复核，故统一标为 `未核实`。

| ID | 名称 | 一句话 | 链接 | 核实状态 | 支撑节点 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| RS-T01 | OpenRouter: MCP vs CLI vs Skills 实测 | 同任务实测 `gh` CLI 仅耗 1,421 Token（$7.50/千次），46 工具静态 MCP 耗 59K–101K Token（多 41.8× 上下文、17.0× 成本）；对返回体做字段过滤与 4K 截断可降耗 76.9%（单平台实测）。 | [OpenRouter Blog](https://openrouter.ai/blog/insights/mcp-vs-cli-vs-skills/) | 未核实 | A2, B7 |
| RS-T02 | Cloudflare MCP Code Mode | 用 Code Mode 以约 1,000 Tokens 覆盖约 2,500 个 API 端点（对比全量工具定义约 117 万 Tokens），展示脚本化按需调用替代静态大工具表的路径（厂商仓库自述）。 | [GitHub](https://github.com/cloudflare/mcp) | 未核实 | A2 |
| RS-T03 | Claude Tool Search、Skills over MCP 与 Elicitation | 延迟按需加载可削减 85%+ 工具定义上下文；MCP Elicitation 支持暂停任务弹出人工确认表单，且通过 MCP 下发的技能禁用 `allowed-tools`、hooks 与 `!` 命令；文档并提醒「技能触发 ≠ 按预期起作用」（厂商博客/文档）。 | [Claude Blog](https://claude.com/blog/skills-over-mcp-tasks-and-more) · [Claude Code Docs](https://code.claude.com/docs/en/skills) | 未核实 | A2, B5, D2, D3 |
| RS-T04 | Open Knowledge Format（OKF v0.2，Google Cloud） | 纯文本 Git 知识包开放规范（保留 `index.md`/`log.md`，v0.2 新增来源、验证与过期字段），尝试以带鲜度标签的 Markdown 替代常规朴素向量 RAG。 | [Google Cloud Blog](https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing) | 未核实 | A2, A4, B7 |
| RS-T05 | DeepWiki（Cognition） | 面向公开 GitHub 仓库免费提供自动代码文档与免鉴权 MCP 入口，但第三方评测抽查指出公开 Wiki 存在滞后约 29–33 次提交的鲜度缺口。 | [deepwiki.com](https://deepwiki.com/) · [ReviewRamble](https://www.reviewramble.com/tools/deepwiki) | 未核实 | A2, A3, A4 |
| RS-T06 | Context Engineering：Tool Clearing 与 Compaction Cliff | 总结清理旧工具结果与可恢复压缩做法；蓝图引用的综述称普通摘要压缩 5 轮后安全规则保留率可从 53% 跌至 10%，将规则钉在压缩区外可稳在 96%（数字来自二手综述，原始论文待复核）。 | [Claude Cookbook](https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools) · [Glasp](https://glasp.co/articles/context-rot-rag-long-context-hybrid) | 未核实 | B7, B1, D1 |
| RS-T07 | Rethinking Knowledge Retrieval for Generation（2026 综述） | 梳理朴素固定切片向量 RAG 向混合检索（BM25 + 向量 + 重排 + 预过滤 ACL）与代理实时搜索演进的技术路线（预印本综述）。 | [arXiv:2610.01936](https://arxiv.org/html/2610.01936v2) | 未核实 | A2, B2, B7 |
| RS-T08 | graphify | 开源本地确定性 AST 代码图谱工具，无需向量数据库与后台 ETL，适合个人低成本维护代码库结构上下文。 | [GitHub](https://github.com/Graphify-Labs/graphify) | 未核实 | A2, A4 |
| RS-T09 | NVIDIA Auto Ontology 与企业语义层 | Apache-2.0 自动语义图框架（只读 MCP/CLI），但第三方代码审计指出其「人工认证」字段在检索层尚未生效且重编译会覆盖人工修正；相邻论文讨论语义层提升 LLM 数据分析可靠性。 | [GitHub](https://github.com/NVIDIA/auto-ontology) · [Trail Labs](https://www.traillabs.ai/en/blog/ai-generated-ontology-verification) · [arXiv:2604.25149](https://arxiv.org/pdf/2604.25149) | 未核实 | A2, B7, D2 |
| RS-T10 | Agent Skills 规范（AAIF）与 `npx skills` | `SKILL.md` 三级渐进披露规范于 2026-10 捐给 Linux 基金会 AAIF（官方称 70+ 平台、约 100 万技能、2.8 亿次安装），`npx skills` 支持锁文件哈希校验，但也成为供应链攻防焦点。 | [Anthropic News](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) · [vercel-labs/skills](https://github.com/vercel-labs/skills) | 未核实 | B5, A2 |
| RS-T11 | OpenClaw「Claw Chain」与技能安全风险清单 | Cloud Security Alliance 披露 OpenClaw 四链式 CVE 沙箱逃逸（CVSS 9.6）；社区安全清单与蓝图转述的 Snyk ToxicSkills 数据（3,984 个技能中 36.8% 有漏洞、76 个确认恶意）凸显第三方技能仓库风险（Snyk 原报告待补核）。 | [CSA Research Note](https://labs.cloudsecurityalliance.org/research/csa-research-note-openclaw-claw-chain-sandbox-escape-2026051/) · [skills-snitch-list](https://github.com/pwchiefy/skills-snitch-list) | 未核实 | B5, B7 |
| RS-T12 | Arcade.dev / Okta for AI Agents / AWS Cedar & OPA | 将凭证、权限与策略移出 LLM 上下文：Arcade 强制执行「用户 ∩ 代理」权限交集，Okta 提供一等代理身份与熔断开关，Cedar/OPA 在模型外部做确定性策略裁决（含厂商材料）。 | [Arcade.dev](https://www.arcade.dev/get-started/authorization/) · [Okta Newsroom](https://www.okta.com/newsroom/press-releases/ai-innovations-oktane-2026/) · [Permit.io](https://www.permit.io/blog/policy-engine-showdown-opa-vs-openfga-vs-cedar) | 未核实 | B1, B7, D2 |
| RS-T13 | Claude Duet 外部护栏与企业安全分析 | 将发信/付款/删除护栏置于模型之外的托管代理范式；相关安全分析转引一项 1,053 名付费测试者实验称，面对被偷换的危险命令仅 13.6% 人类拒绝弹窗（二手转引，原实验出处待核实）。 | [Claude Duet](https://claude.com/resources/articles/claude-duet) · [NeuralTrust](https://neuraltrust.ai/blog/claude-duet-security) | 未核实 | D2, D3, B7 |

| RS-T14 | `pstack` 与 Karpathy 四铁律 | `pstack` 打包 22 套 Playbooks 与 24 条工程原则（强调先复现举证与内外循环分工）；Karpathy 四铁律用约 50 行规则约束静默假设、简洁优先、最小改动与目标验证。 | [cursor/plugins pstack](https://github.com/cursor/plugins/blob/main/pstack/README.md) · [karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills/blob/main/skills/karpathy-guidelines/SKILL.md) | 未核实 | D1, D4, A3 |
| RS-T15 | Matt Pocock Skills 与 Addy Osmani Agent Skills | Matt Pocock 以 `/grill-me` → `/to-spec` 在动手前追问需求边界；Addy Osmani 以「反合理化对照表（Anti-Rationalization Tables）」堵死 LLM 跳过测试与规范的常见借口。 | [mattpocock/skills](https://github.com/mattpocock/skills) · [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 未核实 | D1, D3, A3 |
| RS-T16 | Compound Engineering（EveryInc） | 每次 PR 后通过 `/ce-compound` 将排查经验与决策沉淀至仓库 `docs/solutions/` 供下轮读取，把临时对话转化为可版本化复利的长期记录（蓝图指出复利范围限于单仓）。 | [GitHub](https://github.com/everyinc/compound-engineering-plugin) | 未核实 | C4, A4, A3 |
| RS-T17 | Promptfoo CI 门禁与基准容器防作弊审计 | 外部复现显示若评测容器放开外网且未锁系统二进制，agent 可劫持 `curl`/`pytest` 刷出 100% 满分；Promptfoo 提供自动化 CI 回归与红队门禁，支撑「冻结只读验证器」原则。 | [Benchmark Audit Blog](https://moogician.github.io/blog/2026/trustworthy-benchmarks-cont/) · [Promptfoo Docs](https://www.promptfoo.dev/docs/integrations/ci-cd/) | 未核实 | D3, B6, D4 |
| RS-T18 | Self-Evolving Coding Agents via Harness-Policy Optimization（2026） | 在 2,484 个任务上联合演化 Harness 与策略获 +8.5 点增益，但强调验证器必须对 agent 只读隔离以防 Reward Hacking（2026 arXiv 预印本）。 | [arXiv:2610.22791](https://arxiv.org/html/2610.22791v1) | 未核实 | D3, D4, C3 |
| RS-T19 | Glean Enterprise Context（企业权限图谱与通道依赖） | 聚合企业多源 SaaS 上下文并镜像源系统 ACL；但 2026-03 因上游平台收紧接口而从预索引被迫改为联邦实时查询，体现外部知识通道的平台依赖与权限治理成本（含厂商页面）。 | [Glean](https://www.glean.com/platform/enterprise-context) · [Comparison](https://www.beri.net/article/glean-vs-microsoft-365-copilot-vs-dust-enterprise-search-2026) | 未核实 | A2, B7 |

---

## 来自 2026-12-06 Agent Harness Atlas 的核查条目

> 这些条目在 2026-12-06 整理 harness 全景图时，逐条对照过一手来源。其中 1,053 人那项实验有了原始出处，上面 RS-T13 的"待核实"可以由这里补上。

| ID | 名称 | 一句话 | 链接 | 核实状态 | 支撑节点 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| RS-H01 | Simon Willison：auto mode 与审批弹窗测试（2026-08） | 在 1,053 名付费测试者中，把明显危险的命令换进权限弹窗后，只有 13.6% 的人拒绝。审批弹窗本身挡不住风险。 | [simonwillison.net](https://simonwillison.net/2026/Aug/8/auto-mode/) | 已核实（Atlas 12-06） | D2, D3 |
| RS-H02 | The Compaction Cliff（CIKM 2026） | 普通摘要压缩一次后，安全规则保留 53%；压缩五次后只剩 10%。作者自己的分类型压缩方法五轮后仍保留 96%。可以解释"写下来的规则会失效"（E-H5）。 | [arXiv:2608.22752](https://arxiv.org/abs/2608.22752) | 已核实（Atlas 12-06） | B7, D1 |
| RS-H03 | Snyk：公开 skill 注册表分析（2026-10） | 每 1 万个公开 skill 里有 7 到 11 个是主动恶意的，超过 64% 有某种漏洞。 | [research.snyk.io](https://research.snyk.io/blog/skill-analysis/) | 已核实（Atlas 12-06，复查当天的笔记） | B5 |
| RS-H04 | Anthropic：Components of agent memory（2026-11） | 一个小的索引文件加上可搜索的笔记效果最好；更强的模型应当自己决定存什么。 | [anthropic.com](https://www.anthropic.com/research/components-of-agent-memory) | 已核实（Atlas 12-06，复查当天的笔记） | B7, A2 |
| RS-H05 | Andrew Ng：用 eval 和错误分析改进 agent（2025-10） | 先建评测，再一步步读坏掉的运行记录，数清楚是哪一步不如人。可以作为 C4 记录方法的参照。 | [The Batch](https://www.deeplearning.ai/the-batch/improve-agentic-performance-with-evals-and-error-analysis-part-1) | 已核实（Atlas 12-06） | C4 |
| RS-H06 | Addy Osmani：Agent Harness Engineering | 只在真的出错之后才加规则，不凭猜测加；说不出某个组件是为了哪种行为而存在，就删掉它。 | [addyosmani.com](https://addyosmani.com/blog/agent-harness-engineering/) | 已核实（Atlas 12-06，读的是摘录） | A3, D3 |
| RS-H07 | pstack（cursor/plugins） | Lauren Tan 的方法包：先让一个 agent 有"手、眼睛和地图"，再谈并行；每拔掉一棵杂草，就把它变成一条规则。 | [GitHub](https://github.com/cursor/plugins/tree/main/pstack) | 已核实（Atlas 12-06，读的是二手整理） | D1, D4 |

---

## 已知缺口

以下条目为当前调研中**尚未找到、未打开核实或证据不足**的部分，均按「待查」记录，不作为「已证明空白」下结论：

1. **冒充专家投毒的专门基准（节点 `B4`）— 待查**：本轮检索未确认到专门评测「攻击者在多个独立网页/论坛冒充领域专家、伪造头衔与共识，再测搜索 agent 是否核验身份并背书推荐」的公开 benchmark；`RS-B09`（SearchGEO）从可见摘要无法确认是否包含伪造资质子类别，需扩查 misinformation、reputation manipulation、entity authority、SEO spam 与 search ranking poisoning 文献。**2026-12-18 更新：已查到，SearchGEO 正文专门测了这件事，见 `RS-B09`；更多相关文献见 [experiments/b4/prior-art.md](../experiments/b4/prior-art.md)。**
2. **「隐性信息差」实证文献（节点 `A1`）— 待查**：本轮信息差调研聚焦于 `llms.txt`、Docs MCP 与搜索 API 等工具通道，尚未检索认知科学或组织研究中关于专家与常人隐性信息差（tacit knowledge）的一手实证。
3. **Agent 介入人类长期认知成长的纵向数据集（节点 `C3`、`C4`）— 空白候选（待查）**：现有研究多为数日至 3 个月窗口的短周期实验或观察，本轮未发现公开、结构化的 6–12 个月纵向自我记录或队列数据，用来检验「agent 补信息差 + 人类把关全局与定期无 AI 自检」能否压低技能退化与机械盖章。
4. **Lauren Tan 原始音视频与流行短句逐字出处（节点 `D1`）— 待核实**：未找到流行短句的单一原始出处，亦未打开 Matt Pocock × Lauren Tan 的原始访谈视频逐字核对，且搜索摘要提及的 Latent Space 对应期节目未能检索到。
5. **主流模型厂商读取 `llms.txt` 的官方原文与大样本采用复核（节点 `A2`）— 待查**：OpenAI、Anthropic 是否读取 `llms.txt` 及三大厂商开发者文档 `llms.txt` 入口均未打开官方原页；Gary Illyes 表态与 Google 2026-05 AI 优化指南仅见于二手摘要；SE Ranking 30 万域名研究（摘要称采用率 10.13%）缺乏已核实链接。
6. **Agent 搜索 API 的独立第三方评测（节点 `A2`）— 待查**：Tavily 与 Exa 的对比多源自厂商自述，Brave Search API / Serper 未打开核查，缺独立第三方检索质量与抗投毒基准。
7. **2026 下半年多起供应链与审批疲劳实证的一手公开链接（节点 `B5`、`D2`）— 待补核**：蓝图补丁提及的多起真实供应链事件（扩展市场缓存投毒、托管 MCP 越权波及客户项目、TrojanPony 仿冒技能、Snyk 技能注册表扫描原报告）及蓝图二手转引的 1,053 人审批疲劳实验、Compaction Cliff 论文原页，因缺少一手公开链接，未升级状态或未单列入主表，待补齐原链复核。
8. **2025–2026 预印本与新近会议论文的终版状态（节点 `B2`、`B3`、`B5`、`C2`、`D2`、`D4`）— 待定期复核**：含 `RS-B04` 未复核作者名，以及多篇 2026 arXiv 预印本的同行评审与正式发表状态，须在对外正式引用前再核对一次。
