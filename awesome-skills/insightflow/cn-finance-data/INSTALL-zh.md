# 在 InsightFlow 中安装 中国金融数据

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：Python 3、`tushare` 包与有效的 Tushare Pro 访问凭证；凭证应放在本地环境变量或安全配置中。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/cn-finance-data
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/cn-finance-data ~/.agents/skills/cn-finance-data
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "帮我查询一家 A 股公司近 60 个交易日的日线行情。"
- "你是否有 cn-finance-data 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/cn-finance-data
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
