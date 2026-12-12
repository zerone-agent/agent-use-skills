# InsightFlow 平台接入设计

## 目标

为当前 Agent-Ready 技能分批新增 InsightFlow 安装支持。InsightFlow 使用与 Zerone 相同的技能发现机制，通过符号链接将技能安装到 `~/.agents/skills/<skill-name>/`。

本次只新增平台文档与导航，不修改技能行为，也不为其他技能批量补齐 InsightFlow 指南。

## 首批技能

- `skill-market`
- `zhub-management`
- `jev-router`
- `obsidian-cli`
- `officecli`
- `opencli`
- `ego-browser`
- `feishu-cli`

## 文档改动

### 安装指南

为每个首批技能新增以下文件：

- `awesome-skills/insightflow/<skill-name>/INSTALL-en.md`
- `awesome-skills/insightflow/<skill-name>/INSTALL-zh.md`

默认以对应 Zerone 指南为模板，只替换平台名称和相关界面表述。保留技能原有的依赖、上游仓库、安装命令、更新步骤和卸载步骤。技能发现路径统一为 `~/.agents/skills/<skill-name>/`，安装方式沿用符号链接。

不添加未经确认的 InsightFlow 官网、仓库或专属命令；技能 CLI 的兼容性以官方版本文档为准。

### 技能介绍

在上述 8 个技能的中英文介绍文档中分别新增 InsightFlow 链接：

- 英文链接指向 `../../insightflow/<skill-name>/INSTALL-en.md`
- 中文链接指向 `../../insightflow/<skill-name>/INSTALL-zh.md`

链接放在现有 Zerone 链接之后，保持其他平台顺序不变。

### README

在 `README.md` 和 `README-zh.md` 的“支持的框架”列表中新增 `InsightFlow`，位置紧跟 `Zerone`。

## 评审后修订

- `ego-browser` 与 `feishu-cli` 不再声称 `skills` CLI 会自动检测 InsightFlow。指南显式使用 CLI 的 `universal`
  全局目标，再把 `~/.config/agents/skills/` 下的技能链接到 `~/.agents/skills/`。
- Feishu 指南补充完整的批量符号链接步骤，并在更新后重新执行链接步骤，以覆盖新增技能。
- 中文指南中的英文验证提示翻译为中文，英文指南中的中文提示翻译为英文。
- `skill-market` 验证命令通过 `python3` 调用 `market.py`，避免仓库内 `100644` 权限位导致直接执行失败。
- 新增非代码文档行不超过 120 字符。
- 删除 Feishu 中英文介绍中过期的“七个平台均已验证”声明；本次只做文档验收，不声称完成运行时验证。
- 为本次独立开发工作区在 `.gitignore` 中忽略 `.worktrees/`。

## 明确不做

- 不修改 `awesome-skills/skills/` 下的技能本体。
- 不修改 `agent-ready/` 下的认证说明与认证状态。
- 不为首批之外的技能新增 InsightFlow 指南或介绍链接。
- 不新增自动化测试基础设施、发布标签或 Release。
- 不为仅涉及提交信息格式的建议强制重写已有分支历史。

## 验证与错误处理

- 检查 8 个技能均具有成对的中英文安装指南，共 16 个新增指南文件。
- 解析首批技能介绍中的 InsightFlow 相对链接，确认目标文件全部存在。
- 对普通技能对比 Zerone 与 InsightFlow 指南，确认除平台名称、对应界面表述及 `skill-market` 的 `python3`
  调用修正外，安装路径和命令保持一致。
- 对 `ego-browser` 与 `feishu-cli` 单独验证 Universal 目标、显式符号链接、Bash 语法和链接循环行为。
- 检查中英文指南没有评审指出的语言混用，新增非代码行不超过 120 字符。
- 检查中英文 README 的框架列表结构一致。
- 检查最终 diff，确保没有误改技能本体、其他平台指南或非首批技能介绍。
- 如发现源 Zerone 指南之间存在合理的技能专属差异，保留这些差异，不强行统一内容。
