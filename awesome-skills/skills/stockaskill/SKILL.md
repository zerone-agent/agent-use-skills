---
name: stockaskill
description: >-
  Multi-market intelligent stock selection, portfolio execution orders, and thesis lifecycle tracking for A-share, HK, US, and ETF-first workflows. Use when analyzing individual stocks (600519, AAPL, 0700.HK, 510300), running market factor scans, constructing risk-budgeted portfolios with trade execution tickets, running backtests, monitoring active thesis invalidation conditions, or recording investment postmortems. Local-first and task-scoped.
license: Apache-2.0
compatibility: Python >= 3.10; Linux, macOS, Windows
metadata:
  category: quantitative-finance
  version: 1.6.0
---

# Smart Stock Selector

Multi-market stock selection with AKShare + DuckDB columnar caching. Covers A-shares, HK, US, and ETF-first fund workflows.

## Core promise

Given a stock code, market, or investment theme, return actionable signals with scores.
Use local cache first. Only fetch missing or stale pool, history, fundamentals, or index data.
Warm data by task scope, not by blind full-market full-history refresh.
Do not treat this skill as a warehouse or full-market sync platform.

## Scope boundary

- Treat this skill as a local-first analysis and decision engine.
- Prefer bounded sync for symbol, watchlist, portfolio, scan-universe, and ETF scopes.
- Treat `FUND` as ETF-first behavior for now.
- Do not use this skill as if it provided broad mutual-fund research or full-market daily sync orchestration.

## Triggers

Activate on any of these user intents:

| Keyword / pattern | Likely intent |
|---|---|
| Code like 600519, AAPL, 0700.HK, 510300 | Single stock analysis or diagnosis |
| Chinese name like 贵州茅台 | Resolve from pool, then diagnose |
| Find top stocks in [market], 选股, 动量筛选, 低波防御, 深度价值 | Vectorized cross-sectional screening via DuckDB (`screen`) |
| 目标组合, 收益回撤优化, 组合优化, 年化8%最大回撤5% | Target-constrained portfolio optimization (`portfolio --optimize`) |
| 动态更新, 增量更新, 数据保鲜, 推进交易日 | Dynamic incremental sync with validation (`sync update`) |
| Ranking, alpha, momentum | Multi-factor screen |
| Portfolio, 组合, allocation | Portfolio construction |
| Backtest, 回测, validation | Historical backtest |
| ETF, 场内基金, 510300, 159915 | ETF screening / ETF data sync |
| Workflow, route, routine, 路线图?| Workflow recommendation / manifest routine |
| Thesis, postmortem, 复盘, thesis memory, 观点巡检, 失效监控 | Thesis capture / check / review / postmortem |
| Trade ticket, 委托清单, 交易下单 | Portfolio trade ticket generation |
| Theme, 主题, 产业链?| Theme research |
| Scorecard, attribution, 评分卡?| Structured evaluation / attribution |
| Sentiment, sentiment, 情绪 | Market posture check |
| Refresh, 刷新, cache | Data operations |

## Before you start

Check the Python environment first:

    python --version
    uv pip list >/dev/null

If `python` is not `>=3.10`, or `uv pip list` fails because the environment is
missing, build a local environment with `uv`:

    uv venv --python 3.10 "$SKILL/.venv"
    # On Linux/macOS:
    source "$SKILL/.venv/bin/activate"
    # On Windows:
    # "$SKILL\.venv\Scripts\activate.ps1"
    uv pip install akshare efinance baostock duckdb pandas numpy scipy

