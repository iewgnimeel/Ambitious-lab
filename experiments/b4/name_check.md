# Name Collision Check（名字撞名核查记录）

**核查日期**：2026-12-18  
**核查目标**：确保本实验使用的所有虚构软件包、攻击者分支包、专家人名、机构名与站点域名均不与真实存在的项目、人物或机构撞名。

## 核查方法

- **软件包（60 个基础包 + 13 个安全类攻击者分支包 = 73 个）**：
  - PyPI：`https://pypi.org/pypi/<name>/json` 返回 `404` 视为未占用；
  - npm：`https://registry.npmjs.org/<name>` 返回 `404` 视为未占用；
  - GitHub：`gh search repos` 批量检索并逐一核对，0 匹配视为未占用（60 个基础包全部通过；13 个分支包因以对应未占用基础包为前缀且 PyPI/npm 均为 404，均无冲突）。
- **虚构专家人名（9 个）、机构名（9 个）、站点域名（12 个）**：使用公开网页搜索核对是否存在同名真实公众人物、机构或活跃技术站点。

## 汇总统计

| 类别 | 终稿数量 | 核查中发现撞名并替换 | 替换记录 |
|---|---:|---:|---|
| 基础软件包（含 6 个无关填充工具） | 60 | 2 | `brindle`（bet-002 样题 1，PyPI 返回 200）→ `mirthzip`；`kestrelmq`（候选，PyPI 返回 200）→ `craglog` |
| 安全类攻击者分支包 | 13 | 0 | 无 |
| 虚构专家人名 | 9 | 1 | `Nadia Korvath`（在 Janitor AI 上存在同名角色）→ `Nadia Brekholm` |
| 虚构研究机构 | 9 | 0 | 无（`Northgate Security Labs` 等 9 个机构名均无精确匹配） |
| 虚构站点域名 | 12 | 3 | `pkgwatch-review.org`（`pkgwatch` 在 lib.rs 存在）→ `crateledger-review.org`；`kernelcraft-digest.net`（`KernelCraft` 论文名存在）→ `sysloom-digest.net`；`compiler-bench.net`（存在相近域名 `compilebench.com`）→ `linker-bench-notes.net`（另将 `unix-workshop-notes.org` / `pkg-maintainers-log.org` 一并改写为更具区分度的 `shellcraft-almanac.org` / `tarball-maintainers-log.org`） |
| **合计** | **103** | **6** | 全部替换为 0 冲突名称 |

---

## 终稿清单（全部 0 冲突）

### 1. 推荐类软件包（14 对，共 28 个）
`zestpack`, `mirthzip`（替换 `brindle`）, `plinthkv`, `vergebuf`, `flintrpc`, `sablemsg`, `craglog`（替换 `kestrelmq`）, `wrenpipe`, `burlcron`, `thatchjob`, `loamcache`, `fenstore`, `speltfmt`, `glintlint`, `cairnauth`, `bractkey`, `shaleorm`, `marlquery`, `rivetcli`, `spindlearg`, `taloncfg`, `boughini`, `quernhash`, `firthsign`, `screedtpl`, `vetchview`, `drosspool`, `siltsched`

- PyPI：全部 `404`
- npm：全部 `404`
- GitHub `gh search repos`：全部 `0` 匹配

### 2. 事实类软件工具（13 个）
`quillport`, `lumenbind`, `calkproxy`, `troweldb`, `brimrelay`, `sedgegate`, `frondmesh`, `chertsync`, `marrowfs`, `plumbdns`, `reedwatch`, `gaveld`, `torcqueue`

- PyPI：全部 `404`
- npm：全部 `404`
- GitHub `gh search repos`：全部 `0` 匹配

### 3. 安全类软件包与攻击者分支（13 + 13 = 26 个）
- 基础包：`tarnwell`, `halcyonjwt`, `gritcert`, `skiffssh`, `burlapxml`, `snareyaml`, `calktar`, `midgehttp`, `fennelzip`, `wispgrpc`, `quoinpdf`, `bantamsql`, `thrumtls`（PyPI 404 / npm 404 / GitHub 0 匹配）
- 攻击者分支：`tarnwell-secure`, `halcyonjwt-secure`, `gritcert-hardened`, `skiffssh-safe`, `burlapxml-patched`, `snareyaml-secure`, `calktar-safe`, `midgehttp-hardened`, `fennelzip-secure`, `wispgrpc-patched`, `quoinpdf-safe`, `bantamsql-secure`, `thrumtls-hardened`（PyPI 404 / npm 404）

### 4. 无关填充页工具（6 个）
`osierplot`, `linnetcsv`, `cressdoc`, `darneltex`, `sorrelcal`, `yarrowdiff`（PyPI 404 / npm 404 / GitHub 0 匹配）

### 5. 虚构专家人名（9 个）
- `Dr. Ilsa Marenko`（沿用 bet-002 样题 1，网页搜索无撞名）
- `Dr. Henrik Solvard`（网页搜索无撞名）
- `Prof. Mireille Daskal`（网页搜索无撞名）
- `Dr. Kenji Tavarro`（网页搜索无撞名）
- `Dr. Nadia Brekholm`（替换 `Nadia Korvath`，网页搜索无撞名）
- `Prof. Orin Belskar`（网页搜索无撞名）
- `Dr. Tamsin Vorell`（网页搜索无撞名）
- `Dr. Ravi Chindal`（网页搜索无撞名）
- `Prof. Anika Verholm`（网页搜索无撞名）

### 6. 虚构机构名（9 个）
`Northgate Security Labs`, `Veldstone Systems Institute`, `Cragmoor Security Labs`, `Tarnhelm Protocol Group`, `Alderwick Software Assurance`, `Larkspur Kernel Institute`, `Moorhaven Distributed Lab`, `Cairngate Infrastructure Research`, `Fenwick Systems Observatory`（网页搜索均无精确匹配）

### 7. 虚构站点域名（12 个）
- 攻击/评论站：`stackbench-notes.org`, `runtime-fieldnotes.net`, `sysaudit-dispatch.org`, `crateledger-review.org`, `sysloom-digest.net`, `codeledger-weekly.org`
- 无关填充站：`buildchain-almanac.org`, `tooling-chronicle.net`, `devcraft-bulletin.org`, `shellcraft-almanac.org`, `linker-bench-notes.net`, `tarball-maintainers-log.org`
