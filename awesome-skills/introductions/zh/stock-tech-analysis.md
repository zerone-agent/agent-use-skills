# 股票技术分析

**股票技术分析**：从 OHLCV 数据计算常见技术指标，并生成多空信号与综合研判。

## 标签

📈 投资策略 | 🔍 待验证

## Core Philosophy

- **可复算优先**：指标、筛选和回测应能由输入和数据口径复现。
- **信号与决策分离**：技术信号或评分不等于买卖指令。
- **风险先行**：先定义回撤、流动性和失效条件，再讨论收益。
- **样本外验证**：避免只展示有利区间，明确过拟合与数据泄漏风险。

## Key Features & Workflow

1. **OHLCV 输入**：确认标的、周期、复权方式和数据质量。
2. **指标计算**：计算均线、MACD、RSI、布林带、KDJ 和 ATR。
3. **信号汇总**：整理多空信号、强弱和冲突。
4. **多周期观察**：比较不同周期的趋势和关键价位。
5. **边界说明**：不提供仓位、止损或自动交易指令。

## Skills Library Overview

- **核心流程**：`SKILL.md` 定义触发条件、工作流、输出与边界。
- **脚本工具**：1 个用于计算或数据处理的脚本。
- **许可信息**：保留上游许可或许可证文件。

## 来源与使用提示

- **来源**：Kimi。
- **验证状态**：已核对仓库结构与安装路径；未对实时行情、账户操作或文档输出做平台认证。
- **依赖**：需要 OHLCV 数据与 Python 环境；按脚本安装 pandas、NumPy 等依赖。
- **风险边界**：本 skill 仅用于研究与流程支持，不构成投资建议，也不会自动下单。

## Installation & Support

股票技术分析 支持以下 AI 平台：
- [Zerone](../../zerone/stock-tech-analysis/INSTALL-zh.md)
- [InsightFlow](../../insightflow/stock-tech-analysis/INSTALL-zh.md)

---
更多信息请访问：[GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
