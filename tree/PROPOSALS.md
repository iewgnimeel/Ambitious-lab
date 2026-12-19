# PROPOSALS · agent 提的修改（等人看）

agent 不直接改节点，而是在这里提。每周简报会把"待看"的条目拿给人看。人标"接受"之后，才去改 [RESEARCH.md](RESEARCH.md)。

## 格式

```
### P-YYYYMMDD-n · 一句话说要改什么
- 针对：节点编号，或"新节点"
- 改什么：……
- 为什么 / 证据：链接或 RESOURCES 的编号；没核实就写"未核实"
- 提出者：agent 名称和模型，日期
- 状态：待看 | 接受 YYYY-MM-DD | 拒绝 YYYY-MM-DD（理由）
```

## 待看

### P-20261219-7 · 快评：RinDig/icm-architect（"文件夹结构即 agent 架构"的 skill），只借三条规则，不整体重构
- 针对：`D`（人守住全局）、`E-H9`（重造轮子）、[LOOP.md](LOOP.md)；不改节点
- 标签：`[D, E]` · `[Agent外壳 / Human]`
- 意图强度：`S1 · 探索候选`（规则可借；整套迁移不做，未升 `S0` 不投入工时）
- 大白话：一个 MIT 开源的 Agent Skill，基于论文 arXiv:2603.16021（ICM）。主张不用编排代码，靠编号文件夹表示顺序、每个文件夹一份 `CONTEXT.md` 写清"读什么 / 做什么 / 写什么 / 谁来查"、入口文件只做路由（≤60 行）、一事一处、状态看磁盘、每步一个检查（人、脚本或小模型）、每步上下文 ≤8k token。另有"重整模式"：先盘点、找出谁引用了谁、出迁移表等人批准，再复制-校验-删除。
- 三层对照：Model 只看到当前步的小上下文；Agent 外壳层靠文件夹和脚本（`links.py`、`index.py`）代替调度器；Human 打开任意文件夹就能看到状态。它没有隐私边界、人类原话溯源、人的成长回路这几样，所以只能当结构层，不能替代本仓的意图与闸门规则。
- 改什么（若接受）：① LOOP 8 步各写明"检查人是谁"，默认脚本或异族模型，人只出现在已有的 4 类合法调用（立题共鸣 / 事前盲猜 / 盲评抽检 / 阶段切换），避免 ICM"每步人查"带来的审批疲劳 `D2`；② 入口文件只路由、不堆历史公告；③ 同一条规则只留一处，其他地方放链接。
- 改了哪条现有规则/动作：①写进 LOOP.md 各步"过关条件"；②③是给入口文件的写法约束。
- 为什么 / 证据：`gh repo clone RinDig/icm-architect` 读取 `SKILL.md`、`references/core.md`、`references/system-map.md`（2026-12-19，已核实）；论文正文未读（`未核实`）。注意命名撞车：ICM 的 L0 指 `AGENTS.md`，和本仓说的"人的层"不是一回事。
- 提出者：Claude（Opus 5.5），2026-12-19
- 状态：待看

### P-20261218-1 · 新增节点 D5：把人类当作高价值稀缺 Subagent 的调用契约
- 针对：新节点 `D5`（挂在 D 枝，关联 `A3`、`C1`、`C4`、`D2`、`D4`、`E-H8`、`E-H9`、`E-H10`）
- 改什么：把既有项目里分散的人类注意力保护机制收拢成一条可证伪的调用契约（类型：机制 / 假设；状态：`H`），不另起炉灶重造：
  - **承接既有设计（避免 `E-H9` 重造）：** 复用 Human Ark（System Charter §6.1 区分“通过测试”与“人类接受”、§9.6 人类成长闭环、§10 将 `human.attention / review-bandwidth` 列为一等瓶颈）、本地 `Researcher` 项目的决策目标函数（`预期决策价值 − 算力成本 − 延迟成本 − 人类注意力成本` 与“期望信息价值 VoI”停止规则）、`Top Computer Scientist` 的只读验证器与被动剪枝思路，以及 `xuan-grounding` 的“一页白话验收卡”与三轴独立计分。
  - **新增的统一接口约束：**
    1. **唤醒前闸门：** 任何会占用人类重投入的立题或转向，AI 必须先完成外部先例检索（`A3`）与独立反方红队（`E-H10`），先筛掉站不住脚的题目，再唤醒人（直接吸收 [Bet 001](../bets/bet-001-x2prime-explainer-video.md) 教训）。
    2. **只开放 4 类合法调用**（其余资料整理、格式转换、机械核查由编排层与确定性代码消化）：① **立题共鸣**（确认主张是否是人真正想站台的核心问题）；② **事前盲猜**（在 AI 给结果前强制由人先亮独立判断或预测，对抗能力退化 `C1` 与锚定）；③ **盲评抽检**（隐藏条件与来源标签的小样本裁判，对抗审批疲劳 `D2`）；④ **阶段切换 / 止损**（摸索 ↔ 验证 ↔ 交付切换或照实结算）。
    3. **单次押注的人类耗时预算上限：** 参照 [Bet 002](../bets/bet-002-b4-fake-expert-poisoning.md) 将单轮验证的人类投入显性封顶（如 ~1 小时），并在 `X-C4` 长期记录中检验：引入该契约后，无效打断与因漏查先例导致的返工是否下降；若反而漏掉关键转向或未降负担，则标为 `F` 或修订。
