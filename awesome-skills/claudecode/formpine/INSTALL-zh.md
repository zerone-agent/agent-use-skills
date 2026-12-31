# Claude Code · FormPine 在线表单与问卷

本地校验需要 macOS 或 Linux 和 Node.js 18 以上版本。云端操作需要产品账号和浏览器授权。请核对权限和额度消耗，分别确认发布和网站变更。

## 安装

在项目目录使用 npm。

```sh
npx skills add qiayanai/formpine --skill formpine -a claude-code
```

## 验证

进入安装后的技能目录，校验本地示例。返回的 valid 和 local 都应为 true。

```sh
PINE_NO_ACCOUNT=1 node scripts/formpine.mjs validate --file examples/event-registration.json
```

> 做一份工作坊报名表，场次必选，邮箱选填。先给我看预览，确认后再发布。

[GitHub](https://github.com/qiayanai/formpine)
