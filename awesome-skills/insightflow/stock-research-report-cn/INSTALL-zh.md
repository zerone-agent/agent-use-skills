# 在 InsightFlow 中安装 证券研报生成

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：需要券商研报模板、公开资料检索与文档渲染工具。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/stock-research-report-cn
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/stock-research-report-cn ~/.agents/skills/stock-research-report-cn
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "生成一份券商风格的个股研究报告模板。"
- "你是否有 stock-research-report-cn 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/stock-research-report-cn
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
