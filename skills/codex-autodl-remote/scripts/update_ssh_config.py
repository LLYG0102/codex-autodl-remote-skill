#!/usr/bin/env python3
"""Update ~/.ssh/config with a stable Codex SSH alias."""

from __future__ import annotations

import argparse
import os
import re
import shlex
from pathlib import Path


def parse_ssh_command(command: str) -> dict[str, str]:
    parts = shlex.split(command)
    if not parts or parts[0] != "ssh":
        raise SystemExit("Expected a command starting with ssh")

    result: dict[str, str] = {}
    positional: list[str] = []
    i = 1
    while i < len(parts):
        part = parts[i]
        if part == "-p":
            i += 1
            result["port"] = parts[i]
        elif part.startswith("-p") and len(part) > 2:
            result["port"] = part[2:]
        elif part == "-i":
            i += 1
            result["identity"] = parts[i]
        elif part.startswith("-i") and len(part) > 2:
            result["identity"] = part[2:]
        elif part in {"-o", "-J", "-F", "-b", "-c", "-l"}:
            i += 1
            if part == "-l":
                result["user"] = parts[i]
        elif part.startswith("-"):
            pass
        else:
            positional.append(part)
        i += 1

    if not positional:
        raise SystemExit("Could not find USER@HOST in ssh command")

    target = positional[-1]
    if "@" in target:
        user, host = target.rsplit("@", 1)
        result["user"] = user
        result["host"] = host
    else:
        result["host"] = target

    result.setdefault("port", "22")
    result.setdefault("user", os.getenv("USER", "root"))
    return result


def expand_user_path(value: str | None) -> str | None:
    if value is None:
        return None
    return value.replace(str(Path.home()), "~", 1)


def build_block(alias: str, host: str, port: str, user: str, identity: str | None) -> str:
    lines = [
        f"Host {alias}",
        f"  HostName {host}",
        f"  Port {port}",
        f"  User {user}",
    ]
    if identity:
        lines.extend(
            [
                f"  IdentityFile {expand_user_path(identity)}",
                "  IdentitiesOnly yes",
            ]
        )
    lines.extend(
        [
            "  ServerAliveInterval 15",
            "  ServerAliveCountMax 3",
        ]
    )
    return "\n".join(lines) + "\n"


def replace_host_block(config: str, alias: str, block: str) -> str:
    lines = config.splitlines()
    out: list[str] = []
    i = 0
    host_re = re.compile(r"^\s*Host\s+(.+?)\s*$")
    while i < len(lines):
        match = host_re.match(lines[i])
        if match and alias in match.group(1).split():
            i += 1
            while i < len(lines) and not re.match(r"^\s*(Host|Match)\s+", lines[i]):
                i += 1
            continue
        out.append(lines[i])
        i += 1

    prefix = "\n".join(out).rstrip()
    if prefix:
        return prefix + "\n\n" + block
    return block


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ssh", required=True, help='Raw ssh command, e.g. "ssh -p 56590 root@host"')
    parser.add_argument("--alias", default="codex-gpu", help="Stable Host alias to write")
    parser.add_argument("--identity", help="IdentityFile path to use in ~/.ssh/config")
    parser.add_argument("--config", default="~/.ssh/config", help="SSH config path")
    parser.add_argument("--dry-run", action="store_true", help="Print the host block without writing")
    args = parser.parse_args()

    parsed = parse_ssh_command(args.ssh)
    identity = args.identity or parsed.get("identity")
    block = build_block(args.alias, parsed["host"], parsed["port"], parsed["user"], identity)

    if args.dry_run:
        print(block, end="")
        return

    config_path = Path(args.config).expanduser()
    config_path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    current = config_path.read_text() if config_path.exists() else ""
    config_path.write_text(replace_host_block(current, args.alias, block))
    config_path.chmod(0o600)
    print(f"Updated {config_path} with Host {args.alias}")


if __name__ == "__main__":
    main()
