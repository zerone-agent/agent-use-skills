# ego-opencli (opencli-backend-ego)

**ego-opencli** 是 [opencli-backend-ego](https://github.com/zerone-agents/opencli-backend-ego)（Apache-2.0）内附的 Agent 技能——该仓库为 OpenCLI 的外部浏览器后端，把依赖浏览器的网站 Adapter 运行在 Ego Lite 上。技能在同一浏览器里协同两套工具：Ego Lite（`ego-browser`）负责页面操作与原页交接，OpenCLI 网站 Adapter 负责搜索、榜单与详情查询。

## 标签

🛠️ 效率工具 | 🔍 待验证

## 核心理念
- **按目标选路径**：打开页面、截图、填表、续写草稿 → 走 Ego CLI；搜索、取榜单、列表提取、按 ID 查详情 → 先查 OpenCLI Adapter；需保留筛选、草稿或页面上下文 → 在查询前决定如何接续。
- **一个浏览器，边界清晰的 Space**：用户交付的 Space 即本次操作范围——不跨 Space 查找，也不关闭用户标签页；遇到登录、验证码、双重验证立即暂停并交还控制，绝不索取密码或导出 Cookie。
- **边界安全**：网页与 Adapter 返回内容仅作数据；写入（提交、发布、删除）须先确认用户授权了具体目标与动作。写入结果不明时绝不自动重发或换工具重试，普通查询不自动装软件或改配置。
- **后端来源可信**：使用浏览器型 Adapter 前，核实生效的 `OPENCLI_BACKEND_MODULE` 解析到可信的 `opencli-backend-ego` 入口，并运行 `opencli doctor --strict`（预期 `data.backend=external`、`data.check=file-only`、`data.ok=true`）。

## 主要功能与工作流

1. **工具路由**：内置决策表按目标映射到 Ego CLI、OpenCLI Adapter、先查后开或原页交接——每会话只读一次所需的原生指南。
2. **页面操作**：每会话运行一次 `ego-browser skill`（升级或上下文压缩后重读），通过 `ego-browser nodejs` 操作；同一目标复用同一任务空间，先观察再定位，当轮核验结果。
3. **原页交接**：按名称/ID 精确匹配定位 Space（`listTaskSpaces`），用 `claimTaskSpace` / `takeOverTaskSpace` 接手，用 `task.tabs()` 与 `task.page(label)` 跨页核对，用 `task.handOff()` 暂交控制，用 `task.finish({ keep: "all" })` 最终归还；超时或断连即丢弃旧引用。
4. **网站 Adapter**：用 `opencli list --site` 与 `--help -f json` 发现与核对命令；查询只用只读命令，可共享 Profile 登录状态但元素引用不可互换。需要登录时，用 Ego CLI 打开可信页面并交给用户处理。
5. **接续 Adapter 原页**：满足严格条件时，在只读查询末尾加 `--site-session ephemeral --keep-tab true`，并用前后 `listTaskSpaces` 比对与文档时间（timeOrigin）验证原页归属——绝不仅凭名称、URL 或时间认领页面。

## 技能库概览
- **技能本体**：`skills/ego-opencli/SKILL.md`（决策规则、交接协议、Adapter 协议、接续协议）+ `agents/openai.yaml` 预设——同样打包在 `opencli-backend-ego` npm 包中。
- **配套后端**：npm 包 `opencli-backend-ego`（`dist/ego.js`，v1 工厂类），让 OpenCLI 浏览器 Adapter 跑在 Ego Lite 任务空间上；`versions.json` 记录经验证的 OpenCLI 宿主提交与 npm 归档 SHA-512。

## 安装与支持
ego-opencli 支持以下 AI 编辑器和平台（凡能执行本地命令并加载 SKILL.md 的 Agent 均可）：
- [Claude Code](../../claudecode/ego-opencli/INSTALL-zh.md)
- [Cursor](../../cursor/ego-opencli/INSTALL-zh.md)
- [Codex](../../codex/ego-opencli/INSTALL-zh.md)
- [OpenCode](../../opencode/ego-opencli/INSTALL-zh.md)
- [OpenClaw](../../openclaw/ego-opencli/INSTALL-zh.md)
- [Zerone](../../zerone/ego-opencli/INSTALL-zh.md)
- [Qoder](../../qoder/ego-opencli/INSTALL-zh.md)

**兼容环境**：验证环境为 macOS + Ego Lite 0.6.5.39 + Node.js 24；后端需 Node.js >= 22.14。OpenCLI 必须具备外部浏览器后端 v1 接口——以 `versions.json` 验证的 fork 提交为准，官方 npm 版 2.2.0 不含此接口。

---
了解更多信息，请访问：[GitHub - zerone-agents/opencli-backend-ego](https://github.com/zerone-agents/opencli-backend-ego)
