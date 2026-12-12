# 在 InsightFlow 中安装 再保险管理

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：需要再保险合同、损失数据、费率和再保险人信用资料。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/managing-reinsurance-programs
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/managing-reinsurance-programs ~/.agents/skills/managing-reinsurance-programs
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "分析这套再保险分出结构的成本和风险。"
- "你是否有 managing-reinsurance-programs 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/managing-reinsurance-programs
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
