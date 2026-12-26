# 在 Codex 中安装 Health Vietnam 临床与健康技能集

## 前置条件

安装 Codex 并打开需要使用医学参考与营养技能的项目目录。以下命令需要 `curl`。

## 安装

1. 在项目根目录运行以下命令，从 [healthvietnam/healthvietnam.com][repo] 下载五个标准技能文件。

```bash
for skill in \
  medical-qa-research \
  lab-result-interpreter \
  nutrition-and-diet-planner \
  maternal-and-family-wellness \
  sea-multilingual-health-navigator; do
  mkdir -p ".agents/skills/$skill"
  curl -fsSL \
    "https://raw.githubusercontent.com/healthvietnam/healthvietnam.com/main/skills/$skill/SKILL.md" \
    -o ".agents/skills/$skill/SKILL.md"
  test -s ".agents/skills/$skill/SKILL.md"
done
```

2. 如果 Codex 工作区启用了 MCP 工具，可按需配置零认证只读远程 MCP 端点（`https://healthvietnam.com/mcp`）。

3. 新建 Codex 会话，并使用无真实个人隐私的假设提示词进行测试。

```text
使用 nutrition-and-diet-planner 概述 WHO 亚太区 BMI 切点及久坐成人的膳食参考建议。
```

## 验证

`.agents/skills/*/SKILL.md` 五个文件均应存在且非空，输出应清晰引用公开指南作为教育参考。

## 更新与支持

检查上游变更后重新运行下载循环即可更新本地副本。
[查看上游技能][skills]或[报告源文件问题][issues]。

[repo]: https://github.com/healthvietnam/healthvietnam.com
[skills]: https://github.com/healthvietnam/healthvietnam.com/tree/main/skills
[issues]: https://github.com/healthvietnam/healthvietnam.com/issues
