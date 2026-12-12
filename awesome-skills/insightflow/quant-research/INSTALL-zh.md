# 在 InsightFlow 中安装 量化研究

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：需要 Python、历史数据集、回测/统计库和足够安全的样本外验证环境。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/quant-research
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/quant-research ~/.agents/skills/quant-research
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "把因子假设转成可复现的样本外回测方案。"
- "你是否有 quant-research 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/quant-research
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