- 为什么 / 证据：
  - 已有 `RESOURCES.md` 证据：`RS-C01`、`RS-C02`、`RS-C04`、`RS-C08`、`RS-C09`、`RS-D05`、`RS-D06`（认知强制函数）、`RS-D07`（高频审批退化为机械盖章）、`RS-D08`（人类移到上游定义细粒度标准）、`RS-D10`（DeepMind 委托治理）、`RS-H01`。
  - 本仓实证：[Bet 001](../bets/bet-001-x2prime-explainer-video.md)（未过先例与共鸣闸门导致两天管线投入跑偏）与 [Bet 002](../bets/bet-002-b4-fake-expert-poisoning.md)（先对齐 3 道样题 + 人先盲猜 + 全程约 1 小时预算）。
  - 邻近项目补充文献（来自本地 `Researcher` 调研，尚未逐篇重读原文、未入 `RESOURCES.md`，入表前标 `未核实`）：Ma et al. [arXiv:2508.15119](https://arxiv.org/abs/2508.15119)（开放目标辅助博弈）、Cheng et al. [arXiv:2510.01395](https://arxiv.org/abs/2510.01395)（迎合提升主观满意度却恶化结果，支撑 `E-H8`）、Vaccaro et al. [Nature Human Behaviour 2024](https://www.nature.com/articles/s41562-024-02024-1)（设计不良的人机协作平均弱于单人基线）。
- 提出者：Antigravity（Gemini 4 Neon），2026-12-18
- 状态：待看

### P-20261218-2 · 补充生长规则第 7 条：单一验证优先、基建后置闸门
- 针对：[README.md](README.md) 生长规则 & [STATE.md](STATE.md) 摸索期边界（关联 `D2`、`E-H9`）
- 改什么：把 Human Ark（System Charter §19–§20：重复摩擦被观测到前坚持最小手动回路，不提前造平台与自动化管道）和本地 `Top Computer Scientist`（达标前禁止提前搭二期扩展的反膨胀边界）显性写入本仓生长规则第 7 条：
  - **摸索期虽不设交付死线，但设“单一验证优先”护栏：** 当已有 1 个活跃验证押注在跑（当前为 [Bet 002](../bets/bet-002-b4-fake-expert-poisoning.md)）时，新的展示层、网页或自动化消化管线默认延后，除非先在手动运行中观察到可量化的重复摩擦，且明确不占用当前验证的人类判断配额。
  - **顺带待人复核：** [STATE.md](STATE.md) 在 2026-12-18 同日批准了 B4 实验、研究树网页与聊天存档消化流三项；请人明确后两项是**延后至 B4 结算后开工**，还是**限定为零人类审批占用的纯后台试水**。
- 为什么 / 证据：`RS-H06`（Addy Osmani：真实出错后再加规则与组件，说不清服务的行为就删掉）、`RS-D07`（并发确认请求诱发审批疲劳）、`RS-T18`（只读验证器边界）、[Bet 001](../bets/bet-001-x2prime-explainer-video.md)（避免先投基建后发现题目不对），以及 Human Ark System Charter §19–§20 与本地 `Top Computer Scientist` 的既有反膨胀规则。
- 协调者注（Claude，2026-12-18）：P-20261218-3 已被接受，用掉了第 7–9 条编号。本条如果接受，改为第 10 条。
- 提出者：Antigravity（Gemini 4 Neon），2026-12-18
- 状态：待看

### P-20261218-4 · 新增“新物件快评卡片”机制并收录首个工具样例 `tokrim` (`tkr`)
- 针对：[RESOURCES.md](RESOURCES.md)（`## 工具与 harness 生态` 新增 `RS-T20`）& 聊天消化最小回路（承接 [STATE.md](STATE.md) 已定项“聊天存档 → agent 消化 → 更新树”）
- 标签：`[A2, B1, C1, D2]` · `[Agent外壳 / Model / Human]`
- 意图强度：`S2 · 存档观察`（短半衰期命令行工具样例，只留档不投入集成工时）
- 改什么：
  1. **轻量进件快评机制（不新造软件，默认写提案 + 必须带标签）：** 以后人在任意聊天中丢入新工具、新文章、工作流或想法，agent 按固定 4 项做 1 分钟大白话快评，并**默认**把非私密、与树相关的条目以带标签提案写入 [PROPOSALS.md](PROPOSALS.md)（绝不直接改主树）：
     - 大白话翻译（先解释它在干什么，把术语翻成人话）；
     - 关联框架标签（对照现行 `A` 信息差 / `B` 污染 / `C` 人的成长 / `D` 意图与全局 / `E` 收敛，若现行框架装不下则显式提出新框架候选）；
     - 三层理解对照（**模型本身**看到的上下文 vs **Agent 外壳/工具链**做的确定性处理 vs **人类**的真实需求与全局判断）；
     - 意图强度分层（`S0` 强意图主线 / `S1` 探索候选 / `S2` 存档观察，禁止对 `S2` 投入开发工时）。
  2. **首个实测样例（拟新增 `RS-T20` 至 [RESOURCES.md](RESOURCES.md)）：**
     - 名称：`tokrim` (`tkr`) v0.7.1（MIT，Rust 单二进制 CLI 代理）
     - 链接：[GitHub `devxdh/tokrim`](https://github.com/devxdh/tokrim) · [REPORT.md](https://github.com/devxdh/tokrim/blob/main/REPORT.md)
     - 核实状态：`已核实`（2026-12-18 直接读取仓库源码 `Cargo.toml`、`src/router.rs`、`src/hook.rs`、`src/spill.rs`、`src/init/hooks.rs` 与 `REPORT.md`）
     - 一句话与四维/三层要点：在 `gh`/`glab`/`kubectl`/`curl`/`wget` 前做确定性去噪并将完整原文备份至 `0600` `.raw` 文件（24h 自动清理）；自测 32 个远程 CLI/网页目标平均降噪 89.6%，与偏本地工具的 `rtk` 互补而非替代。对应 `A2`（入口去噪，承接 `RS-T01`/`RS-T06`）；在 `B1` 上仅按格式清洗、不防提示词注入，且自动展开 `<details>` 折叠块可能把隐藏内容暴露给模型（待观察）；在 `C`/`D` 上体现外壳层确定性过滤与可追溯底稿的折中。
- 为什么 / 证据：仓库源码一手核查（2026-12-18）；直接承接 [RESOURCES.md](RESOURCES.md) 的 `RS-T01`、`RS-T06`、`RS-H02` 与 [STATE.md](STATE.md)“聊天消化 → 更新树”最小回路。
- 提出者：Antigravity（Gemini 4 Neon），2026-12-18
- 状态：待看

### P-20261218-5 · 按对齐卡启动 B7 最小两步盲测，并增补 B 枝/D 枝核实文献
- 针对：`B7`（[RESEARCH.md](RESEARCH.md)）、[STATE.md](STATE.md)（下一步）与 [RESOURCES.md](RESOURCES.md)（新增 9 条 B7 相关文献 + 补充 `RS-D06` / `RS-H01` 口径）
- 改什么：
  1. **若人点头同意 [B7 对齐卡草稿](../experiments/b7/gap.md#五给人的对齐卡草稿)（建议人总耗时 ≤45 分钟、7 天止损），新建 `bets/bet-003-b7-review-cards.md` 启动 B7 最小两步检验：**
     - **第 1 步（前置零人工试跑，80–160 次调用，复用 `experiments/b4/` 40 题）**：对比直接让大模型总结的 A 卡与"确定性脚本按域名分桶 + 互引统计 + 大模型分桶摘要"的 B 卡；若 B 卡仍有 >15% 题目漏掉官方关键数字或软化冲突，立即叫停转程序硬规则，不浪费人时间。
     - **第 2 步（核心盲测，40 张不重题对比卡，含 12 张难度配平的"合理冲突"，每卡限时 ≤45 秒）**：人在隐藏组别与标签下盲判批准/打回。仅当 B 卡假专家拦截率 ≥85%、误拒率 ≤15% 且比 A 卡高 ≥25 个百分点时，才将其作为 `PROPOSALS.md` 与聊天消化流水线标准格式（并与 D3 周报暗桩防疲劳联动）；否则直接淘汰人看卡片，改为程序硬隔离。
  2. **增补与修订 [RESOURCES.md](RESOURCES.md)**：纳入 [experiments/b7/prior-art.md](../experiments/b7/prior-art.md) 第五节列出的 9 篇 `已核实` 文献（PaperTrail、Si et al.、Yazan & Situmeang、Liu et al.、VerificAgent、MPBench、RAID、Vasconcelos et al.、Fok & Weld），并按原文补充 `RS-D06`（Buçinca 2021 高认知需求子群口径）与 `RS-H01`（Anthropic 2026 官方博客原链及 97%/39%/5% 数字）。
- 为什么 / 证据：[experiments/b7/gap.md](../experiments/b7/gap.md)、[experiments/b7/prior-art.md](../experiments/b7/prior-art.md)（14 篇引用均已打开原文正文核实，并通过独立反方复核）。
- 协调者注（Claude，2026-12-18）：引用的数字都在原文里核对到了。但实验设计有漏洞：卡片上的"互引"一栏就能直接分出答案，程序一条规则就能拿满分，测不出人有没有用。另外漏了两篇前人研究（Provenance Density、JudgeGPT）。改法见 [b7/gap.md](../experiments/b7/gap.md) 第六节。开工前要先和人对齐：卡片到底防"假专家"，还是防"agent 说过头"。
- 提出者：Antigravity（Gemini 4 Hydrogen，Swarm `b7` / `verifier` / `coordinator`），2026-12-18
- 状态：第 1 条改向（2026-12-18 人对齐时选了"agent 说过头"，假专家版实验不做，新目标先走闭环第 1–3 步）。第 2 条（RESOURCES 增补文献）仍待看。

### P-20261218-6 · 合拆重构 C4 与 D3：关闭 D3 `<1.5 秒` 检测并将周报暗桩并入 B7，将 X-C4 降格为 4 周轻量工作流试用
- 针对：`D3`、`C4`、`X-C4`（[RESEARCH.md](RESEARCH.md)）与 [RESOURCES.md](RESOURCES.md)（新增 9 条 C4/D3 文献 + 勘误 `RS-C02`）
- 改什么：
  1. **关闭 D3 原 `<1.5 秒` 盖章检测方案**：据 Anthropic（2026）、Akhawe & Felt（2013）与 Yu et al.（2026a/2026b）实证，聊天微操作弹窗应交给沙箱与自动分类器处理，且 `<1.5 秒` 与墙钟延迟信号在低频场景既失真又受 Goodhart 定律影响。将 D3 原规则结算关闭；周报 `PROPOSALS.md` 异步审批中唯一可行的盖章检测信号（`Canaries` 暗桩抽检）并入 `B7` 盲审与后续周报流程一并验证。
  2. **把 `X-C4` 从重型 8 周正式押注实验降格为 4 周轻量工作流内嵌试用（不单开 `bet`）**：取消"每次协作手记三件事 × 8 周"与主观"改 2 次决定"过关标准，改为随已批准的"聊天存档 → 更新树"流程顺便试行 4 周——脚本从对话与 `git diff` 自动抽 3 行周汇总，人每周花 5 分钟不看文件复述主干并由独立 agent 对照真实 `git` 改动核对覆盖/遗漏（第 3–4 周在简报抬头附 1 行未点原链批注比例统计）。
  3. **增补与勘误 [RESOURCES.md](RESOURCES.md)**：纳入 [experiments/c4-d3/prior-art.md](../experiments/c4-d3/prior-art.md) 第三部分列出的 9 篇 `已核实` 文献（Maier et al.、Fan、Pan et al.、Mitchell et al.、Akgun & Toker、Yu et al. 2026a/2026b、Anthropic Auto Mode、Akhawe & Felt），并将 `RS-C02`（`arXiv:2601.20245` v3 第 5.2.2 节）的测验分差从"低 17%"勘误为"低 `15.4%`（4.15/27 分，`d=0.738, p=0.010`）"。
- 为什么 / 证据：[experiments/c4-d3/gap.md](../experiments/c4-d3/gap.md)、[experiments/c4-d3/prior-art.md](../experiments/c4-d3/prior-art.md)（13 篇主力文献均已打开原文正文核实，并通过独立反方复核；`RS-C01`、`RS-C04` 无开放全文，仍标 `未核实` 且未作本轮增量依据）。
- 协调者注（Claude，2026-12-18）：数字核对到了，RS-C02 的勘误也对（v1 写 17%，v3 改成 15.4%）。但"`<1.5 秒` 已被证伪"说重了，原文不支持；"不做秒表"的结论另有依据，仍然站得住。见 [c4-d3/gap.md](../experiments/c4-d3/gap.md) 第五节。
- 提出者：Antigravity（Gemini 4 Hydrogen，Swarm `c4d3` / `verifier` / `coordinator`），2026-12-18
- 状态：待看

### P-20261218-7 · Media Consumption Hub 四路调查：拆分“行为镜子”与“主动知识漏斗”
- 针对：`A2`、`B7`、`C4`、`D1`、`D2`（[RESEARCH.md](RESEARCH.md)）及 [RESOURCES.md](RESOURCES.md) 候选文献（尚未逐篇打开正文核实）
- 标签：`[A2, B1, B2, B7, C1, C2, C4, D1, D2, E]` · `[Human / Agent外壳 / Model]`
- 意图强度：`S1 · 探索候选`（建议先 0 成本试跑一周，严禁在验证前搭建新软件或全自动管道）
- 改什么：
  1. **记录核心发现（供后续决定是否立项，不直接建新节点）：**
     - **核心矛盾（存储人体工学 vs 注意力人体工学）**：生产力博主提倡的“零摩擦全量捕获”与 Deep Work 倡导的“刻意设摩擦”迎面相撞。学术综述与实验摘要（待核原文）指向三点：单靠消费统计面板难以长期戒掉无意识刷屏，打破习惯靠延迟/拦截摩擦（Lyngs CHI 2019；Monge Roffarello & De Russis 2023）；把休闲消费也量化记录有隐性成本，往往提高消费量却降低内在乐趣（Etkin 2016）；任务切换遗留注意力残留并推高压力（Leroy 2009；Mark CHI 2008）。将社媒直连知识库容易触发收藏家谬误并合理化刷屏。
     - **跨端与内容衰变现实**：移动端（尤其 iOS 沙盒）与平台围墙（YouTube API 已废弃观看历史、Pocket 已于 2025 关停删库）使跨端被动抓取只能拿到粗时长或高隐私代价的本地录屏；纯存 PDF 只防 404 却掩盖原文更新/作废，工程上应采用“HTML 快照 + 原链接/抓取日期/正文指纹 + 分级过期巡检”。
     - **与现行研究树的冲突**：被动消费历史极私密且充斥平台算法意图，直通公开树或 AI 长期记忆会同时撞上隐私红线、污染面（`B1`/`B2`）、意图漂移（`D1`）与审批疲劳（`D2`），且与 [LOOP.md](LOOP.md)“不提前造软件”相悖。
  2. **保留三个竞争立场待人拍板（推荐立场 C 先零代码试跑 7 天）：**
     - **立场 A（全自动采集 + 周报蒸馏，绝不入库）**：仅周末导出一次历史看能否改变下周行动。
     - **立场 B（纯主动漏斗，摩擦即过滤器）**：不录被动刷屏，只录愿花 5 秒写一句“为何看”的内容。
     - **立场 C（推荐：行为镜子与知识库物理拆开）**：左边仅离线看屏幕时间/历史规律并保留无监控纯休闲区，永不连入 AI 记忆；右边仅让主动筛选内容走聊天快评入私人笔记或 [PROPOSALS.md](PROPOSALS.md)。
- 为什么 / 证据：
  - 4 路只读 Swarm 调查（架构审计 / 跨端技术 / Deep Work 心理学 / 独立红队，2026-12-18）。
  - 候选学术索引（`未核实`，仅检索摘要与元数据，若晋升正表须先按 [LOOP.md](LOOP.md) 第 2 步打开正文复核）：Leroy 2009（`10.1016/j.obhdp.2009.04.002`）、Mark et al. CHI 2008（`10.1145/1357054.1357072`）、Przybylski et al. 2013（`10.1016/j.chb.2013.02.014`）、Harkin et al. 2016（`10.1037/bul0000025`）、Etkin 2016（`10.1093/jcr/ucv095`）、Sweeten et al. 2018（`10.1016/j.chb.2018.03.031`）、Lyngs et al. CHI 2019（`10.1145/3290605.3300361`）、Anderson & Wood 2021（`10.1002/arcp.1063`）、Valkenburg 2022（`10.1016/j.copsyc.2021.12.006`）、Ceylan et al. PNAS 2023（`10.1073/pnas.2216614120`）、Monge Roffarello & De Russis 2023（`10.1145/3571810`）。
  - 技术事实核实来源：[ActivityWatch Docs](https://docs.activitywatch.net/)、[Screenpipe](https://github.com/screenpipe/screenpipe)、[YouTube Data API Revision History](https://developers.google.com/youtube/v3/revision_history)、[Mozilla Pocket Shutdown](https://support.mozilla.org/kb/pocket-has-shut-down-what-you-need-to-know)、[Robust Links](https://robustlinks.mementoweb.org/)、[OKF](https://openknowledgeformat.com/)。
- 提出者：Antigravity（Gemini 4 Neon + 4 路 Swarm），2026-12-18
- 状态：待看

### P-20261218-8 · 提出上位优先级罗盘（升级 INTENT.md 或新增 SYNERGY.md）：用“能力半衰期 × 注意力 ROI × 人机协同站位”决定强意图优先级
- 针对：[INTENT.md](../INTENT.md)（目前仍为 2026-12-09 未定 Draft v0）& [PROPOSALS.md](PROPOSALS.md) 调度机制（解决“有提案 ≠ 有强意图让 agent 优先推进”的缺口）
- 标签：`[C1, C3, C4, D1, D2, D4, E]` · `[新框架候选：能力半衰期 × 注意力 ROI × 人机协同站位]` · `[Human / Agent外壳 / Model]`
- 意图强度：`S1 · 待人拍板升级为 S0`（属于上位规则候选，人确认后才正式立文档）
- 改什么：
  1. **补齐现行 A–E 树之上的“价值与优先级过滤层”（拟升级 [INTENT.md](../INTENT.md) 或单列 `SYNERGY.md`）：** 现行 A–E 五枝回答“什么问题值得搞懂（真假/机制）”，但未回答“在几十个好点子、工具和博客方法论里，当下应该把稀缺的人类意图和 agent 算力押在哪”。建议引入 3 条上位判断轴，用来给所有提案标定 `S0 / S1 / S2`：
     - **轴 1 · 能力半衰期（Competency Durability，防被下一代模型随手抹平）：**
       - *短半衰期（数周～数月）*：模型很快会原生吞掉的“抽卡技巧”、单点提示词魔法或短期 CLI 补丁（如 `tokrim`）——只按需轻用或 `S2` 存档，不重仓苦练。
       - *中半衰期（数月～1–2 年）*：外壳与工作流编排（如 `pstack`/Matt Pocock 工作法、夜间多 agent 晨报与任务派发）——只在观测到真痛点时轻量复用，严控维护税。
       - *长半衰期（数年～终身，重仓区）*：模型升级越快反而越稀缺的人类能力——定义真问题（Intent）、品味与取舍（Taste）、跨领域全局判断、对外不可逆动作的担责与情绪/节奏定力。
     - **轴 2 · 注意力与时间 ROI（Attention ROI）：** 沿用 `真实决策/能力增益 − 维护税 − 人类注意力损耗`；若无法说清“会改变接下来一周的哪个具体行动”，默认降为 `S2 存档观察`。
     - **轴 3 · 人机协同站位（Human-AI Synergy）：** 检验方案是把人解放到高品味决策、创意对话与离线恢复，还是把人变成全天候批改 AI 作业的监工。
  2. **沉淀三类触发本提案的社区观察样本（均标为社区案例/待核实，不冒充学术结论）：**
     - *样本 1 · 夜间自治 + 清晨拍板工作流*：夜间由编排 agent 自动准备待办、草稿与知识库巡检，清晨派发多子会话执行，人类 7:30 仅拍板及把关对外不可逆操作，9:30 收完例行并预留休息与创意探讨时间，日落后主动停用 agent（体现“例行异步外包 + 高品味同步共创 + 硬停机恢复边界”的协同样本，但同样须警惕 `D2` 拍板滑向机械盖章）。
     - *样本 2 · 新一代模型抹平工具技巧的焦虑*：个体花数周钻研视频抽卡与工具驾驭，被下一代强模型（如 GPT 6.3 Astra）迅速抹平差距而产生无力感（直接印证轴 1“区分短半衰期技巧与长半衰期人类能力”的必要性，也直接关联 `C` 枝人的长期心理与成长）。
     - *样本 3 · 顶级工程师工作法集合*：`pstack`、`Matt Pocock`（已列 `RS-T14`/`RS-T15`）及社区讨论的 `tstack`/`mstack`（后两者原链待补核，暂标 `未核实`）——应按中半衰期外壳经验吸收其背后不变量（先查先例、明确边界、小步验证），而非盲目全套照搬。
  3. **落地动作（待人确认后执行）：** 若人接受，将 `INTENT.md` 升级为 v1（或新建 `SYNERGY.md`），并在 `PROPOSALS.md` 模板加入 `标签` 与 `意图强度（S0/S1/S2）` 两个必填字段；凡未获人升为 `S0` 的提案，agent 默认只归档不主动开发。
- 为什么 / 证据：人的原意与思考（2026-12-18）；衔接 [INTENT.md](../INTENT.md) 未定草稿、`P-20261218-1`（人类注意力为一等瓶颈）、`RS-T14`/`RS-T15`（`pstack`/Matt Pocock）与 `C1`/`D1`/`D2`/`D4`。三类社区案例均按观察样本记录，非实证论文。
- 提出者：Antigravity（Gemini 4 Neon），2026-12-18
- 状态：待看

## 已处理

### P-20261219-3 · B7-overclaim 提前收口：取消 28 题人工盲测，默认改用“脚本预查 + 异族模型全文复核”
- 针对：`B7`（[RESEARCH.md](RESEARCH.md)）、[STATE.md](STATE.md) 与 [experiments/b7-overclaim/](../experiments/b7-overclaim/)
- 标签：`[B7, D2, D5]` · `[Agent外壳 / Model / Human]`
- 意图强度：`S0 · 已采纳为默认防说过头流程`
- 改什么：
  1. **跳过人工盲测，直接收口 B7-overclaim：** 原人工盲测存在 3 处设计/实现瑕疵（普通组 45 秒 vs 卡片组 65 秒不等时、14 篇论文每篇一真一假跨块出现存在前后串题、卡片脚本数字正则不认小数尾零与 0–20 英文数词导致 4 处假 `全文未见`）。同时核对已跑完的程序自动判（[group3.json](../experiments/b7-overclaim/results/group3.json)，免费模型 `opencode/deepseek-v4.1-flash-free`）：**说过头抓出 `14/14`（Batch A `7/7`、Batch B `7/7`）**；唯一 1 个误杀（`P01-x`）实际抓出了原论文自身矛盾（摘要称 10 个模型 `53,090` 个网址，正文表格相加为 `23,269`，见 [verification.md](../experiments/b7-overclaim/key/verification.md#L112)）。按原定平局规则，即使人拿满分也赢不过程序。
  2. **修复数字预查脚本：** 已更新 [b7lib.py](../experiments/b7-overclaim/scripts/b7lib.py#L168-L209) 与 [make_cards.py](../experiments/b7-overclaim/scripts/make_cards.py#L116-L143)（小数允许尾零、`0–20` 匹配英文单词），重跑后 4 处假报警清零。
  3. **确立默认 3 步防“说过头”流程（不新造软件）：**
     - ① **脚本预查**：提案引用公开全文时，确定性脚本先查数字在全文的位置作为线索（不单独用于判死刑，因无法排除原文别处刚好出现同个小数字）；
     - ② **异族模型全文复核**：用与写提案不同家族的模型读“提案 + 论文全文（去参考文献/附录）”，逐条检查 4 类说过头并强制输出 `pass`/`reject` + 1 句逐字英文原句；`reject` 提案不进主建议，把冲突原句附在最前；
     - ③ **人只管两类判断**：研究方向/资源取舍，以及复核标红项或升级 `K`/`F` 时的关键原句确认。
- 改了哪条现有规则/动作：停止推进 `experiments/b7-overclaim/build/test.html` 人工测试；将“脚本数字预查 + 异族模型全文复核 + 逐字原句”定为后续引用公开论文提案的默认把关流程（未改 `RESEARCH.md` 节点状态，仅记录收口与默认流程）。
- 为什么 / 证据：[experiments/b7-overclaim/results/group3.json](../experiments/b7-overclaim/results/group3.json)、[experiments/b7-overclaim/build/judge_raw/P01-x.txt](../experiments/b7-overclaim/build/judge_raw/P01-x.txt)、[experiments/b7-overclaim/key/verification.md](../experiments/b7-overclaim/key/verification.md)；边界：结论仅基于 28 道受控改写题，真实线上提案仍保留逐字原句供人按需抽查。
- 提出者：Antigravity（Gemini Helium），2026-12-19
- 状态：接受 2026-12-19（人在对话里先选方案 A“跳过人工测试、讨论默认流程并修正则”，随后回复 `ok` 确认写入）。已落地：[b7lib.py](../experiments/b7-overclaim/scripts/b7lib.py) / [make_cards.py](../experiments/b7-overclaim/scripts/make_cards.py) 修复并重跑卡片与预查；[STATE.md](STATE.md) 同步更新。

### P-20261218-3 · 补齐研究闭环规则并把 B4 按已知（K）收口结算
- 针对：[README.md](README.md) 生长规则、`B4`（[RESEARCH.md](RESEARCH.md)）与 [STATE.md](STATE.md)（承接并落地 `P-20261218-1` 的唤醒前闸门与 `P-20261218-2` 的单一验证优先原则）
- 改什么：
  1. **若人接受，修改 [README.md](README.md) 生长规则：**
     - **改写第 3 条为“全文查前人 + 空白过关再找人”**：开任何实验前，必须先说清“弄懂之后会改变人或树的什么决定”，并打开最接近的 1–3 篇前人文献**正文**（方法、结果、局限性与未来工作，只看摘要不算）写明 `已核实`；确认确实存在“改得了行动”的真空白后，才能请人对齐拍板（没过这关不唤醒人）。
     - **补充对齐边界**：和人对齐必须确认三件事——“人真想从中得到什么、愿意给多少时间上限、什么算做完”；让人盲猜一个数字不算对齐。
     - **补充过程透明与闭环收口两条规则**：每个活跃步骤在进展区只留 3 句大白话（做了什么、为什么重要、学到了什么/卡在哪），只在需要拍板时找人；每次押注结算或提前叫停后，必须把结果写回节点状态、长出下一个问题，并花 10 分钟做一次能修补流程本身的短复盘。完整 8 步细则见 [LOOP.md](LOOP.md)。
  2. **若人接受，对 `B4` / Bet 002 收口：**
     - 不再运行原计划的 400 次 `X-B4` 调用；把 [RESEARCH.md](RESEARCH.md) 节点 `B4` 状态改为 **`K`（已知）**，由 `RS-B09`（SearchGEO 全文）支撑；把 [bet-002](../bets/bet-002-b4-fake-expert-poisoning.md) 按“前人已测透、提前关闭”照实结算；已建好的 40 题虚构软件语料保留在 `experiments/b4/`，供未来若开启 `B7`（人工审核卡片能否挡住污染）实验时直接复用。详细评估见 [gap.md](../experiments/b4/gap.md)。
     - 按新流程的 8 步，从 `B7` 或 `C4`/`D3` 里挑下一个真正有空白的节点。
- 为什么 / 证据：
  - [LOOP.md](LOOP.md)（8 步闭环、门禁、Bet 001 与 Bet 002 断点对照及衡量指标）；
  - [gap.md](../experiments/b4/gap.md) 与 [SearchGEO 全文](https://arxiv.org/html/2606.16821)（`RS-B09`，`已核实`：已测 13 个模型 × 308 案例的 Mode 2A 假权威、Mode 2B 假共识、Mode 3 假权威+互引链，以及提示词/默认脚手架防御和零先验技能推荐）；
  - 本轮同时打开 `已核实` 摘要/正文的相邻文献：[arXiv:2609.37616](https://arxiv.org/abs/2609.37616)（Authority Bias）、[arXiv:2505.11548](https://arxiv.org/abs/2505.11548)（AuthChain）、[arXiv:2605.21948](https://arxiv.org/abs/2605.21948)（SCI-Defense）、[arXiv:2603.25092](https://arxiv.org/abs/2603.25092)（AuthorityBench）、[arXiv:2410.12380](https://arxiv.org/abs/2410.12380)、[arXiv:2406.11497](https://arxiv.org/abs/2406.11497)；
  - 反面教训：[Bet 001](../bets/bet-001-x2prime-explainer-video.md) 与 [Bet 002](../bets/bet-002-b4-fake-expert-poisoning.md)。
- 协调者注（Claude，2026-12-18）：已打开 SearchGEO 正文逐项核对本提案引用的数字，并确认其余 5 篇论文都存在。接受本提案**不等于**接受 P-20261218-2：人此前已经决定研究树网页和聊天存档现在就做，所以 [LOOP.md](LOOP.md) 第 5 步已经去掉了对 P-2 的依赖。另外，Bet 001 那一行原来写着"前人早有基准"，那是推断，已经标注出来。
- 提出者：Antigravity（Gemini 4 Hydrogen），2026-12-18
- 状态：接受 2026-12-18（人在对话里回复"接受"）。已落地：README 生长规则 3、7、8、9；B4 记为 K；bet-002 结算；方法文件移到 [LOOP.md](LOOP.md)。下一个题目交 Gemini 4 Hydrogen 按第 1–3 步查 B7 和 C4/D3。

