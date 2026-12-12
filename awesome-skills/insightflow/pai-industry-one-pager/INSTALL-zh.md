# 在 InsightFlow 中安装 行业一页纸

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：需要公开行业资料和公司披露；基础一页纸无需额外 API。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/pai-industry-one-pager
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/pai-industry-one-pager ~/.agents/skills/pai-industry-one-pager
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "为这个行业生成一页纸研究。"
- "你是否有 pai-industry-one-pager 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/pai-industry-one-pager
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
