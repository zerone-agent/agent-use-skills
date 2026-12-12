# 安装 Obsidian CLI 技能（InsightFlow）

## 前提条件

- InsightFlow 已安装
- Git 已安装
- Obsidian Desktop v1.12.0+ 已安装且 CLI 已启用（Settings → Command line interface → 开启）

## 安装步骤

### 1. 克隆仓库

```bash
git clone https://github.com/pablo-mano/Obsidian-CLI-skill.git ~/.agents/Obsidian-CLI-skill
```

### 2. 创建符号链接

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/obsidian-cli
ln -s ~/.agents/Obsidian-CLI-skill/skills/obsidian-cli ~/.agents/skills/obsidian-cli
```

### 3. 验证安装

重启 InsightFlow，然后尝试询问：

- "读取我的每日笔记"
- "在我的笔记库中搜索会议笔记"
- "你是否有 obsidian-cli 技能？"

如果安装成功，InsightFlow 将自动识别并调用 Obsidian CLI 技能。

## 更新

```bash
cd ~/.agents/Obsidian-CLI-skill
git pull
```

## 卸载

```bash
rm -rf ~/.agents/skills/obsidian-cli
```

## 获取帮助

- GitHub: https://github.com/pablo-mano/Obsidian-CLI-skill
- 报告问题: https://github.com/pablo-mano/Obsidian-CLI-skill/issues
