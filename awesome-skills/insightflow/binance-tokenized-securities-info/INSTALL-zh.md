# 在 InsightFlow 中安装 代币化证券信息

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：需要可访问 Binance Web3 的网络或 MCP 连接；地区限制可能影响可用性。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/binance-tokenized-securities-info
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/binance-tokenized-securities-info ~/.agents/skills/binance-tokenized-securities-info
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "查询这只代币化美股的链上行情和状态。"
- "你是否有 binance-tokenized-securities-info 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/binance-tokenized-securities-info
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
