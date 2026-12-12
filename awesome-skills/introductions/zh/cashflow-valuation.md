# DCF 估值建模

**DCF 估值建模**：使用自由现金流预测、终值计算和敏感性分析完成 DCF 企业估值。

## 标签

🏢 公司研究 | 🔍 待验证

## Core Philosophy

- **基本面优先**：以业务、财务和竞争格局为中心，不以单日股价代替判断。
- **假设透明**：显式列出增长、利润率、折现率与可比口径。
- **计算可复核**：把公式、脚本和人工判断分开。
- **边界清晰**：研究结果不等于个性化投资建议或自动交易指令。

## Key Features & Workflow

1. **现金流预测**：构建收入、利润率、资本开支、营运资金和税负假设。
2. **折现计算**：使用 WACC 将自由现金流折现到当前时点。
3. **终值处理**：支持永续增长或退出倍数等终值方法。
4. **敏感性分析**：生成增长率与折现率等关键变量矩阵。
5. **模型核验**：检查企业价值、股权价值和每股价值之间的推导链条。

## Skills Library Overview

- **核心流程**：`SKILL.md` 定义触发条件、工作流、输出与边界。
- **脚本工具**：1 个用于计算或数据处理的脚本。
- **许可信息**：保留上游许可或许可证文件。

## 来源与使用提示

- **来源**：Kimi。
- **验证状态**：已核对仓库结构与安装路径；未对实时行情、账户操作或文档输出做平台认证。
- **依赖**：Python 3 与包内 `scripts/dcf_model.py`；需要 pandas 或 NumPy 时请在本地环境安装。
- **风险边界**：本 skill 仅用于研究与流程支持，不构成投资建议，也不会自动下单。

## Installation & Support

DCF 估值建模 支持以下 AI 平台：
- [Zerone](../../zerone/cashflow-valuation/INSTALL-zh.md)
- [InsightFlow](../../insightflow/cashflow-valuation/INSTALL-zh.md)

---
更多信息请访问：[GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
