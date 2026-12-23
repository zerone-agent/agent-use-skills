<p align="center">
  <a href="https://github.com/zerone-agent/agent-use-skills">
    <img alt="AgentUse Skills" src="resources/agent-use.jpg"/>
  </a>
</p>

# AgentUse Skills - 精选 AI 技能库

[English](README.md) | 中文

[![Last Updated](https://img.shields.io/badge/updated-Mar%202026-blue.svg)]()
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING-zh.md)

> **AgentUse Skills** 为 AI Agent 提供了一套**可复用、可标准化的程序化知识**。

我们对现有的 AI Skill 进行了深度整理，提供了最为便捷的安装教程，并针对主流的 Agent 框架（如 Claude Code, Cursor, OpenCode 等）进行了性能增强与兼容性验证，确保每个技能都能“开箱即用”。

### ✨ 核心优势

- **深度精选与整理**：不仅仅是收集，我们对每个技能的功能、提示词和脚本进行了标准化重构。
- **便捷安装体验**：提供一键式安装脚本与详细的配置文档，大幅降低使用门槛。
- **框架增强与验证**：针对不同的 Agent 框架进行了针对调优，并经过严格的自动化测试验证其稳定性。
- **渐进式加载架构**：采用高效的元数据发现机制，确保在拥有海量技能的同时，不浪费 Agent 的上下文窗口。
- **[Agent-Ready 认证计划](agent-ready/README-zh.md)**：专门为软件厂商提供的认证计划，通过标准化 API 与验证集成，填补传统软件与 AI Agent 生态系统之间的鸿沟。

## 🚀 快速开始

### 支持的框架

AgentUse Skills 支持以下 AI Agent 框架：

- **Claude Code**
- **Codex**
- **Cursor**
- **OpenCode**
- **OpenClaw**
- **Qoder**
- **Zerone**
- **InsightFlow**

每个框架都有其独立的技能加载机制。请参考各技能目录下的安装指南获取具体框架的操作说明。

## 👑 Agent-Ready SKILLs

> [Agent-Ready](agent-ready/README-zh.md) 是一项认证计划，确保技能和软件能够与 AI Agent 平台无缝协作。

| 技能名称 | 描述 | 状态 |
| :--- | :--- | :--- |
| **[skill-market](agent-ready/zh/skill-market.md)** | 从 Zerone Skill Market 自动发现并安装专业 Agent 技能。 | 👑 已认证 |
| **[zhub-management](agent-ready/zh/zhub-management.md)** | 通过 `zhub` CLI 管理 Zerone Hub 资源（Agent、Skill、Tool、MCP、Provider+Model），覆盖完整增删改查与部署生命周期。 | 👑 已认证 |
| **[jev-router](agent-ready/zh/jev-router.md)** | 通过 `jev-router` CLI 与 Docker Compose 部署、配置和检查 Jev Model Router，覆盖 Provider、模型卡片、路由偏好与连接测试。 | 👑 已认证 |
| **[Obsidian](agent-ready/zh/obsidian-cli.md)** | 知识库管理软件，Obsidian 1.12 引入官方 CLI，支持语义搜索、图谱查询与日志管理，Token 消耗减少高达 70,000 倍。 | 👑 已认证 |
| **[OfficeCLI](agent-ready/zh/officecli.md)** | 全球首个专为 AI 智能体设计的 Office 套件，一条命令即可创建、读取、编辑和渲染 Word、Excel、PowerPoint 文档。 | 👑 已认证 |
| **[OpenCLI](agent-ready/zh/opencli.md)** | CLI 工具库，将网站和应用转化为确定性接口，包含 87+ 适配器、浏览器直控能力，运行时零 LLM 成本。 | 👑 已认证 |
| **[ego-browser](agent-ready/zh/ego-browser.md)** | ego(lite)（为人与 AI Agent 共同设计的 Chromium 浏览器）的浏览器自动化技能——Agent 复用已登录会话，在隔离 Space 中执行网页任务。 | 👑 已认证 |
| **[feishu-cli](agent-ready/zh/feishu-cli.md)** | 飞书官方 CLI 配套 26 个 AI Agent Skills、200+ 命令覆盖 18 个业务域——Bot/User 双身份、钥匙串凭证存储、经真实 Agent 实测的三层命令体系。 | 👑 已认证 |

## 🎯 SKILL 列表

> 技能库正在加速整理中，更多高质量技能即将上线！

### 文档与办公

| 技能名称 | 描述 | 状态 |
| :--- | :--- | :--- |
| **[minimax-skills](awesome-skills/introductions/zh/minimax-skills.md)** | 综合技能库，覆盖前端、全栈、移动端、着色器开发及文档处理（PDF、PPTX、XLSX、DOCX）。 | ✅ 已验证 |
| **[agent-browser](awesome-skills/introductions/zh/agent-browser.md)** | 基于 Rust 的高性能无头浏览器自动化 CLI。支持 Agent 导航、交互及快照获取。 | 🔍 待验证 |
| **[github](awesome-skills/introductions/zh/github.md)** | GitHub 官方 CLI 集成，支持管理 Issue、PR 及监控 CI/CD 流水线运行详情。 | 🔍 待验证 |
| **[content-research-writer](awesome-skills/introductions/zh/content-research-writer.md)** | 内容写作协作技能，帮助调研、构建大纲、撰写草稿并优化内容，支持引用管理，同时保持你独特的写作风格。 | ✅ 已验证 |
| **[socialmediascraper-research](awesome-skills/introductions/zh/socialmediascraper-research.md)** | 20 个公开数据研究工作流；已检查 Claude Code 本地安装，未实测数据执行。 | 🔍 待验证 |
| **[deep-research](awesome-skills/introductions/zh/deep-research.md)** | 自主多步骤深度研究技能，利用 Gemini Deep Research Agent 进行市场分析、文献综述、尽职调查等，生成带引用的详细报告。 | ✅ 已验证 |
| **[humanizer](awesome-skills/introductions/zh/humanizer.md)** | 识别并消除文本中的 AI 写作痕迹，使文字听起来更自然、更具人情味。 | ✅ 已验证 |
| **[meeting-minutes](awesome-skills/introductions/zh/meeting-minutes.md)** | AWS Kiro 官方示例技能：使用 mlx-whisper 将会议录音（音/视频）转录为结构化中文会议纪要，可选生成工作日报。 | 🔍 待验证 |

### 设计与创意

| 技能名称 | 描述 | 状态 |
| :--- | :--- | :--- |
| **[ui-ux-pro-max-skill](awesome-skills/introductions/zh/ui-ux-pro-max-skill.md)** | AI 驱动的设计智能体，提供 67 种 UI 风格、96 种配色方案和 100 条行业特定推理规则。 | ✅ 已验证 |
| **[baoyu-skills](awesome-skills/introductions/zh/baoyu-skills.md)** | 宝玉分享的效率提升技能集，涵盖内容创作、图像生成、社交媒体发布和文档处理等多个维度。 | ✅ 已验证 |
| **[slidev](awesome-skills/introductions/zh/slidev.md)** | 基于 Vite、Vue 和 Markdown 构建的面向开发者的幻灯片制作和演示工具。 | ✅ 已验证 |
| **[xenho-cover](awesome-skills/introductions/zh/xenho-cover.md)** | 把文章、小红书笔记、公众号推文或主题变成封面图：29 个风格原子分 6 大气质家族，Prompt 模式产出完整图像提示词，Direct 模式经本机 Codex CLI 直接出图、无需 key。 | 🔍 待验证 |
| **[oil-visual](awesome-skills/introductions/zh/oil-visual.md)** | 统一漫画墨线视觉语言的解释图与透明插画素材——Mode A 产出带图内标签的米白成品解释图，Mode B 经抠像脚本交付透明 PNG 素材。 | 🔍 待验证 |
| **[Giky API](awesome-skills/introductions/zh/giky-visual-planner.md)** | 商业图像与视频方案。 | 🔍 待验证 |

### 开发与测试

| 技能名称 | 描述 | 状态 |
| :--- | :--- | :--- |
| **[agentuse-share](awesome-skills/introductions/zh/agentuse-share.md)** | 标准化 Skill 贡献工作流，涵盖调研、文档撰写及多平台安装指南生成。 | ✅ 已验证 |
| **[superpowers](awesome-skills/introductions/zh/superpowers.md)** | 20+ 核心技能，涵盖 TDD、调试和协作模式。 | ✅ 已验证 |
| **[playwright-skill](awesome-skills/introductions/zh/playwright-skill.md)** | 基于 Playwright 的全功能浏览器自动化技能，支持自动探测服务器、网页测试、截图及 UX 验证。 | 🔍 待验证 |
| **[prompt-engineering](awesome-skills/introductions/zh/prompt-engineering.md)** | 高级提示词工程模式，涵盖少样本学习、思维链及说服原则，旨在最大化 Agent 执行效率。 | 🔍 待验证 |
| **[self-improving-agent](awesome-skills/introductions/zh/self-improving-agent.md)** | 捕获学习经验、错误和修正建议，实现持续改进。支持将学习成果晋升为项目内存。 | 🔍 待验证 |
| **[proactive-agent](awesome-skills/introductions/zh/proactive-agent.md)** | 将 AI 智能体转变为主动合作伙伴，通过 WAL 和工作缓冲区协议预判需求并应对上下文丢失。 | 🔍 待验证 |

### 系统自动化

| 技能名称 | 描述 | 状态 |
| :--- | :--- | :--- |
| **[skill-market](awesome-skills/introductions/zh/skill-market.md)** | 从 Zerone Skill Market 自动发现并安装专业 Agent 技能。 | ✅ 已验证 |
| **[zhub-management](awesome-skills/introductions/zh/zhub-management.md)** | 通过 `zhub` CLI 管理 Zerone Hub 资源（Agent、Skill、Tool、MCP、Provider+Model），覆盖完整增删改查与部署生命周期。 | ✅ 已验证 |
| **[jev-router](awesome-skills/introductions/zh/jev-router.md)** | Jev Model Router 运维技能：Docker Compose 部署、Provider/模型配置、托管凭证管理与自动/显式路由验证。 | ✅ 已验证 |
| **[openclaw-config-guard](awesome-skills/introductions/zh/openclaw-config-guard.md)** | 一个以安全为优先的配置维护技能，用于对 OpenClaw 配置进行审计与修复，并提供确定性校验、备份、回滚和变更报告能力。 | ✅ 已验证 |
| **[ego-browser](awesome-skills/introductions/zh/ego-browser.md)** | 让任意 Agent 驱动 ego(lite) Chromium 浏览器：复用已登录会话、获取语义快照、填写表单，并在隔离 Space 中执行多步网页任务。 | ✅ 已验证 |
| **[ego-opencli](awesome-skills/introductions/zh/ego-opencli.md)** | 在一个浏览器内协同 Ego Lite 与 OpenCLI——页面操作与原页交接走 ego-browser，搜索/榜单/详情查询走基于 opencli-backend-ego 后端的 OpenCLI Adapter。 | 🔍 待验证 |

### 效率工具

| 技能名称 | 描述 | 状态 |
| :--- | :--- | :--- |
| **[obsidian-cli](awesome-skills/introductions/zh/obsidian-cli.md)** | Obsidian 官方命令行工具（v1.12+），让 AI Agent 直接通过终端控制 Obsidian 桌面应用，实现对笔记库的全面操作。 | ✅ 已验证 |
| **[skill-creator](awesome-skills/introductions/zh/skill-creator.md)** | Anthropic 官方技能创建与迭代优化工具，实现从构思到部署的完整工作流。 | ✅ 已验证 |
| **[anti-distill](awesome-skills/introductions/zh/anti-distill.md)** | 专为保护员工核心知识资产设计的工具，"清洗"被迫写出的工作 Skill，核心经验留给自己。 | 🔍 待验证 |
| **[colleague-skill](awesome-skills/introductions/zh/colleague-skill.md)** | 将同事"蒸馏"为 AI Skill，通过自动采集飞书/钉钉数据生成数字化同事。 | 🔍 待验证 |
| **[feishu-cli](awesome-skills/introductions/zh/feishu-cli.md)** | 飞书官方 CLI（lark-cli）配套 26 个 AI Agent Skills 与 200+ 命令、覆盖 18 个业务域——Bot/User 双身份、钥匙串凭证存储、三层命令体系。 | ✅ 已验证 |

<!-- BEGIN GENERATED FINANCE SKILLS -->
## 💹 金融投研

### 综合投研

| 技能名称 | 描述 | 状态 |
| :--- | :--- | :--- |
| **[中国金融数据](awesome-skills/introductions/zh/cn-finance-data.md)** | 通过 Tushare Pro 获取覆盖 A 股、港股、美股、基金、期货和债券的中国金融市场数据。 | 🔍 待验证 |
| **[市场热点分析](awesome-skills/introductions/zh/doubao-market-hotspot.md)** | 围绕宏观、政策、监管、地缘和产业事件，分析其对公司经营、行业格局与市场定价的影响。 | 🔍 待验证 |
| **[投研报告生成](awesome-skills/introductions/zh/equity-research-report-cn.md)** | 生成机构风格的股票、固收、策略、行业、衍生品、ETF 与量化投研报告。 | 🔍 待验证 |
| **[首次覆盖研报](awesome-skills/introductions/zh/initiating-coverage.md)** | 通过公司研究、财务建模、估值分析、图表生成和报告组装五步创建首次覆盖研报。 | 🔍 待验证 |
| **[投资备忘录](awesome-skills/introductions/zh/investment-memo.md)** | 生成结构化的投资分析、交易提案或主题备忘录，并支持 DOCX 与 PDF 输出。 | 🔍 待验证 |
| **[市场盘前盘后简报](awesome-skills/introductions/zh/market-briefing.md)** | 生成指定市场的盘前、盘中、盘后与区间简报，并支持晨会和跨市场概览。 | 🔍 待验证 |
| **[证券研报生成](awesome-skills/introductions/zh/stock-research-report-cn.md)** | 生成券商风格的个股研究、行业跟踪与投资简报，支持国内和国际模板。 | 🔍 待验证 |

### 公司研究

| 技能名称 | 描述 | 状态 |
| :--- | :--- | :--- |
| **[DCF 估值建模](awesome-skills/introductions/zh/cashflow-valuation.md)** | 使用自由现金流预测、终值计算和敏感性分析完成 DCF 企业估值。 | 🔍 待验证 |
| **[调研会议准备](awesome-skills/introductions/zh/dd-meeting-prep.md)** | 为管理层沟通、专家访谈、客户回访和顾问会议准备针对性问题与红旗清单。 | 🔍 待验证 |
| **[公告解读](awesome-skills/introductions/zh/doubao-announcement-analysis.md)** | 解读上市公司公告，说明披露事项发生了什么以及可能如何影响公司。 | 🔍 待验证 |
| **[个股日报](awesome-skills/introductions/zh/doubao-daily-stock.md)** | 为单一上市股票生成当日或近期个股日报，覆盖行情、资金、新闻、技术面、预期与风险。 | 🔍 待验证 |
| **[业绩分析](awesome-skills/introductions/zh/doubao-earnings-analysis.md)** | 解读 A 股、港股、美股及中概股财报，分析业绩变化、预期差与可持续性。 | 🔍 待验证 |
| **[估值建模](awesome-skills/introductions/zh/doubao-finance-model-builder.md)** | 搭建三表预测、DCF、反向 DCF、LBO 和可比公司估值模型。 | 🔍 待验证 |
| **[个股研究](awesome-skills/introductions/zh/doubao-public-company-analysis.md)** | 分析单一上市公司的商业模式、竞争地位、财务质量、估值与风险。 | 🔍 待验证 |
| **[股票财报点评](awesome-skills/introductions/zh/equity-earnings-review.md)** | 生成卖方风格的季度或年度财报点评，覆盖预期差、指引、预测调整与估值更新。 | 🔍 待验证 |
| **[财报解读师](awesome-skills/introductions/zh/financial-report-reader.md)** | 深度解读利润表、资产负债表与现金流量表，并检测跨表异常与现金流质量风险。 | 🔍 待验证 |
| **[多股对比](awesome-skills/introductions/zh/multi-stock-comparison.md)** | 比较两家或多家公司的经营、财务、估值、相对价值与组合适配性。 | 🔍 待验证 |
| **[公司一页纸](awesome-skills/introductions/zh/pai-company-one-pager.md)** | 用一页纸讲清上市公司如何赚钱、近期变化、经营质量、核心逻辑、验证点与风险。 | 🔍 待验证 |
| **[SaaS 财务分析](awesome-skills/introductions/zh/saas-analyzer.md)** | 根据收入与客户数据计算 ARR、留存率、单位经济性并评估 SaaS 业务健康度。 | 🔍 待验证 |

### 行业赛道

| 技能名称 | 描述 | 状态 |
| :--- | :--- | :--- |
| **[大宗商品研究](awesome-skills/introductions/zh/commodity-research-outlook.md)** | 撰写能源、金属与农产品领域的卖方大宗商品研究与展望报告。 | 🔍 待验证 |
| **[板块热度分析](awesome-skills/introductions/zh/doubao-finance-sector.md)** | 识别股票市场板块，分析异动归因、热度、持续性、主线与产业传导。 | 🔍 待验证 |
| **[行业分析报告](awesome-skills/introductions/zh/doubao-industry-analysis.md)** | 研究中长期行业基本面、市场空间、竞争格局、政策技术与商业化路径。 | 🔍 待验证 |
| **[行业分析](awesome-skills/introductions/zh/industry-analysis.md)** | 回答中文行业基本面问题，覆盖定义、价值链、周期、竞争与投资切入点。 | 🔍 待验证 |
| **[市场洞察报告](awesome-skills/introductions/zh/market-insight-report.md)** | 生成具有咨询公司视觉风格的数据驱动市场洞察报告。 | 🔍 待验证 |
| **[行业一页纸](awesome-skills/introductions/zh/pai-industry-one-pager.md)** | 用一页纸说明行业边界、产业链、利润来源、竞争格局、代表公司与风险。 | 🔍 待验证 |

### 投资策略

| 技能名称 | 描述 | 状态 |
| :--- | :--- | :--- |
| **[金融情绪分析](awesome-skills/introductions/zh/alphaear-sentiment.md)** | 使用 FinBERT 或大语言模型分析金融文本的情绪方向与分数。 | 🔍 待验证 |
| **[美国国会股票交易](awesome-skills/introductions/zh/apify-congress-stock-trades-api.md)** | 通过 Apify Actor 获取美国国会股票交易与财务披露的结构化数据。 | 🔍 待验证 |
| **[代币化证券信息](awesome-skills/introductions/zh/binance-tokenized-securities-info.md)** | 查询 Binance Web3 上 Ondo 代币化美股的元数据、状态与链上行情。 | 🔍 待验证 |
| **[选股工具](awesome-skills/introductions/zh/doubao-stock-screening.md)** | 按业务、财务指标和其他条件筛选上市公司，并解释入选原因与排序。 | 🔍 待验证 |
| **[股票技术分析](awesome-skills/introductions/zh/equity-technical-analysis.md)** | 对单只股票或股票池执行可复算的技术诊断、条件筛选和信号研究。 | 🔍 待验证 |
| **[盈透证券交易](awesome-skills/introductions/zh/ibkr-cli.md)** | 通过 IB Gateway 或 TWS 与 ibkr-cli 操作盈透证券账户、行情、订单和资金。 | 🔍 待验证 |
| **[两融信用账户](awesome-skills/introductions/zh/qmt-bridge-credit-margin.md)** | 通过 QMT Bridge 查询融资融券账户、担保品、可用保证金与信用交易状态。 | 🔍 待验证 |
| **[量化研究](awesome-skills/introductions/zh/quant-research.md)** | 把明确研究假设转成可复现的因子、事件或组合回测，并控制样本外与版本。 | 🔍 待验证 |
| **[股票技术分析](awesome-skills/introductions/zh/stock-tech-analysis.md)** | 从 OHLCV 数据计算常见技术指标，并生成多空信号与综合研判。 | 🔍 待验证 |
| **[A 股量化选股引擎](awesome-skills/introductions/zh/stockaskill.md)** | 支持 A 股、港股、美股和 ETF 的选股、组合构建、回测与论点跟踪。 | 🔍 待验证 |
| **[价值投资评分](awesome-skills/introductions/zh/value-invest-scorer.md)** | 从护城河、管理层、财务健康和估值四个维度进行价值投资评分。 | 🔍 待验证 |

### 基金与资产配置

| 技能名称 | 描述 | 状态 |
| :--- | :--- | :--- |
| **[基金净值计算](awesome-skills/introductions/zh/calculating-net-asset-value.md)** | 构建基金 NAV 计算流程，覆盖证券定价、应计、费用分摊与对账。 | 🔍 待验证 |
| **[财富规划](awesome-skills/introductions/zh/doubao-wealth-planning.md)** | 为个人或家庭制定现金流、保障、教育、养老与年度财富规划。 | 🔍 待验证 |
| **[基金 ETF 研究](awesome-skills/introductions/zh/fund-etf-research.md)** | 研究公募基金和 ETF 的产品、份额、费率、跟踪、持仓穿透与风格暴露。 | 🔍 待验证 |
| **[基金风险分析](awesome-skills/introductions/zh/fund-risk-analyzer.md)** | 根据净值数据对比基金收益、最大回撤、夏普比率与相关性。 | 🔍 待验证 |
| **[对冲基金监测](awesome-skills/introductions/zh/hedgefundmonitor.md)** | 查询 OFR 对冲基金监测数据，覆盖 Form PF、回购、杠杆、交易对手与系统性风险指标。 | 🔍 待验证 |

### 固定收益与衍生品

| 技能名称 | 描述 | 状态 |
| :--- | :--- | :--- |
| **[衍生品研究](awesome-skills/introductions/zh/derivatives-research.md)** | 查询期货与期权合约规则，并测算保证金、基差、波动率和风险敞口。 | 🔍 待验证 |
| **[固收研究](awesome-skills/introductions/zh/fixed-income-research.md)** | 分析收益率曲线、信用利差、债券价格、可转债条款与组合风险。 | 🔍 待验证 |
| **[CLO 现金流瀑布](awesome-skills/introductions/zh/modeling-clo-cash-flow-waterfalls.md)** | 构建 CLO 现金流瀑布，覆盖覆盖测试、再投资条件、分层分配与回报测算。 | 🔍 待验证 |
| **[美国财政数据](awesome-skills/introductions/zh/usfiscaldata.md)** | 查询美国财政部国债、利率、招标、汇率及联邦收支数据。 | 🔍 待验证 |

### 一级市场与并购

| 技能名称 | 描述 | 状态 |
| :--- | :--- | :--- |
| **[融资路演 PPT](awesome-skills/introductions/zh/business-plan-ppt.md)** | 创建融资路演 PPT、商业计划书和公司概览演示文稿。 | 🔍 待验证 |
| **[私募尽调清单](awesome-skills/introductions/zh/dd-checklist.md)** | 按行业、交易类型与复杂度生成并跟踪私募尽调清单。 | 🔍 待验证 |
| **[一级市场公司评估](awesome-skills/introductions/zh/doubao-private-company.md)** | 初步评估一级市场、私募股权或创业项目的投资价值、风险与尽调缺口。 | 🔍 待验证 |
| **[融资 BP 策划](awesome-skills/introductions/zh/fundraising-bp-planner.md)** | 生成覆盖问题、方案、市场、竞争、团队与融资需求的 BP 大纲。 | 🔍 待验证 |
| **[投委会备忘录](awesome-skills/introductions/zh/ic-memo.md)** | 整合尽调发现、财务分析与交易条款，形成投委会决策备忘录。 | 🔍 待验证 |
| **[并购估值模型](awesome-skills/introductions/zh/merger-model.md)** | 构建并购交易的增厚/摊薄、协同效应敏感性与购买价格分摊分析。 | 🔍 待验证 |
| **[一级市场研究](awesome-skills/introductions/zh/primary-market-research.md)** | 生成 PE/VC 行业研究、赛道深度、市场分析与投资论点材料。 | 🔍 待验证 |

### 合规风控

| 技能名称 | 描述 | 状态 |
| :--- | :--- | :--- |
| **[信用风险评分](awesome-skills/introductions/zh/algo-risk-credit.md)** | 构建信用评分卡，评估借款人违约概率与信贷风险。 | 🔍 待验证 |
| **[合规审查规划](awesome-skills/introductions/zh/compliance-review-planner.md)** | 针对具体业务场景生成包含法规依据、风险等级与整改建议的合规清单。 | 🔍 待验证 |
| **[KYC 文档解析](awesome-skills/introductions/zh/kyc-doc-parse.md)** | 把投资者或客户开户材料解析为结构化 KYC 字段与文档清单。 | 🔍 待验证 |
| **[KYC 合规规则](awesome-skills/introductions/zh/kyc-rules.md)** | 对已解析的 KYC 记录应用规则网格，输出可引用的风险评分与缺项。 | 🔍 待验证 |
| **[再保险管理](awesome-skills/introductions/zh/managing-reinsurance-programs.md)** | 分析再保险分出结构、定价、交易对手信用与组合优化。 | 🔍 待验证 |
| **[贸易融资工具](awesome-skills/introductions/zh/managing-trade-finance-instruments.md)** | 处理信用证、银行承兑与托收等贸易融资单据及风险分析。 | 🔍 待验证 |
| **[交易合规监控](awesome-skills/introductions/zh/managing-trade-surveillance.md)** | 监测市场操纵、内幕交易迹象和最佳执行合规问题。 | 🔍 待验证 |
| **[条款风险审查](awesome-skills/introductions/zh/tos-risk-checker.md)** | 从消费者视角审计服务条款、用户协议与隐私政策中的风险条款。 | 🔍 待验证 |

<!-- END GENERATED FINANCE SKILLS -->

## 🛠️ 技能开发与贡献

如果您想贡献新的技能或改进现有技能：

1. **结构规范**：每个技能需遵循 `SKILL.md` 标准，并包含必要的 `scripts/` 与 `resources/`。
2. **验证流程**：确保技能在至少一个主流框架中通过验证。
3. **提交 PR**：欢迎通过 Pull Request 的形式提交您的贡献。

## 📖 核心概念：为什么选择 Skills？

| 特性 | Skills (本仓库) | 提示词 (Prompts) | 项目上下文 (Projects) |
| :--- | :--- | :--- | :--- |
| **复用性** | 极高，跨会话、跨项目通用 | 低，通常需要重写 | 中，局限于特定工作区 |
| **效率** | 渐进式加载，节省 Token | 低，随对话增长消耗 | 中，依赖索引 |
| **扩展性** | 支持携带复杂脚本与资源 | 仅限文本指令 | 依赖文件挂载 |
| **维护性** | 集中版本化管理 | 零散分布 | 碎片化 |

## 💡 如何贡献

我们倡导 **AI 原生（AI-native）的贡献流程**。你可以配合 AI Agent 使用我们内置的 `agentuse-share` 技能来自动化新增技能的过程。

- **快速通道**：只需向你的 AI Agent 提供一个 GitHub 链接，并让它调用 `agentuse-share` 技能。
- **手动贡献**：遵循我们的目录结构规范与双语要求进行提交。

详细指南请阅读我们的 **[贡献指南](CONTRIBUTING-zh.md)**。

## 🔒 安全与最佳实践

⚠️ **重要提示**：技能可能会在您的环境中执行代码。请务必：
- 仅安装来自受信任来源（如本仓库）的技能。
- 在生产环境部署前，仔细阅读 `SKILL.md` 中的指令。
- 遵循最小权限原则，仅授予 Agent 必要的操作权限。

## 🤝 鸣谢与贡献者

非常感谢所有为 AI 生态做出贡献的开发者！特别感谢以下开源社区为 AI 技能领域提供的灵感与贡献：

- [ClawHub](https://clawhub.ai/) — 面向 AI Agent 的开放式技能平台，支持技能的版本化分发与一键安装。
- [LobeHub](https://lobehub.com/) — 开源协作式 Agent 平台，用于发现、构建和进化 AI Agent 队友。
- [ai-skills](https://github.com/sanjay3290/ai-skills) — 面向编码助手的即用型 AI 技能合集。
- [awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) — 社区贡献的 Claude Code 技能精选列表。

---
© 2026 AgentUse Team. Released under the GPL-3.0 License.
