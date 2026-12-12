# 在 InsightFlow 中安装 条款风险审查

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：需要用户提供的条款、协议或隐私政策文本；无需外部 API。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/tos-risk-checker
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/tos-risk-checker ~/.agents/skills/tos-risk-checker
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "审计这份用户协议中的消费者风险条款。"
- "你是否有 tos-risk-checker 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/tos-risk-checker
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
