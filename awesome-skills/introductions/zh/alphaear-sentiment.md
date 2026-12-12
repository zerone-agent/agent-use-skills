# 金融情绪分析

**金融情绪分析**：使用 FinBERT 或大语言模型分析金融文本的情绪方向与分数。

## 标签

📈 投资策略 | 🔍 待验证

## Core Philosophy

- **可复算优先**：指标、筛选和回测应能由输入和数据口径复现。
- **信号与决策分离**：技术信号或评分不等于买卖指令。
- **风险先行**：先定义回撤、流动性和失效条件，再讨论收益。
- **样本外验证**：避免只展示有利区间，明确过拟合与数据泄漏风险。

## Key Features & Workflow

1. **文本切分**：处理新闻、公告、评论或研究片段。
2. **模型选择**：按场景选择 FinBERT 或大语言模型流程。
3. **情绪输出**：给出正面、负面或中性标签及分数。
4. **批量分析**：支持多文本聚合和结果导出。
5. **方法边界**：提示模型、语料和领域偏差。

## Skills Library Overview

- **核心流程**：`SKILL.md` 定义触发条件、工作流、输出与边界。
- **脚本工具**：7 个用于计算或数据处理的脚本。
- **测试文件**：1 个验证文件。
- **许可信息**：保留上游许可或许可证文件。

## 来源与使用提示

- **来源**：GitHub 开源。
- **验证状态**：已核对仓库结构与安装路径；未对实时行情、账户操作或文档输出做平台认证。
- **依赖**：需要 Python 3、FinBERT 或 LLM 依赖，以及模型访问凭证（如使用云端模型）。
- **风险边界**：本 skill 仅用于研究与流程支持，不构成投资建议，也不会自动下单。

## Installation & Support

金融情绪分析 支持以下 AI 平台：
- [Zerone](../../zerone/alphaear-sentiment/INSTALL-zh.md)
- [InsightFlow](../../insightflow/alphaear-sentiment/INSTALL-zh.md)

---
更多信息请访问：[GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
