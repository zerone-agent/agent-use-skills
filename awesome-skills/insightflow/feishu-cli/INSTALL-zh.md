# 为 InsightFlow 安装 Feishu CLI

## 前提条件

- 已安装 InsightFlow
- 已安装 Node.js（npm/npx）
- 已有飞书/Lark 账号（应用创建与授权在浏览器中完成）

## 安装步骤

### 1. 安装 lark-cli CLI

```bash
npm install -g @larksuite/cli
```

### 2. 安装 AI Agent Skills

```bash
npx skills add larksuite/cli -y -g --agent universal
mkdir -p ~/.agents/skills
for skill in "$HOME"/.config/agents/skills/lark-*; do
  [ -d "$skill" ] || continue
  name="${skill##*/}"
  rm -rf "$HOME/.agents/skills/$name"
  ln -s "$skill" "$HOME/.agents/skills/$name"
done
```

`skills` CLI 会将技能安装到 Universal 全局目录。上述循环把每个 `lark-*` 技能链接到
`~/.agents/skills/`，无需依赖自动检测。

### 3. 配置与登录

```bash
lark-cli config init --new
lark-cli auth login --recommend
```

两条命令都会输出授权链接——请在浏览器中完成设置。

### 4. 验证安装

```bash
lark-cli auth status
```

重启 InsightFlow 后，尝试询问：

- "帮我看看明天的飞书日程"

如果安装成功，InsightFlow 将自动识别并调用 lark-* 技能。

## 更新

```bash
npm update -g @larksuite/cli
npx skills add larksuite/cli -y -g --agent universal
```

重新执行第 2 步中的符号链接循环，以链接新增的技能。

## 卸载

```bash
rm -rf ~/.agents/skills/lark-*
rm -rf ~/.config/agents/skills/lark-*
npm uninstall -g @larksuite/cli
```

## 获取帮助

- GitHub: https://github.com/larksuite/cli
- 提交问题: https://github.com/larksuite/cli/issues
