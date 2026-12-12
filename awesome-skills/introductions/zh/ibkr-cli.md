# 盈透证券交易

**盈透证券交易**：通过 IB Gateway 或 TWS 与 ibkr-cli 操作盈透证券账户、行情、订单和资金。

## 标签

📈 投资策略 | 🔍 待验证

## Core Philosophy

- **可复算优先**：指标、筛选和回测应能由输入和数据口径复现。
- **信号与决策分离**：技术信号或评分不等于买卖指令。
- **风险先行**：先定义回撤、流动性和失效条件，再讨论收益。
- **样本外验证**：避免只展示有利区间，明确过拟合与数据泄漏风险。

## Key Features & Workflow

1. **连接配置**：安装并配置 IB Gateway 或 TWS 以及 ibkr-cli。
2. **账户与持仓**：查询账户、余额、持仓、组合和盈亏。
3. **市场数据**：获取报价、历史行情和新闻。
4. **订单管理**：准备、提交和跟踪订单，写操作必须显式确认。
5. **风险边界**：不自动执行交易，账户权限和行情订阅由用户负责。

## Skills Library Overview

- **核心流程**：`SKILL.md` 定义触发条件、工作流、输出与边界。
- **参考资料**：5 份方法与证据文档。
- **许可信息**：保留上游许可或许可证文件。

## 来源与使用提示

- **来源**：GitHub 开源。
- **验证状态**：已核对仓库结构与安装路径；未对实时行情、账户操作或文档输出做平台认证。
- **依赖**：需要 IB Gateway 或 TWS、ibkr-cli、券商账户权限和相应的行情订阅。
- **风险边界**：本 skill 仅用于研究与流程支持，不构成投资建议，也不会自动下单。

## Installation & Support

盈透证券交易 支持以下 AI 平台：
- [Zerone](../../zerone/ibkr-cli/INSTALL-zh.md)
- [InsightFlow](../../insightflow/ibkr-cli/INSTALL-zh.md)

---
更多信息请访问：[GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
