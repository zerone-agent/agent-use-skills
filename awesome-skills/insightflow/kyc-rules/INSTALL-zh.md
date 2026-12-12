# 在 InsightFlow 中安装 KYC 合规规则

## 前置条件

- 已安装 InsightFlow
- 已安装 Git
- 依赖说明：需要机构规则网格、已解析的 KYC 记录和审计留存环境。

## 安装步骤

### 1. 克隆 agent-use-skills 仓库

```bash
git clone https://github.com/Zerone-Agent/agent-use-skills.git ~/.agents/agent-use-skills
```

如果仓库已经存在，请在仓库目录内执行 `git pull`。

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/kyc-rules
ln -s ~/.agents/agent-use-skills/awesome-skills/skills/kyc-rules ~/.agents/skills/kyc-rules
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "对这条 KYC 记录应用风险规则并给出结论。"
- "你是否有 kyc-rules 技能？"

如果安装成功，InsightFlow 能够发现并调用该技能。

## 更新

```bash
cd ~/.agents/agent-use-skills
git pull
```

## 卸载

只删除该技能的符号链接：

```bash
rm -rf ~/.agents/skills/kyc-rules
```

## 获取帮助

- 提交问题：https://github.com/Zerone-Agent/agent-use-skills/issues
