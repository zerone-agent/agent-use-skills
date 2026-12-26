# 在 Claude Code 中安装 Health Vietnam 临床与健康技能集

## 前置条件

安装 Claude Code 并打开需要使用医学参考与营养技能的项目目录。以下命令需要 `curl`。

## 安装

1. 在项目根目录运行以下命令，从 [healthvietnam/healthvietnam.com][repo] 下载五个标准技能文件。

```bash
for skill in \
  medical-qa-research \
  lab-result-interpreter \
  nutrition-and-diet-planner \
  maternal-and-family-wellness \
  sea-multilingual-health-navigator; do
  mkdir -p ".claude/skills/$skill"
  curl -fsSL \
    "https://raw.githubusercontent.com/healthvietnam/healthvietnam.com/main/skills/$skill/SKILL.md" \
    -o ".claude/skills/$skill/SKILL.md"
  test -s ".claude/skills/$skill/SKILL.md"
done
```

2. 可选配置只读免认证远程 MCP 服务（`12` 个工具、`60` 个无状态临床计算器、`52` 项健康自测方法论，遵循 Zero-PHI，仅供健康科普与医学信息参考）：

```bash
claude mcp add --transport http healthvietnam https://healthvietnam.com/mcp
```

3. 新建 Claude Code 会话，并用不包含个人隐私的假设示例进行测试。

```text
使用 medical-qa-research，为一个假设的 55 岁成人（血肌酐 1.1 mg/dL）演示 CKD-EPI eGFR 临床计算器的参考说明。
```

## 验证

`.claude/skills/*/SKILL.md` 五个文件均应非空，且助手应返回带文献依据的科普参考说明，不保存个人健康数据。

## 更新与支持

在检查上游更新后，可重新运行下载命令以同步本地副本。
[查看上游技能][skills]或[报告源文件问题][issues]。

[repo]: https://github.com/healthvietnam/healthvietnam.com
[skills]: https://github.com/healthvietnam/healthvietnam.com/tree/main/skills
[issues]: https://github.com/healthvietnam/healthvietnam.com/issues
