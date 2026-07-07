# codex-autodl-remote-skill

中文 | [English](README.en.md)

让 Codex 一句话带你把 AutoDL SSH/GPU 服务器接成本地 Codex remote project。

这个项目把一次完整跑通的 AutoDL 远程配置流程封装成 Codex skill：固定 SSH alias、密码登录改 SSH key、通过本机 VPN/QuickQ 做 SSH 反向 SOCKS 代理、远端安装 Codex、同步本机 `~/.codex/auth.json`、处理 token 过期，并最终在 Codex App 中把远端目录作为项目打开。

## 快速开始

如果你正在和 Codex 对话，直接把这一句发给 Codex：

```text
请从 https://github.com/LLYG0102/codex-autodl-remote-skill 安装这个 Codex skill 到本机，然后用 $codex-autodl-remote 帮我接入我的 AutoDL 服务器。
```

如果你想自己在终端一行安装：

```bash
curl -fsSL https://raw.githubusercontent.com/LLYG0102/codex-autodl-remote-skill/main/install.sh | bash
```

安装后重启 Codex，再说：

```text
用 $codex-autodl-remote 帮我接入这台 AutoDL 服务器：ssh -p 56590 root@connect.example.com
```

把示例里的 SSH 命令换成你的 AutoDL 连接命令即可。

## 为什么需要它

AutoDL 和类似租用 GPU 云服务器的场景通常有几个麻烦点：

- 服务器是临时的，端口、域名、路径经常变化。
- 服务器在国内网络环境中，直接登录或使用 Codex 可能访问不了 OpenAI/ChatGPT。
- Codex App 的 SSH remote 需要非交互式 SSH，密码登录经常失败。
- 远端 `auth.json` 可能过期，导致 `auth.openai.com/oauth/token` 报错。
- **长任务要在服务器上跑，但希望 Codex 的操作体验仍留在本地客户端。**

这个 skill 的目标是把这些步骤变成可复用流程。安装后，你可以直接对 Codex 说：

```text
用 $codex-autodl-remote 帮我接入这台 AutoDL 服务器：ssh -p 56590 root@connect.example.com
```

Codex 会按流程带你完成连接、代理、认证、目录和项目配置。

## 重点：AutoDL 已验证可运行

这个流程来自一次 AutoDL 实机配置，已经验证过这些关键环节：

- `ssh -N -R 127.0.0.1:7891 codex-gpu` 将云服务器流量转回本机 VPN/QuickQ 出口。
- 服务器上用 `socks5h://127.0.0.1:7891` 访问 `api.openai.com` 和 `auth.openai.com`。
- 安装远端 Codex CLI。
- 在登录前把本机 `~/.codex/auth.json` 上传到服务器 `~/.codex/auth.json`。
- 当 `auth.openai.com/oauth/token` 可 curl 通但 Codex 仍失败时，优先判断远端 `auth.json` 过期并重新同步。
- 在本地 Codex App 中把 AutoDL 目录配置成 remote project。

## 同样适用于其他云服务器

虽然项目优先面向 AutoDL，但流程也适用于类似环境：

- 其他临时 SSH/GPU 租赁平台
- 海外或国内云服务器
- 端口和域名经常变化的跳板式 SSH 主机
- 需要借用本机 VPN 出口访问 OpenAI 的远端 Linux 环境

只要远端能 SSH 登录，并且可以运行 Linux 用户态命令，就可以按这个 skill 改造。

## 安装

推荐直接用一行安装：

```bash
curl -fsSL https://raw.githubusercontent.com/LLYG0102/codex-autodl-remote-skill/main/install.sh | bash
```

或者克隆仓库后运行：

```bash
./install.sh
```

它会把 skill 安装到：

```text
${CODEX_HOME:-$HOME/.codex}/skills/codex-autodl-remote
```

安装后，新开一个 Codex 会话即可使用：

```text
用 $codex-autodl-remote 帮我配置这台 AutoDL 服务器
```

## 仓库结构

```text
.
├── README.md
├── README.en.md
├── install.sh
└── skills/
    └── codex-autodl-remote/
        ├── SKILL.md
        ├── agents/openai.yaml
        └── scripts/update_ssh_config.py
```

## 安全提醒

不要把下面这些文件或内容提交到 GitHub：

- `~/.codex/auth.json`
- SSH 私钥，例如 `~/.ssh/id_ed25519`
- 服务器密码
- 代理订阅链接或 VPN 凭据

这个仓库只保存流程、脚本和 skill，不保存你的实际凭据。

## License

MIT
