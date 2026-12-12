# 在 InsightFlow 中安装 市场洞察报告

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：需要市场、消费者和竞争数据，以及 PDF/DOCX/PPTX 渲染工具。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/market-insight-report
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/market-insight-report ~/.agents/skills/market-insight-report
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "生成一份面向管理层的市场洞察报告。"
- "你是否有 market-insight-report 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/market-insight-report
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
