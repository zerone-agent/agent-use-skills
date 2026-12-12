# 在 InsightFlow 中安装 A 股量化选股引擎

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：需要 Python 数据/回测环境、市场数据源和本地配置；具体依赖以 SKILL.md 为准。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/stockaskill
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/stockaskill ~/.agents/skills/stockaskill
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "按这些条件构建一个多市场股票组合并回测。"
- "你是否有 stockaskill 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/stockaskill
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
