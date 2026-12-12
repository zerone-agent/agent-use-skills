# 在 InsightFlow 中安装 调研会议准备

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：需要公司资料、行业基准和公告/行情检索工具；基础问题清单无需外部 API。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/dd-meeting-prep
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/dd-meeting-prep ~/.agents/skills/dd-meeting-prep
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "为管理层调研会议准备问题清单。"
- "你是否有 dd-meeting-prep 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/dd-meeting-prep
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
