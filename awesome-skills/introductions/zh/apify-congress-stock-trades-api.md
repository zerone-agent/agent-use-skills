# 美国国会股票交易

**美国国会股票交易**：通过 Apify Actor 获取美国国会股票交易与财务披露的结构化数据。

## 标签

📈 投资策略 | 🔍 待验证

## Core Philosophy

- **可复算优先**：指标、筛选和回测应能由输入和数据口径复现。
- **信号与决策分离**：技术信号或评分不等于买卖指令。
- **风险先行**：先定义回撤、流动性和失效条件，再讨论收益。
- **样本外验证**：避免只展示有利区间，明确过拟合与数据泄漏风险。

## Key Features & Workflow

1. **数据筛选**：按人物、日期、发行人、交易类型和金额过滤。
2. **字段规范化**：统一交易日期、披露日期、资产和方向定义。
3. **发行人映射**：识别股票代码、公司和披露名称。
4. **时效说明**：区分交易发生日与公开披露日。
5. **结构化输出**：导出便于研究的 JSON 数据。

## Skills Library Overview

- **核心流程**：`SKILL.md` 定义触发条件、工作流、输出与边界。
- **参考资料**：2 份方法与证据文档。

## 来源与使用提示

- **来源**：GitHub 开源。
- **验证状态**：已核对仓库结构与安装路径；未对实时行情、账户操作或文档输出做平台认证。
- **依赖**：需要 Apify 账户与 API Token，并启用国会财务披露 Actor。
- **风险边界**：本 skill 仅用于研究与流程支持，不构成投资建议，也不会自动下单。

## Installation & Support

美国国会股票交易 支持以下 AI 平台：
- [Zerone](../../zerone/apify-congress-stock-trades-api/INSTALL-zh.md)
- [InsightFlow](../../insightflow/apify-congress-stock-trades-api/INSTALL-zh.md)

---
更多信息请访问：[GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
