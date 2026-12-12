# 在 InsightFlow 中安装 交易合规监控

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：需要订单、成交、账户和市场数据，以及适用的监控规则。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/managing-trade-surveillance
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/managing-trade-surveillance ~/.agents/skills/managing-trade-surveillance
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "分析这些交易警报是否存在操纵迹象。"
- "你是否有 managing-trade-surveillance 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/managing-trade-surveillance
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
