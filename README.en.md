# codex-autodl-remote-skill

[中文](README.md) | English

Connect an AutoDL SSH/GPU server to Codex as a remote project with one guided prompt.

This repository packages a tested AutoDL remote setup workflow as a Codex skill. It covers stable SSH aliases, password-to-key login, reverse SOCKS proxying through a local VPN/QuickQ connection, remote Codex installation, syncing the local `~/.codex/auth.json`, handling token expiration, and finally opening the remote directory as a Codex App remote project.

## Quick Start

If you are already talking to Codex, send this one sentence:

```text
Install this Codex skill from https://github.com/LLYG0102/codex-autodl-remote-skill on my machine, then use $codex-autodl-remote to connect my AutoDL server.
```

If you prefer a terminal one-liner:

```bash
curl -fsSL https://raw.githubusercontent.com/LLYG0102/codex-autodl-remote-skill/main/install.sh | bash
```

Restart Codex after installation, then ask:

```text
Use $codex-autodl-remote to connect this AutoDL server: ssh -p 56590 root@connect.example.com
```

Replace the example SSH command with your own AutoDL connection command.

## Why this exists

AutoDL and similar rented GPU servers usually have a few rough edges:

- Servers are temporary, and the host, port, or project path may change often.
- The server may not be able to access OpenAI/ChatGPT directly.
- Codex App SSH remote needs non-interactive SSH, so password-only login often fails.
- Remote `auth.json` can expire and cause `auth.openai.com/oauth/token` failures.
- Long-running jobs should run on the server, while the Codex interaction should stay in the local client.

This skill turns those steps into a reusable workflow. After installation, you can ask Codex:

```text
Use $codex-autodl-remote to connect this AutoDL server: ssh -p 56590 root@connect.example.com
```

Codex will guide you through SSH, proxy, authentication, directory, and project setup.

## Verified on AutoDL

This workflow came from a real AutoDL setup and has been verified for:

- Running `ssh -N -R 127.0.0.1:7891 codex-gpu` to route server traffic through the local Mac VPN/QuickQ exit.
- Using `socks5h://127.0.0.1:7891` on the server to reach `api.openai.com` and `auth.openai.com`.
- Installing Codex CLI on the remote server.
- Copying local `~/.codex/auth.json` to remote `~/.codex/auth.json` before login.
- Treating a reachable `auth.openai.com/oauth/token` plus Codex failure as a stale remote `auth.json` signal.
- Adding the AutoDL directory as a remote project in the local Codex App.

## Also useful for similar cloud servers

The skill is AutoDL-first, but the same workflow applies to:

- Other temporary SSH/GPU rental platforms
- Domestic or overseas Linux cloud servers
- SSH hosts with frequently changing ports or domains
- Remote Linux environments that need to borrow a local VPN exit to access OpenAI

If the server supports SSH and normal Linux user-space commands, this skill should be adaptable.

## Installation

Use the one-line installer:

```bash
curl -fsSL https://raw.githubusercontent.com/LLYG0102/codex-autodl-remote-skill/main/install.sh | bash
```

Or clone the repository and run:

```bash
./install.sh
```

The skill is installed to:

```text
${CODEX_HOME:-$HOME/.codex}/skills/codex-autodl-remote
```

Then start a new Codex session and invoke:

```text
Use $codex-autodl-remote to configure my AutoDL server
```

## Repository Layout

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

## Security Notes

Never commit these files or values:

- `~/.codex/auth.json`
- SSH private keys such as `~/.ssh/id_ed25519`
- Server passwords
- Proxy subscription links or VPN credentials

This repository stores only the workflow, scripts, and skill files. It should not contain your credentials.

## License

MIT
