# 为 InsightFlow 安装 ego-browser

## 前提条件

- 已安装 InsightFlow
- 已安装 Node.js（用于 `npx`）
- macOS 系统（官网提供 Windows beta 版）

## 安装步骤

### 1. 安装技能

```bash
npx skills add github:CitroLabs/ego-lite/skills/ego-browser --agent universal -y -g
mkdir -p ~/.agents/skills
rm -f ~/.agents/skills/ego-browser
ln -s ~/.config/agents/skills/ego-browser ~/.agents/skills/ego-browser
```

`skills` CLI 会将技能安装到 Universal 全局目录。上述符号链接让 InsightFlow 发现技能，无需依赖自动检测。

### 2. 安装 ego lite 浏览器

技能依赖 ego lite 浏览器，并可自行引导安装：

```bash
sh ~/.agents/skills/ego-browser/scripts/install.sh
```

随后在 ego lite 应用中完成首次启动 onboarding：导入浏览器数据，并将 `ego-browser` 命令注册到 PATH（通常位于 `~/.local/bin`）。

首次启动完成后，将符号链接指向由应用管理的技能副本：

```bash
mkdir -p ~/.agents/skills
rm -f ~/.agents/skills/ego-browser
ln -s ~/.local/share/ego/ego-skills ~/.agents/skills/ego-browser
```

### 3. 验证安装

```bash
export PATH="$HOME/.local/bin:$PATH"
command -v ego-browser
ego-browser skill
```

重启 InsightFlow 后，尝试询问：

- "你是否有 ego-browser 技能？"

如果安装成功，InsightFlow 将自动识别并调用该技能。

## 更新

```bash
ego-browser upgrade
```

技能由 ego lite 应用统一管理，符号链接始终指向当前生效版本。

## 卸载

```bash
rm -f ~/.agents/skills/ego-browser
rm -rf ~/.config/agents/skills/ego-browser
```

如需彻底移除，请从「应用程序」中删除 `ego lite` 应用。

## 获取帮助

- 官网: https://lite.ego.app/
- 文档: https://lite.ego.app/document/en/docs/ego-browser
- GitHub: https://github.com/CitroLabs/ego-lite
- 提交问题: https://github.com/CitroLabs/ego-lite/issues