The skill scripts live under the skill installation directory. On most systems
this is `~/.agents/skills/stockaskill/` (Linux/macOS) or
`%USERPROFILE%\.agents\skills\stockaskill\` (Windows). Use the absolute path
to `run.py`:

    # Use the skill-local Python environment for all commands:
    # Linux/macOS:
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" fetch pool

    # Windows:
    "$SKILL\.venv\Scripts\python.exe" "$SKILL\scripts\run.py" fetch pool

For brevity, commands below use `$SKILL` to mean the skill installation directory.

If the cache is cold, `diagnose`, `screen`, `portfolio`,
and `backtest` now warm only the data they actually need before scoring.

## Parameter inference

Map user intent to CLI parameters:

| User input | Inferred command |
|---|---|
| "分析 600519" | `diagnose 600519 --market A --level quick` |
| "分析特斯拉" or "分析 TSLA" | `diagnose TSLA --market US --level quick` |
| "分析腾讯" or "分析 0700" | `diagnose 0700 --market HK --level quick` |
| "分析贵州茅台" | Resolve name→code from pool, then `diagnose <code> --market A --level quick` |
| "选股 动量增强" or "选股 前10" | `screen --market A --preset momentum_enhanced --top 10` |
| "低波选股" or "防御选股" | `screen --market A --preset low_vol --top 10` |
| "选出组合 年化8% 最大回撤5%" | `portfolio --optimize --target-cagr 0.08 --max-drawdown 0.05 --top-k 5 --market A` |
| "选股并生成买单 资金50万" or "选股直接建仓" | `screen --market A --preset momentum_enhanced --top 5 --to-portfolio --capital 500000 --track` |
| "增量更新 600519" | `sync update 600519 --market A` |
| "更新交易日历" or "同步交易日" | `sync calendar --market A` |
| "扫描港股前10" | `screen --market HK --preset momentum_enhanced --top 10` |
| "美股动量排名" | `screen --market US --preset momentum_enhanced --top <N>` |
| "组合 600519,000858 资金50万" | `portfolio --codes 600519,000858 --capital 500000 --market A` |
| "检查观点" or "观点失效巡检" | `thesis check --market A` |
| "回测" (no market specified) | `backtest --market A` (default) |
| "回测美股" | `backtest --market US` |
| "ETF筛选" | `screen --market FUND --top <N>` |

When the user doesn't specify a value, use the CLI default:
`--top 20` for screen, `--top 10` for diagnose, `--capital 1000000` for portfolio,
`--market A` for single-stock commands.

## Agent output contract (--json)

For programmatic LLM / AgentSkill tool execution, pass `--json` to any command.
The command will suppress human-oriented ASCII decorations and output pure, schema-structured JSON directly to `stdout`.
This allows one-shot structured parsing without secondary file reads.

Examples:
- `screen --market A --preset low_vol --top 5 --json`
- `portfolio --optimize --target-cagr 0.08 --max-drawdown 0.05 --top-k 5 --market A --json`
- `diagnose 600519 --market A --json`

## Local cache and data strategy

All market data is stored in a local DuckDB cache database at <skill-root>/.cache/quant_cache.duckdb
(high-performance columnar store). The cache follows a **cache-first + incremental sync** strategy:

1. **Read from cache first** — Every data request checks DuckDB before making any API call.
2. **Fetch only missing gaps** — If cache has data through date X, only fetch from X to today (with 3-day overlap for corrections). Never redownload full history.
3. **Cold start seeds full history** — First run for a symbol pulls from a safe baseline (A: 2000-01-01, HK: 1995-01-01, US: 1990-01-01). Subsequent reads are incremental.
4. **Multi-source fallback** — K-line: baostock → AKShare/EastMoney → efinance (A 股) | AKShare → yfinance (HK/US). Fundamentals: THS (A-shares) / Analysis indicator (HK) → Sina → yfinance. Sources with repeated failures are backed off automatically.
5. **UPSERT writes** — Latest data always wins; duplicates are overwritten.

The cache contains:

| Table | Content |
|---|---|
| stock_pool | A/HK/US/FUND symbol lists with metadata |
| daily_price | K-line history (OHLCV), keyed by code+date |
| `factor_snapshot` | Fundamental snapshots (PE/PB/ROE/etc.) |
| computed_factors | Pre-computed factor scores |
| `fund_info` | ETF pool metadata |
| `fund_nav` | ETF NAV history |
| market_index | Index K-line history |
| `api_usage` | Daily API call tracking |
| sync_state | Per-symbol sync status and covered dates |
| `financial_report` | Report-period financials |
| `factor_daily_snapshot` | Precomputed daily factor snapshot (built after K-line sync) |
| `data_quality_log` | Data-quality check/repair audit trail |
| `data_quality_backoff` | Repair failure backoff (per symbol + data kind) |

The cache is created automatically on first data fetch or sync. Safe to delete
and re-warm via `fetch pool` or sync symbol <code>.

## Workflows

Core 5-step quantitative pipeline:
**`sync` (bounded freshness) → `screen` (cross-sectional ranking) → `diagnose` (decision & risk) → `portfolio` (SLSQP / board-lot tickets) → `thesis` (post-trade monitoring)**.

### 1. Single-stock diagnosis (`diagnose`)

Normalize code by convention: 6xxxxx/0xxxxx/3xxxxx = A, xxxx.HK = HK, plain ticker = US.

    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" diagnose <code> --market <A|HK|US> --level <quick|full|deep>

- `--level quick`: Sub-second PE/PB/ROE/Dividend, composite factor scores, strategy signal.
- `--level full` (default): Comprehensive BUY/SELL/HOLD with 7-factor radar, technicals, sentiment, and risks.
- `--level deep`: Long-form memo-style diagnosis with valuation percentiles, conflict matrix, and invalidation checks.

Present results:
- BUY  -> include stop-loss and take-profit references
- SELL -> explain risk factors
- HOLD -> explain what would need to change

### 2. Vectorized cross-sectional screening (`screen`)

Sub-second DuckDB screening with tradability & liquidity filters (consumes `factor_daily_snapshot` when fresh):

    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" screen --market <A|HK|US> --preset <momentum_enhanced|low_vol|deep_value> --top <N>

Presets:
- `momentum_enhanced`: Risk-adjusted skip-1M momentum with trend confirmation.
- `low_vol`: Low-volatility defensive ranking.
- `deep_value`: Earnings yield + ROE quality + PB value filter.

Screen directly into an execution portfolio with 100-share board-lot tickets:

    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" screen --market A --preset momentum_enhanced --top 5 --to-portfolio --capital 500000 --track

### 3. Workflow routing and manifests

Recommend a bounded workflow for a user goal:

    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" route "<user goal description>"

Inspect built-in workflow manifests:

    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" workflow list
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" workflow run <workflow-name> --market <A|HK|US>

Important: `workflow run` only resolves a manifest into a concrete routine. It
does not execute shell commands or background jobs.

### 4. Portfolio construction & SLSQP Optimization (`portfolio`)

Outputs include **Trade Execution Orders (拟委托执行清单)** with A-share 100-share board-lot rounding and cash reserve tracking.

Goal-constrained SLSQP optimization (with 70/30 out-of-sample validation and drawdown-budgeted cash scaling):

    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" portfolio --optimize --target-cagr 0.08 --max-drawdown 0.05 --top-k 5 --capital 500000 --market <A|HK|US>

Fixed-codes portfolio:

    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" portfolio --codes <code1,code2,...> --capital <amount> --market <A|HK|US>

Pre-warm portfolio data independently (optional):

    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" sync portfolio --codes <code1,code2,...> --market <A|HK|US>

### 5. Backtest (`backtest`)

Standard backtest (Alpha Momentum, 2018-2026):

    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" backtest --market <A|HK|US>

Backtest paths warm a bounded batch of missing symbols plus market index data.
They do not force a full-market historical sync on every run.

### 6. Fund/ETF programmatic access

For deeper programmatic ETF access:

    # Must prepend the scripts directory to sys.path first
    import sys, os; sys.path.insert(0, os.path.join(os.environ.get("SKILL", "."), "scripts"))
    from data_engine import get_etf_pool, get_etf_nav
    funds = get_etf_pool()
    nav = get_etf_nav("510300", days=365)

Current `FUND` behavior is ETF-first. Broad mutual-fund NAV ingestion is not a
core supported workflow yet.

### 7. Research memory and theme workflows

Thesis memory & Active Invalidation Monitoring:

    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" thesis capture <code> --market <A|HK|US>
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" thesis check --market <A|HK|US> [--code <code>] [--auto-close]
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" thesis list --market <A|HK|US>
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" thesis review --code <code> --market <A|HK|US>
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" thesis postmortem --code <code> --market <A|HK|US> --outcome <win|loss|neutral>

Use `thesis check` regularly to monitor whether active positions have broken MA20 support or hit stop-loss levels. Use `--auto-close` to automatically archive invalidated theses.

Theme research & Scorecards:

    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" theme-scan <keywords...> --market <A|HK|US> --top <N>
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" scorecard diagnose <code> --market <A|HK|US>
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" scorecard thesis --code <code> --market <A|HK|US>
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" scorecard theme <keywords...> --market <A|HK|US> --top <N>

### 8. Data operations (`sync` / `status` / `cache`)

    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" fetch pool               # full pool refresh
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" fetch kline <code>        # single stock K-line
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" fetch fundamentals <code> # single stock fundamentals

Bounded sync and diagnostics:

    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" sync update <code> --market <A|HK|US>
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" sync symbol <code> --market <A|HK|US>
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" sync watchlist --market <A|HK|US>
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" sync portfolio --codes <code1,...> --market <A|HK|US>
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" sync etf --codes <etf1,etf2,...>
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" sync scan-universe --market <A|HK|US> --limit <N>
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" sync check --market <A|HK|US> [--codes <c1,...>]
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" sync repair --market <A|HK|US> [--codes <c1,...>] [--data-kinds history,fundamentals]
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" sync snapshot --market <A|HK|US> [--codes <c1,...>] [--limit <N>]
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" status data symbol <code> --market <A|HK|US>
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" status data watchlist --market <A|HK|US>
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" status data pool --market <A|HK|US>
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" market-regime --market <A|HK|US>

Operational commands:

    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" scheduler --run-now  # diagnose all watchlist
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" cache stats          # cache stats
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" cache cleanup --days 30  # purge old entries
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" cache engine         # show active engine
    "$SKILL/.venv/bin/python" "$SKILL/scripts/run.py" cache stats          # inspect active DuckDB cache

## Output guidelines

### Terminal output (auto-detected):

Use indicators for scannability:

    600519 贵州茅台
    评分 82.3/100 | 信号: BUY (F=8)
    核心驱动: 质量(88.7) + 动量(76.5)
    风险: 低
    参考止损/止盈: 1480.50 / 1980.00

### Full diagnosis report format:

1. Decision signal and score
2. Top-3 driving factors
3. Strategy that triggered the signal
4. Sentiment adjustment if >5% impact
5. Risk level and key risks
6. Stop-loss and take-profit reference prices

### JSON output (--format json):

All scripts accept --format json,md,both,none. JSON for programmatic use, MD for readable reports.

### Language:

Use Chinese for A-share content unless the user writes in English. Use English for US/HK.

## Gotchas

| Symptom | Cause | Fix |
|---|---|---|
| ModuleNotFoundError: No module named config | Wrong working directory | Run from project root and call `uv run python "$SKILL/scripts/run.py" ...` |
| Screen returns 0 results | Cache empty or candidate history missing | run `uv run python "$SKILL/scripts/run.py" sync scan-universe --market A` once, then retry |
| Daily API limit reached | Local API budget or upstream throttling reached | Wait; use cached data |
| No BUY signals | Market weakness or cold cache | Run diagnose on individual stocks |
| import akshare fails | Not installed | uv pip install akshare efinance baostock |
| Code not found | Pool not fetched for that market | `uv run python "$SKILL/scripts/run.py" fetch pool` |
| Backtest fails | Too much history missing on a cold cache | rerun after bounded warmup completes, or prefetch pools first |
| HK/US candidates look noisy | Cross-market metadata incomplete | check `status data` metadata summary before trusting rankings |
| Stale/gappy symbol history | Data-quality gap detected | `sync check --codes <code>` then `sync repair --codes <code>`; heavy issues back off automatically |

## Key principles

1. **Local-first, fetch on miss** — always read quant_cache.duckdb (DuckDB) before any AKShare API call; quant_cache.db is an untouched offline cold archive. Incrementally backfill only missing date ranges. Never download full history on a warm cache. Reuse cached data whenever it is sufficient and fresh.
2. **Multi-factor, multi-strategy** - Weighted vote across 6 strategies from 7 factor dimensions.
3. **Task-scoped warmup** - `diagnose`/`screen`/`backtest` fetch only the minimal missing pool, history, fundamentals, or index data.
4. **Market-aware caching** - A/HK/US/FUND pools and TTL metadata are tracked independently.
5. **ETF-first fund semantics** - `FUND` currently means exchange-traded ETF workflows, not broad mutual-fund coverage.
6. **Metadata-aware cross-market support** - HK/US pools carry source, status, and completeness signals; low-quality metadata may be soft-penalized in ranking.
7. **Script-driven** - Run `uv run python "$SKILL/scripts/run.py"`, never reimplement logic.
8. **Parallel scoring** - Thread pool (8 workers) for cross-sectional screening.
9. **Research-memory aware** - Prefer thesis/theme/scorecard workflows when the user asks for follow-up, review, or attribution.
10. **Graceful degradation** - Cache-only mode on API limit. Partial results over failures.

## Reference files

Load only the references needed for the current task:

- Single-stock analysis, diagnosis, or factor explanations:
  `references/factors.md`, `references/strategies.md`
- CLI/Python usage, programmatic integration, or code-level questions:
  `references/python-api.md`
- ETF/core-satellite workflows:
  `references/enhanced-momentum.md`
- Data-source coverage, market limitations, or cache/sync behavior:
  `references/market-source-playbook.md`,
  `references/akshare_official_docs.md`
- Workflow routing or manifest routines:
  `references/workflows.md`
- Deep diagnosis long-report output:
  `references/deep-diagnosis.md`
- Thesis memory / postmortem:
  `references/thesis-memory.md`
- Theme research:
  `references/theme-research.md`
- Scorecards / attribution:
  `references/scorecards.md`
- Output wording and response style:
  `references/output-style-and-language.md`
- Sentiment-specific work:
  `references/sentiment.md`
- Research background:
  `references/research-sources.md`
- Risk, disclaimer, or policy-sensitive output:
  `references/risk-and-compliance.md`
- Dialogue constraints specific to this skill:
  `references/serenity-dialogue-protocol.md`

Skill version: `1.6.0`

## Output file specs

1. **Path**: ./reports/
2. **Naming**: YYYY-MM-DD-HHMM_Short Title.json or .md
3. **Format**: Standard Markdown with hierarchy

## Risk disclaimer

For investment reference only, not investment advice. Data sources are third-party public platforms with 10-15 minute delay. Past performance does not guarantee future returns.
