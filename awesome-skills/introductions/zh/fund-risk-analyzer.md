# 基金风险分析

**基金风险分析**：根据净值数据对比基金收益、最大回撤、夏普比率与相关性。

## 标签

💰 基金与资产配置 | 🔍 待验证

## Core Philosophy

- **适当性优先**：先看目标、期限、流动性、风险承受能力与辖区约束。
- **产品透明**：比较费率、跟踪、持仓、份额类别和真实风险。
- **组合视角**：单产品判断要放回家庭目标与资产配置。
- **不作保证**：不承诺收益，不替代持牌投资、税务或法律意见。

## Key Features & Workflow

1. **净值输入**：校验基金净值序列、日期和频率。
2. **收益指标**：计算年化收益、波动率和累计收益。
3. **回撤与夏普**：比较最大回撤、夏普比率和恢复期。
4. **相关性分析**：生成基金之间的相关矩阵。
5. **结果解释**：说明样本期、幸存者偏差和指标局限。

## Skills Library Overview

- **核心流程**：`SKILL.md` 定义触发条件、工作流、输出与边界。
- **脚本工具**：1 个用于计算或数据处理的脚本。
- **许可信息**：保留上游许可或许可证文件。

## 来源与使用提示

- **来源**：Kimi。
- **验证状态**：已核对仓库结构与安装路径；未对实时行情、账户操作或文档输出做平台认证。
- **依赖**：需要净值 CSV 与 Python 环境；按脚本安装 pandas、NumPy、matplotlib 等依赖。
- **风险边界**：本 skill 仅用于研究与流程支持，不构成投资建议，也不会自动下单。

## Installation & Support

基金风险分析 支持以下 AI 平台：
- [Zerone](../../zerone/fund-risk-analyzer/INSTALL-zh.md)
- [InsightFlow](../../insightflow/fund-risk-analyzer/INSTALL-zh.md)

---
更多信息请访问：[GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
