# 在 InsightFlow 中安装 股票财报点评

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：需要财报、市场一致预期和估值数据；交付 DOCX/PDF 时另需文档渲染工具。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/equity-earnings-review
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/equity-earnings-review ~/.agents/skills/equity-earnings-review
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "撰写一份最新财报的卖方点评。"
- "你是否有 equity-earnings-review 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/equity-earnings-review
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
