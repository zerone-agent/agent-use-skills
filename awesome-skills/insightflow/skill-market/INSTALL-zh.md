# 在 InsightFlow 中安装 Skill Market

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 确保已安装 Python（推荐使用 `uv`，但非必须）

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

### 2. 创建符号链接

创建符号链接，使 InsightFlow 能够发现 skill-market 技能：

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/skill-market
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/skill-market ~/.agents/skills/skill-market
```

### 3. 验证安装

执行以下命令或重启 InsightFlow 后询问以验证是否安装成功：

```bash
python3 ~/.agents/agent-use-skills/awesome-skills/skills/skill-market/scripts/market.py list
```

或者在 InsightFlow 中尝试询问：
- "列出 skill market 上的所有可用技能"
- "你是否有 skill-market 技能？"

如果安装成功，InsightFlow 会自动识别并调用 Skill Market 技能工作流。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

删除符号链接即可卸载：

```bash
rm -rf ~/.agents/skills/skill-market
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues