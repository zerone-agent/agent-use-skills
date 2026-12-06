# 在 Claude Code 安装 Giky Visual Planner

## 前置条件

- 安装 [Claude Code][claude] 和 Git，进入计划启用插件的项目。
- 从 Giky API 的公开源码添加插件市场。添加市场与插件安装无需 Giky API Key。

## 安装

1. 使用本地项目范围添加发布者的插件市场。
2. 用含市场名称的插件标识安装插件。

```bash
claude plugin marketplace add --scope local shisan12323/giky-api-claude-code
claude plugin install --scope local giky-api@giky-api-tools
```

## 验证

1. 运行 `claude plugin list`，确认 `giky-api@giky-api-tools` 显示为已启用。
2. 隔离的 Claude Code 环境曾返回 1.0.0，安装后的 20 个 Skill 文件与[固定源码][source]一致。
   这验证了插件列表可见和文件一致性。
3. 如需后续操作，先请 Claude 只写计划，不提交生成。目录报错时保留报价待定。
   后续生成需另行批准，并使用操作人自己的账户和预付费积分。见 [MCP 设置][mcp]和[计费文档][billing]。

## 更新

```bash
claude plugin marketplace update giky-api-tools
claude plugin update --scope local giky-api@giky-api-tools
```

更新后重新检查 `claude plugin list`。验证特定版本时应对照该版本的固定提交。

## 获取帮助

[Giky API 官网][home] · [固定提交源码][source] · [原项目 Issues][issues]

[claude]: https://code.claude.com/docs/en/cli-reference
[home]: https://gikyapi.com/
[mcp]: https://gikyapi.com/docs/mcp/
[billing]: https://gikyapi.com/docs/billing/
[source]: https://github.com/shisan12323/giky-api-claude-code/tree/1efedd965dc7fd7d8828892a42f85a3c856f07d9
[issues]: https://github.com/shisan12323/giky-api-claude-code/issues
