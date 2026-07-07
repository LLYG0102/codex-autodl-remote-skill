#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
skill_name="codex-autodl-remote"
codex_home="${CODEX_HOME:-"$HOME/.codex"}"
target_dir="$codex_home/skills/$skill_name"

mkdir -p "$codex_home/skills"
rm -rf "$target_dir"
cp -R "$repo_dir/skills/$skill_name" "$target_dir"
chmod +x "$target_dir/scripts/update_ssh_config.py"

echo "Installed $skill_name to $target_dir"
echo "Restart Codex, then invoke: Use \\$$skill_name to configure my AutoDL server."
