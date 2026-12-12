# 在 InsightFlow 中安装 DCF 估值建模

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：Python 3 与包内 `scripts/dcf_model.py`；需要 pandas 或 NumPy 时请在本地环境安装。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/cashflow-valuation
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/cashflow-valuation ~/.agents/skills/cashflow-valuation
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "用给定现金流和折现率完成一次 DCF 估值。"
- "你是否有 cashflow-valuation 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/cashflow-valuation
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
