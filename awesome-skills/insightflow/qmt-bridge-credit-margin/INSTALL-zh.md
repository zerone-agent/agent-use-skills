# 在 InsightFlow 中安装 两融信用账户

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：需要本地 QMT Bridge 服务、券商账户权限和融资融券业务开通状态。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/qmt-bridge-credit-margin
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/qmt-bridge-credit-margin ~/.agents/skills/qmt-bridge-credit-margin
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "查询这个信用账户的可用保证金和担保比例。"
- "你是否有 qmt-bridge-credit-margin 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/qmt-bridge-credit-margin
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
