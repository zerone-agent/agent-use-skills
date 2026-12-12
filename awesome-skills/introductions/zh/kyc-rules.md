# KYC 合规规则

**KYC 合规规则**：对已解析的 KYC 记录应用规则网格，输出可引用的风险评分与缺项。

## 标签

🛡️ 合规风控 | 🔍 待验证

## Core Philosophy

- **规则可追溯**：每项判断必须引用规则、证据或监管依据。
- **隐私最小化**：只处理必要数据，避免泄露个人和账户信息。
- **风险分级**：区分信息缺失、可疑信号和必须升级事项。
- **不作法律意见**：输出不替代合规、法律或监管判断。

## Key Features & Workflow

1. **规则网格**：加载机构 KYC/AML 规则和风险阈值。
2. **风险评级**：根据地区和业务类型分配风险等级。
3. **逐条输出**：记录规则结果、引用依据和证据。
4. **缺失与升级**：标记缺项、可疑信号和必须转人工的事项。
5. **审计追踪**：保留输入、规则版本和输出记录。

## Skills Library Overview

- **核心流程**：`SKILL.md` 定义触发条件、工作流、输出与边界。
- **许可信息**：保留上游许可或许可证文件。

## 来源与使用提示

- **来源**：GitHub 开源。
- **验证状态**：已核对仓库结构与安装路径；未对实时行情、账户操作或文档输出做平台认证。
- **依赖**：需要机构规则网格、已解析的 KYC 记录和审计留存环境。
- **风险边界**：本 skill 仅用于研究与流程支持，不构成投资建议，也不会自动下单。

## Installation & Support

KYC 合规规则 支持以下 AI 平台：
- [Zerone](../../zerone/kyc-rules/INSTALL-zh.md)
- [InsightFlow](../../insightflow/kyc-rules/INSTALL-zh.md)

---
更多信息请访问：[GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
