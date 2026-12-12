# 两融信用账户

**两融信用账户**：通过 QMT Bridge 查询融资融券账户、担保品、可用保证金与信用交易状态。

## 标签

📈 投资策略 | 🔍 待验证

## Core Philosophy

- **可复算优先**：指标、筛选和回测应能由输入和数据口径复现。
- **信号与决策分离**：技术信号或评分不等于买卖指令。
- **风险先行**：先定义回撤、流动性和失效条件，再讨论收益。
- **样本外验证**：避免只展示有利区间，明确过拟合与数据泄漏风险。

## Key Features & Workflow

1. **桥接连接**：确认 QMT Bridge 服务、账户和接口状态。
2. **担保品分析**：查询担保品、折算率和可用保证金。
3. **信用交易数据**：读取融资融券余额、负债和可买数量。
4. **风险检查**：提示维持担保比例和潜在追保风险。
5. **只读优先**：默认查询，任何写操作必须明确确认。

## Skills Library Overview

- **核心流程**：`SKILL.md` 定义触发条件、工作流、输出与边界。
- **脚本工具**：3 个用于计算或数据处理的脚本。
- **许可信息**：保留上游许可或许可证文件。

## 来源与使用提示

- **来源**：GitHub 开源。
- **验证状态**：已核对仓库结构与安装路径；未对实时行情、账户操作或文档输出做平台认证。
- **依赖**：需要本地 QMT Bridge 服务、券商账户权限和融资融券业务开通状态。
- **风险边界**：本 skill 仅用于研究与流程支持，不构成投资建议，也不会自动下单。

## Installation & Support

两融信用账户 支持以下 AI 平台：
- [Zerone](../../zerone/qmt-bridge-credit-margin/INSTALL-zh.md)
- [InsightFlow](../../insightflow/qmt-bridge-credit-margin/INSTALL-zh.md)

---
更多信息请访问：[GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
