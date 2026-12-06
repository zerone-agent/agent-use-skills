# 在 Claude Code 中安装 SocialMediaScraper 研究技能集

## 前置条件

- 已安装支持插件 CLI 的 Claude Code、Git，并有权在当前项目安装本地指令插件。
- 启用前阅读原始 MIT 许可与各工作流指令。
- 安装指令或规划合成 USD 0 示例不需要接口密钥或预付费数据余额。

## 安装步骤

### 1. 克隆并检查所核验的源码

```bash
git clone https://github.com/aistudio12/socialmediascraper-skills.git socialmediascraper-skills
git -C socialmediascraper-skills checkout e42723077247538117c5dd5c92c65c65d85ba50a
```

安装前检查 LICENSE、.claude-plugin 清单与 skills/。这个固定快照包含 20 个工作流。

### 2. 添加本地市场并安装插件

在包含该克隆目录的上级目录运行：

```bash
claude plugin validate ./socialmediascraper-skills
claude plugin marketplace add ./socialmediascraper-skills --scope local
claude plugin install socialmediascraper-research@socialmediascraper-skills --scope local
claude plugin list
```

这些命令使用本地项目作用域；不要在尚未检查指令的项目运行。
实际检查使用已经下载并完成字节比对的本地副本，以及独立的隔离配置。
克隆命令是供安装使用的说明，不代表已验证该网络安装步骤。

### 3. 检查安装文件与边界

本快照的插件列表应显示 socialmediascraper-research 已启用，版本为 1.1.0。
检查插件缓存的 skills 目录，把全部 20 份 SKILL.md 与所选源码比较。
实际本地安装检查通过了这些步骤，但没有验证 Claude 对话或技能激活。

阅读指令后，可以尝试[合集介绍](../../introductions/zh/socialmediascraper-research.md)中的合成零调用示例。
该示例的已授权预算保持 USD 0，不提供鉴权凭据。

### 4. 只有另行授权后才配置实时数据

托管 MCP 或 REST 请遵循[官方接入说明](https://socialmediascraper.org/SKILL.md)。
客户自行完成 OAuth 同意，或提供受支持的客户端密钥、接口密钥。
密钥不能放在提示词、报告、源码或 URL；安装指令不等于数据服务已鉴权。
执行前检查所选操作与当前报价；实时数据需要预付费余额，可能按请求或分页收费。
保留请求标识，结果不确定时先检查原状态；预算耗尽时停止。

## 更新与卸载

检查上游变化后明确选择新的提交；固定快照不会自动更新。
通过 Claude Code 正常插件管理命令禁用或卸载，不删除其他技能，也不修改全局账号配置。

## 验证范围与帮助

已检查：真实本地市场添加、安装、列表状态、版本 1.1.0，以及 20 份缓存文件与源码一致。
未检查：宿主对话、技能执行、托管 OAuth、当前付费接口行为或真实数据结果。
安装免费，数据服务另行收费。这不是 Agent-Ready 认证声明。

- [官网与开发者文档](https://socialmediascraper.org/docs/)
- [价格与执行成本](https://socialmediascraper.org/pricing/)
- [原始项目与 MIT 许可](https://github.com/aistudio12/socialmediascraper-skills)
