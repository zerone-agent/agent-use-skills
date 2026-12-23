# 为 OpenCode 安装 ego-opencli

## 前提条件

- 已安装 [OpenCode](https://opencode.ai/)
- 已安装 Node.js >= 22.14
- 本机已安装 Ego Lite 且 `ego-browser` 可用——参见本仓库的 [Ego Browser 安装指南](../ego-browser/INSTALL-zh.md)（验证环境为 macOS + Ego Lite 0.6.5.39）
- 具备外部浏览器后端 v1 接口的 OpenCLI 版本——使用 `versions.json` 验证过的 [zerone-agent/OpenCLI](https://github.com/zerone-agent/OpenCLI) 提交（官方 npm 2.2.0 不含此接口）

## 安装步骤

### 1. 安装后端包（内含配套技能）

```bash
npm install --prefix ~/.config/opencode/opencli-backend-ego opencli-backend-ego
```

### 2. 链接技能到 OpenCode

```bash
mkdir -p ~/.config/opencode/skills
rm -rf ~/.config/opencode/skills/ego-opencli
ln -s ~/.config/opencode/opencli-backend-ego/node_modules/opencli-backend-ego/skills/ego-opencli ~/.config/opencode/skills/ego-opencli
```

### 3. 配置后端环境变量

在 OpenCode 执行命令的进程环境中，将 `OPENCLI_BACKEND_MODULE` 指向后端入口：

```bash
export OPENCLI_BACKEND_MODULE="$HOME/.config/opencode/opencli-backend-ego/node_modules/opencli-backend-ego/dist/ego.js"
```

如需持久生效，将该 export 加入 shell 配置或 Agent 启动器。注意：
- `OPENCLI_EGO_BROWSER` 可选（默认从 PATH 查找 `ego-browser`）。
- `OPENCLI_CDP_ENDPOINT` 与外部后端互斥——请在不同环境中隔离使用。

### 4. 验证安装

```bash
opencli doctor --strict
```

预期返回 `data.backend=external`、`data.check=file-only`、`data.ok=true`。注意：`doctor` 只检查配置与文件——完整验收请在 Agent 自己的 Space 中实际执行一次只读查询（如 `opencli bilibili hot --limit 2`）并确认页面清理。

重启 OpenCode 后，尝试询问：

- "do you have ego-opencli?"

## 更新

先核对 [versions.json](https://github.com/zerone-agents/opencli-backend-ego/blob/main/versions.json) 中的兼容版本锁定，再执行：

```bash
npm install --prefix ~/.config/opencode/opencli-backend-ego opencli-backend-ego@latest
```

## 卸载

```bash
rm -f ~/.config/opencode/skills/ego-opencli
rm -rf ~/.config/opencode/opencli-backend-ego
```

如曾写入 `OPENCLI_BACKEND_MODULE` 到 shell 配置，请一并移除。

## 获取帮助

- GitHub: https://github.com/zerone-agents/opencli-backend-ego
- 提交问题: https://github.com/zerone-agents/opencli-backend-ego/issues
