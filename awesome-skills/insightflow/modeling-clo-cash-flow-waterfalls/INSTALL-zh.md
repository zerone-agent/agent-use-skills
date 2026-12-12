# 在 InsightFlow 中安装 CLO 现金流瀑布

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：需要 CLO 交易文件、资产池、分层条款和违约回收假设。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/modeling-clo-cash-flow-waterfalls
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/modeling-clo-cash-flow-waterfalls ~/.agents/skills/modeling-clo-cash-flow-waterfalls
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "用这些分层条款搭建 CLO 瀑布模型。"
- "你是否有 modeling-clo-cash-flow-waterfalls 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/modeling-clo-cash-flow-waterfalls
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
