# KYC 文档解析

**KYC 文档解析**：把投资者或客户开户材料解析为结构化 KYC 字段与文档清单。

## 标签

🛡️ 合规风控 | 🔍 待验证

## Core Philosophy

- **规则可追溯**：每项判断必须引用规则、证据或监管依据。
- **隐私最小化**：只处理必要数据，避免泄露个人和账户信息。
- **风险分级**：区分信息缺失、可疑信号和必须升级事项。
- **不作法律意见**：输出不替代合规、法律或监管判断。

## Key Features & Workflow

1. **材料盘点**：识别身份、地址、公司和受益所有人文件。
2. **身份字段**：提取姓名、证件、地址和联系方式。
3. **所有权与控制**：解析股权、董事和实际控制人。
4. **资金来源**：提取资金来源和财富来源信息。
5. **结构化输出**：生成可进入规则引擎的字段和缺失项。

## Skills Library Overview

- **核心流程**：`SKILL.md` 定义触发条件、工作流、输出与边界。
- **许可信息**：保留上游许可或许可证文件。

## 来源与使用提示

- **来源**：GitHub 开源。
- **验证状态**：已核对仓库结构与安装路径；未对实时行情、账户操作或文档输出做平台认证。
- **依赖**：需要开户材料、OCR/文本提取工具和安全的数据处理环境；个人数据不得写入仓库。
- **风险边界**：本 skill 仅用于研究与流程支持，不构成投资建议，也不会自动下单。

## Installation & Support

KYC 文档解析 支持以下 AI 平台：
- [Zerone](../../zerone/kyc-doc-parse/INSTALL-zh.md)
- [InsightFlow](../../insightflow/kyc-doc-parse/INSTALL-zh.md)

---
更多信息请访问：[GitHub - Zerone-Agent/agent-use-skills](https://github.com/Zerone-Agent/agent-use-skills)
