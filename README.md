<p align="center">
  <a href="https://github.com/zerone-agent/agent-use-skills">
    <img alt="AgentUse Skills" src="resources/agent-use.jpg"/>
  </a>
</p>

# AgentUse Skills - Curated AI Skills Library

English | [中文](README-zh.md)

[![Last Updated](https://img.shields.io/badge/updated-Mar%202026-blue.svg)]()
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

> **AgentUse Skills** provide a set of **reusable and standardized procedural knowledge** for AI Agents.

We have deeply organized existing AI Skills, provided the most convenient installation tutorials, further enhanced and verified compatibility for mainstream Agent frameworks (e.g., Claude Code, Cursor, OpenCode), ensuring that every skill is "ready-to-use" out of the box.

### ✨ Key Advantages

- **Deep Curation**: More than just a collection; we've standardized the functions, prompts, and scripts for each skill.
- **Convenient Installation**: One-click scripts and detailed docs to significantly lower the barrier to entry.
- **Framework Optimization**: Specialized tuning for different Agent frameworks, verified by rigorous automated testing.
- **Progressive Loading**: Efficient metadata discovery ensures support for massive skill libraries without overwhelming the context window.
- **[Agent-Ready Certification](agent-ready/README.md)**: A specialized program for software vendors to bridge traditional applications with the AI Agent ecosystem through standardized APIs and verified integrations.

## 🚀 Getting Started

### Supported Frameworks

AgentUse Skills supports the following AI Agent frameworks:

- **Claude Code**
- **Codex**
- **Cursor**
- **OpenCode**
- **OpenClaw**
- **Qoder**
- **Zerone**
- **InsightFlow**

Each framework provides its own skill loading mechanism. Please refer to the installation guides in each skill directory for framework-specific instructions.

## 👑 Agent-Ready SKILLs

> [Agent-Ready](agent-ready/README.md) is a certification program ensuring skills and software work seamlessly with AI Agent platforms.

| Skill Name | Description | Status |
| :--- | :--- | :--- |
| **[skill-market](agent-ready/en/skill-market.md)** | Automated discovery and installation of specialized agent skills from the Zerone Skill Market. | 👑 Certified |
| **[zhub-management](agent-ready/en/zhub-management.md)** | Manage Zerone Hub resources (Agent, Skill, Tool, MCP, Provider+Model) via the `zhub` CLI, with full CRUD and deployment lifecycle. | 👑 Certified |
| **[jev-router](agent-ready/en/jev-router.md)** | Deploy, configure, and inspect Jev Model Router via the `jev-router` CLI and Docker Compose — covering providers, model cards, routing preferences, and connection tests. | 👑 Certified |
| **[Obsidian](agent-ready/en/obsidian-cli.md)** | Knowledge management app with an official CLI (v1.12+) supporting semantic search, graph queries, and vault management — up to 70,000x fewer tokens than traditional MCP approaches. | 👑 Certified |
| **[OfficeCLI](agent-ready/en/officecli.md)** | The world's first Office suite purpose-built for AI agents — create, read, edit, and render Word, Excel, and PowerPoint documents with a single command. | 👑 Certified |
| **[OpenCLI](agent-ready/en/opencli.md)** | CLI tool library that turns websites and apps into deterministic interfaces with 87+ adapters, direct browser control, and zero LLM runtime cost. | 👑 Certified |
| **[ego-browser](agent-ready/en/ego-browser.md)** | Browser automation skill for ego(lite), a Chromium browser for humans and AI agents — agents reuse logged-in sessions and run web tasks in isolated Spaces. | 👑 Certified |
| **[feishu-cli](agent-ready/en/feishu-cli.md)** | Official Feishu/Lark CLI with 26 AI Agent Skills and 200+ commands across 18 business domains — dual Bot/User identity, OS-keychain credentials, and a three-layer command system tested with real agents. | 👑 Certified |

## 🎯 SKILL List

> The skill library is being rapidly organized, and more high-quality skills will be available soon!

### Documents & Office

| Skill Name | Description | Status |
| :--- | :--- | :--- |
| **[minimax-skills](awesome-skills/introductions/en/minimax-skills.md)** | A comprehensive skill library covering frontend, fullstack, mobile, shader programming, and document processing (PDF, PPTX, XLSX, DOCX). | ✅ Verified |
| **[agent-browser](awesome-skills/introductions/en/agent-browser.md)** | A fast Rust-based headless browser automation CLI with Node.js fallback. Enables Agent navigation, interaction, and snapshots. | 🔍 Pending Verification |
| **[github](awesome-skills/introductions/en/github.md)** | Official GitHub CLI integration for managing Issues, PRs, and monitoring CI/CD Action runs. | 🔍 Pending Verification |
| **[content-research-writer](awesome-skills/introductions/en/content-research-writer.md)** | A collaborative writing partner that helps research, outline, draft, and refine content with proper citations while preserving your voice. | ✅ Verified |
| **[socialmediascraper-research](awesome-skills/introductions/en/socialmediascraper-research.md)** | 20 public-data research workflows; Claude Code local installation checked, data execution untested. | 🔍 Pending Verification |
| **[deep-research](awesome-skills/introductions/en/deep-research.md)** | Autonomous multi-step deep research skill powered by Gemini Deep Research Agent for market analysis, literature reviews, due diligence, and more — producing detailed, cited reports. | ✅ Verified |
| **[humanizer](awesome-skills/introductions/en/humanizer.md)** | Remove signs of AI-generated writing from text to make it sound more natural and human-written. | ✅ Verified |
| **[meeting-minutes](awesome-skills/introductions/en/meeting-minutes.md)** | AWS Kiro sample skill that transcribes meeting recordings (audio/video) with mlx-whisper into structured Chinese meeting minutes, with optional work daily reports. | 🔍 Pending Verification |

### Design & Creativity

| Skill Name | Description | Status |
| :--- | :--- | :--- |
| **[ui-ux-pro-max-skill](awesome-skills/introductions/en/ui-ux-pro-max-skill.md)** | AI-powered design intelligence with 67 UI styles, 96 color palettes, and 100 industry-specific reasoning rules. | ✅ Verified |
| **[baoyu-skills](awesome-skills/introductions/en/baoyu-skills.md)** | A practical skill collection for AI coding agents covering content creation, image generation, social media publishing, and document processing. | ✅ Verified |
| **[slidev](awesome-skills/introductions/en/slidev.md)** | A presentation slides maker tailored for developers, built on Vite, Vue, and Markdown. | ✅ Verified |
| **[xenho-cover](awesome-skills/introductions/en/xenho-cover.md)** | Turn articles, Xiaohongshu notes, WeChat posts, or topics into cover images with 29 style atoms in 6 temperament families — Prompt mode outputs complete GPT Image prompts; Direct mode generates images via the local Codex CLI, no key needed. | 🔍 Pending Verification |
| **[oil-visual](awesome-skills/introductions/en/oil-visual.md)** | Explanatory images and transparent illustration assets in one manga-ink visual language — Mode A finished off-white explainers with in-bitmap labels, Mode B chroma-key assets cleaned to transparent PNG. | 🔍 Pending Verification |
| **[Giky API](awesome-skills/introductions/en/giky-visual-planner.md)** | Visual briefs. | 🔍 Pending Verification |

### Dev & Testing

| Skill Name | Description | Status |
| :--- | :--- | :--- |
| **[agentuse-share](awesome-skills/introductions/en/agentuse-share.md)** | A standardized workflow for contributing new skills to this repository, including research, documentation, and installation guide generation. | ✅ Verified |
| **[superpowers](awesome-skills/introductions/en/superpowers.md)** | Battle-tested 20+ core skills including TDD, debugging, and collaboration patterns. | ✅ Verified |
| **[playwright-skill](awesome-skills/introductions/en/playwright-skill.md)** | Complete browser automation with Playwright. Auto-detects dev servers, performs testing, screenshots, and UX validation. | 🔍 Pending Verification |
| **[prompt-engineering](awesome-skills/introductions/en/prompt-engineering.md)** | Advanced prompt engineering techniques including Few-Shot, CoT, and persuasion principles to maximize Agent performance. | 🔍 Pending Verification |
| **[self-improving-agent](awesome-skills/introductions/en/self-improving-agent.md)** | Captures learnings, errors, and corrections to enable continuous improvement. Promotes learnings to project memory. | 🔍 Pending Verification |
| **[proactive-agent](awesome-skills/introductions/en/proactive-agent.md)** | Transform AI agents into proactive partners that anticipate needs and survive context loss using WAL and Working Buffer protocols. | 🔍 Pending Verification |

### System Automation

| Skill Name | Description | Status |
| :--- | :--- | :--- |
| **[skill-market](awesome-skills/introductions/en/skill-market.md)** | Automated discovery and installation of specialized agent skills from the Zerone Skill Market. | ✅ Verified |
| **[zhub-management](awesome-skills/introductions/en/zhub-management.md)** | Manage Zerone Hub resources (Agent, Skill, Tool, MCP, Provider+Model) via the `zhub` CLI, with full CRUD and deployment lifecycle. | ✅ Verified |
| **[jev-router](awesome-skills/introductions/en/jev-router.md)** | Operational skill for Jev Model Router: Docker Compose deployment, provider/model configuration, managed credentials, and automatic or explicit routing verification. | ✅ Verified |
| **[openclaw-config-guard](awesome-skills/introductions/en/openclaw-config-guard.md)** | A safety-first maintenance skill for auditing and repairing OpenClaw configuration with deterministic validation, backups, rollback, and change reporting. | ✅ Verified |
| **[ego-browser](awesome-skills/introductions/en/ego-browser.md)** | Drive the ego(lite) Chromium browser from any agent: reuse logged-in sessions, take semantic snapshots, fill forms, and run multi-step web tasks in isolated Spaces. | ✅ Verified |
| **[ego-opencli](awesome-skills/introductions/en/ego-opencli.md)** | Coordinate Ego Lite and OpenCLI in one browser — page ops and Space handoff via ego-browser, structured search/ranking queries via OpenCLI adapters on the opencli-backend-ego backend. | 🔍 Pending Verification |

### Productivity Tools

| Skill Name | Description | Status |
| :--- | :--- | :--- |
| **[obsidian-cli](awesome-skills/introductions/en/obsidian-cli.md)** | The official Obsidian CLI (v1.12+) that enables AI Agents to control the Obsidian desktop app directly from the terminal, providing full vault manipulation capabilities. | ✅ Verified |
| **[skill-creator](awesome-skills/introductions/en/skill-creator.md)** | Anthropic's official skill creation and iterative optimization tool for creating, testing, evaluating, and improving AI programming skills. | ✅ Verified |
| **[anti-distill](awesome-skills/introductions/en/anti-distill.md)** | A tool to clean your forced-to-write employee AI Skills, keeping core knowledge assets strictly to yourself. | 🔍 Pending Verification |
| **[colleague-skill](awesome-skills/introductions/en/colleague-skill.md)** | A tool that distills a colleague into an AI Skill by automatically collecting Feishu/DingTalk data. | 🔍 Pending Verification |
| **[feishu-cli](awesome-skills/introductions/en/feishu-cli.md)** | Official Feishu/Lark CLI (lark-cli) with 26 AI Agent Skills and 200+ commands across 18 business domains — dual Bot/User identity, OS-keychain credentials, three-layer command system. | ✅ Verified |

<!-- BEGIN GENERATED FINANCE SKILLS -->
## 💹 Finance & Investment Research

### General Investment Research

| Skill Name | Description | Status |
| :--- | :--- | :--- |
| **[China Finance Data](awesome-skills/introductions/en/cn-finance-data.md)** | A Tushare Pro data-access skill for A-shares, HK stocks, U.S. equities, funds, futures, bonds, and macro indicators. | 🔍 Pending Verification |
| **[Market Hotspot Analysis](awesome-skills/introductions/en/doubao-market-hotspot.md)** | An event-driven research skill that traces how macro, policy, regulatory, geopolitical, and industry events affect companies and markets. | 🔍 Pending Verification |
| **[Equity Research Report Generator](awesome-skills/introductions/en/equity-research-report-cn.md)** | An institutional-style research report generator for equities, fixed income, strategy, sectors, derivatives, ETFs, and quant research. | 🔍 Pending Verification |
| **[Initiating Coverage Report](awesome-skills/introductions/en/initiating-coverage.md)** | A five-task workflow for building an institutional-quality equity initiation report. | 🔍 Pending Verification |
| **[Investment Memo](awesome-skills/introductions/en/investment-memo.md)** | A structured memo generator for investment theses, transaction proposals, thematic analysis, and committee materials. | 🔍 Pending Verification |
| **[Market Briefing](awesome-skills/introductions/en/market-briefing.md)** | A pre-market, intraday, post-market, and period briefing skill for specified markets. | 🔍 Pending Verification |
| **[Stock Research Report Generator](awesome-skills/introductions/en/stock-research-report-cn.md)** | A brokerage-style report generator for company research, sector tracking, and investment briefs. | 🔍 Pending Verification |

### Company Research

| Skill Name | Description | Status |
| :--- | :--- | :--- |
| **[DCF Valuation Modeler](awesome-skills/introductions/en/cashflow-valuation.md)** | A DCF valuation skill covering free-cash-flow forecasts, terminal value, enterprise value, and sensitivity analysis. | 🔍 Pending Verification |
| **[Due Diligence Meeting Prep](awesome-skills/introductions/en/dd-meeting-prep.md)** | A diligence-meeting preparation skill that produces targeted questions, benchmarks, and red flags to probe. | 🔍 Pending Verification |
| **[Announcement Analysis](awesome-skills/introductions/en/doubao-announcement-analysis.md)** | An announcement-interpretation skill that explains what changed, why it matters, and how it may affect a listed company. | 🔍 Pending Verification |
| **[Daily Stock Report](awesome-skills/introductions/en/doubao-daily-stock.md)** | A dated daily-report skill for one listed stock, covering price action, capital flows, news, technicals, expectations, and risks. | 🔍 Pending Verification |
| **[Earnings Analysis](awesome-skills/introductions/en/doubao-earnings-analysis.md)** | An earnings-analysis skill for expectation gaps, one-off items, reporting quality, and durable performance drivers. | 🔍 Pending Verification |
| **[Financial Model Builder](awesome-skills/introductions/en/doubao-finance-model-builder.md)** | A modeling skill for three-statement, DCF, reverse DCF, LBO, and comparable-company analysis. | 🔍 Pending Verification |
| **[Public Company Analysis](awesome-skills/introductions/en/doubao-public-company-analysis.md)** | A fundamental research skill for a listed company's business model, competitive position, financial quality, valuation, and risks. | 🔍 Pending Verification |
| **[Equity Earnings Review](awesome-skills/introductions/en/equity-earnings-review.md)** | A sell-side earnings-review generator covering expectation gaps, guidance, forecast revisions, segments, and valuation updates. | 🔍 Pending Verification |
| **[Financial Report Reader](awesome-skills/introductions/en/financial-report-reader.md)** | A financial-statement reader that detects cross-statement anomalies and cash-quality risks. | 🔍 Pending Verification |
| **[Multi-Stock Comparison](awesome-skills/introductions/en/multi-stock-comparison.md)** | A peer-comparison skill for operations, financials, valuation, relative value, and portfolio fit. | 🔍 Pending Verification |
| **[Company One-Pager](awesome-skills/introductions/en/pai-company-one-pager.md)** | A concise company one-pager covering business economics, recent changes, operating quality, thesis, validation points, and risks. | 🔍 Pending Verification |
| **[SaaS Financial Analyzer](awesome-skills/introductions/en/saas-analyzer.md)** | A SaaS analytics skill for ARR, retention, unit economics, and benchmark health. | 🔍 Pending Verification |

### Industry & Sector Research

| Skill Name | Description | Status |
| :--- | :--- | :--- |
| **[Commodity Research Outlook](awesome-skills/introductions/en/commodity-research-outlook.md)** | A sell-side commodity research and outlook skill covering energy, metals, and agriculture. | 🔍 Pending Verification |
| **[Sector Heat Analysis](awesome-skills/introductions/en/doubao-finance-sector.md)** | A sector-analysis skill for identification, heat, internal structure, catalysts, persistence, and value-chain transmission. | 🔍 Pending Verification |
| **[Industry Analysis Report](awesome-skills/introductions/en/doubao-industry-analysis.md)** | A medium-term industry research skill covering market size, profit pools, competition, policy, technology, and commercialization. | 🔍 Pending Verification |
| **[Industry Analysis](awesome-skills/introductions/en/industry-analysis.md)** | A Chinese industry-fundamentals skill spanning definitions, value chains, cycles, competition, and entry opportunities. | 🔍 Pending Verification |
| **[Market Insight Report](awesome-skills/introductions/en/market-insight-report.md)** | A consulting-style, data-driven market insight report generator for executives and strategy teams. | 🔍 Pending Verification |
| **[Industry One-Pager](awesome-skills/introductions/en/pai-industry-one-pager.md)** | A one-page industry summary covering boundaries, value chain, economics, competition, leaders, and risks. | 🔍 Pending Verification |

### Investment Strategy

| Skill Name | Description | Status |
| :--- | :--- | :--- |
| **[Finance Sentiment Analyzer](awesome-skills/introductions/en/alphaear-sentiment.md)** | A financial-text sentiment classifier powered by FinBERT or an LLM workflow. | 🔍 Pending Verification |
| **[Congress Stock Trades API](awesome-skills/introductions/en/apify-congress-stock-trades-api.md)** | A structured-data skill for U.S. congressional stock trades and financial disclosures through Apify. | 🔍 Pending Verification |
| **[Tokenized Securities Info](awesome-skills/introductions/en/binance-tokenized-securities-info.md)** | A market-data skill for Ondo tokenized U.S. equities on Binance Web3. | 🔍 Pending Verification |
| **[Stock Screening](awesome-skills/introductions/en/doubao-stock-screening.md)** | A stock-screening skill that applies business, financial, and market criteria and explains the results. | 🔍 Pending Verification |
| **[Equity Technical Analysis](awesome-skills/introductions/en/equity-technical-analysis.md)** | A reproducible technical-analysis skill for diagnostics, condition screens, and post-signal studies. | 🔍 Pending Verification |
| **[Interactive Brokers CLI](awesome-skills/introductions/en/ibkr-cli.md)** | An operational skill for Interactive Brokers through IB Gateway or TWS and the ibkr-cli command line. | 🔍 Pending Verification |
| **[QMT Credit Margin Bridge](awesome-skills/introductions/en/qmt-bridge-credit-margin.md)** | A margin-account inspection skill for collateral, available margin, and credit-trading state through QMT Bridge. | 🔍 Pending Verification |
| **[Quant Research](awesome-skills/introductions/en/quant-research.md)** | A reproducible research skill for factor, event, and portfolio studies with point-in-time data and out-of-sample controls. | 🔍 Pending Verification |
| **[Stock Technical Analysis](awesome-skills/introductions/en/stock-tech-analysis.md)** | A technical-analysis skill that calculates common indicators from OHLCV data and summarizes bullish and bearish signals. | 🔍 Pending Verification |
| **[A-Share Quant Stock Picker](awesome-skills/introductions/en/stockaskill.md)** | A multi-market stock-selection and portfolio-research engine for A-shares, Hong Kong, U.S. equities, and ETFs. | 🔍 Pending Verification |
| **[Value Investing Scorer](awesome-skills/introductions/en/value-invest-scorer.md)** | A structured value-investing scorecard for moat, management, financial health, valuation, and margin of safety. | 🔍 Pending Verification |

### Fund & Asset Allocation

| Skill Name | Description | Status |
| :--- | :--- | :--- |
| **[Fund NAV Calculator](awesome-skills/introductions/en/calculating-net-asset-value.md)** | A fund NAV workflow covering security pricing, accruals, expense allocation, and reconciliation. | 🔍 Pending Verification |
| **[Wealth Planning](awesome-skills/introductions/en/doubao-wealth-planning.md)** | A household wealth-planning skill for cash flow, protection, education, retirement, and annual reviews. | 🔍 Pending Verification |
| **[Fund & ETF Research](awesome-skills/introductions/en/fund-etf-research.md)** | A fund and ETF research skill covering share classes, fees, tracking, holdings overlap, liquidity, and style. | 🔍 Pending Verification |
| **[Fund Risk Analyzer](awesome-skills/introductions/en/fund-risk-analyzer.md)** | A fund risk comparison skill for returns, drawdowns, Sharpe ratios, and correlations from NAV data. | 🔍 Pending Verification |
| **[Hedge Fund Monitor](awesome-skills/introductions/en/hedgefundmonitor.md)** | A public-data skill for OFR hedge fund, repo, leverage, counterparty, and systemic-risk datasets. | 🔍 Pending Verification |

### Fixed Income & Derivatives

| Skill Name | Description | Status |
| :--- | :--- | :--- |
| **[Derivatives Research](awesome-skills/introductions/en/derivatives-research.md)** | A derivatives research skill for contract rules, margin gaps, basis, volatility, exposure, and hedge scenarios. | 🔍 Pending Verification |
| **[Fixed Income Research](awesome-skills/introductions/en/fixed-income-research.md)** | A fixed-income skill for yield curves, credit spreads, bond pricing, convertibles, liquidity, and rebalancing. | 🔍 Pending Verification |
| **[CLO Cash Flow Waterfall Modeler](awesome-skills/introductions/en/modeling-clo-cash-flow-waterfalls.md)** | A CLO modeling skill covering coverage tests, reinvestment, tranche waterfalls, and return projections. | 🔍 Pending Verification |
| **[US Fiscal Data](awesome-skills/introductions/en/usfiscaldata.md)** | A U.S. Treasury fiscal-data skill for debt, rates, auctions, exchange rates, and federal receipts. | 🔍 Pending Verification |

### Private Markets & M&A

| Skill Name | Description | Status |
| :--- | :--- | :--- |
| **[Business Plan Pitch Deck](awesome-skills/introductions/en/business-plan-ppt.md)** | A fundraising pitch-deck and business-plan presentation generator. | 🔍 Pending Verification |
| **[Due Diligence Checklist](awesome-skills/introductions/en/dd-checklist.md)** | A sector- and deal-specific due diligence checklist and tracker. | 🔍 Pending Verification |
| **[Private Company Assessment](awesome-skills/introductions/en/doubao-private-company.md)** | An early-stage and private-market investment assessment skill covering business quality, risks, and diligence gaps. | 🔍 Pending Verification |
| **[Fundraising BP Planner](awesome-skills/introductions/en/fundraising-bp-planner.md)** | A six-module fundraising business-plan outline with evidence and visualization guidance. | 🔍 Pending Verification |
| **[Investment Committee Memo](awesome-skills/introductions/en/ic-memo.md)** | An investment committee memo generator that synthesizes diligence, financial analysis, deal terms, and recommendation. | 🔍 Pending Verification |
| **[Merger Model](awesome-skills/introductions/en/merger-model.md)** | An M&A modeling skill for accretion/dilution, synergy sensitivity, and purchase-price allocation. | 🔍 Pending Verification |
| **[Primary Market Research](awesome-skills/introductions/en/primary-market-research.md)** | A PE/VC industry research and deal-thesis report generator. | 🔍 Pending Verification |

### Compliance & Risk

| Skill Name | Description | Status |
| :--- | :--- | :--- |
| **[Credit Risk Scoring](awesome-skills/introductions/en/algo-risk-credit.md)** | A credit-scoring skill for default-risk assessment, scorecards, and lending analysis. | 🔍 Pending Verification |
| **[Compliance Review Planner](awesome-skills/introductions/en/compliance-review-planner.md)** | A scenario-specific compliance checklist generator with legal basis, risk ratings, and remediation steps. | 🔍 Pending Verification |
| **[KYC Document Parser](awesome-skills/introductions/en/kyc-doc-parse.md)** | A KYC onboarding parser that extracts identity, ownership, control, funds, and document fields. | 🔍 Pending Verification |
| **[KYC Rules Engine](awesome-skills/introductions/en/kyc-rules.md)** | A KYC/AML rules engine that scores parsed records with cited outcomes and escalation flags. | 🔍 Pending Verification |
| **[Reinsurance Program Manager](awesome-skills/introductions/en/managing-reinsurance-programs.md)** | A reinsurance analysis skill covering cessions, pricing, counterparty credit, and program design. | 🔍 Pending Verification |
| **[Trade Finance Instruments](awesome-skills/introductions/en/managing-trade-finance-instruments.md)** | A trade-finance skill for letters of credit, acceptances, collections, and document risk. | 🔍 Pending Verification |
| **[Trade Surveillance](awesome-skills/introductions/en/managing-trade-surveillance.md)** | A trade-surveillance skill for manipulation, insider trading, and best-execution review. | 🔍 Pending Verification |
| **[Terms of Service Risk Checker](awesome-skills/introductions/en/tos-risk-checker.md)** | A consumer-focused audit skill for terms of service, user agreements, and privacy policies. | 🔍 Pending Verification |

<!-- END GENERATED FINANCE SKILLS -->

## 🛠️ Skill Development & Contribution

If you'd like to contribute new skills or improve existing ones:

1. **Structural Specification**: Each skill must follow the `SKILL.md` standard and include necessary `scripts/` and `resources/`.
2. **Verification Flow**: Ensure the skill passed verification in at least one mainstream framework.
3. **Submit PR**: We welcome your contributions via Pull Requests!

## 📖 Core Concept: Why Skills?

| Feature | Skills (This Repo) | Prompts | Project Context |
| :--- | :--- | :--- | :--- |
| **Reusability** | Extremely High; cross-session/project | Low; usually requires rewriting | Medium; workspace-specific |
| **Efficiency** | Progressive loading; saves tokens | Low; grows with conversation | Medium; depends on indexing |
| **Extensibility** | Supports complex scripts/resources | Pure text instructions only | Depends on file mounts |
| **Maintainability** | Centralized version management | Scattered distribution | Fragmented |

## 💡 How to Contribute

We advocate for an **AI-native contribution workflow**. You can use AI Agents along with our `agentuse-share` skill to automate the process of adding new skills.

- **Fast-Track**: Simply provide a GitHub URL to your AI Agent and ask it to use the `agentuse-share` skill.
- **Manual**: Follow our contribution guidelines for structure and bilingual requirements.

For detailed instructions, please see our **[Contributing Guide](CONTRIBUTING.md)**.

## 🔒 Security & Best Practices

⚠️ **Important Notice**: Skills may execute code in your environment. Please ensure you:
- Only install skills from trusted sources (like this repo).
- Read the instructions in `SKILL.md` carefully before production deployment.
- Follow the principle of least privilege, granting only necessary permissions to the Agent.

## 🤝 Acknowledgments & Contributors

A huge thanks to all developers contributing to the AI ecosystem! Special thanks to the following open-source communities for their inspiration and contributions to the field of AI skills:

- [ClawHub](https://clawhub.ai/) — An open skill dock for AI agents, enabling versioned distribution and one-click installation of agent skills.
- [LobeHub](https://lobehub.com/) — An open-source collaborative agent platform for finding, building, and evolving AI agent teammates.
- [ai-skills](https://github.com/sanjay3290/ai-skills) — A collection of ready-to-use AI skills for coding assistants.
- [awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) — A curated list of community-contributed skills for Claude Code.

---
© 2026 AgentUse Team. Released under the GPL-3.0 License.
