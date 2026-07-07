#!/usr/bin/env bash
set -euo pipefail

skill_name="codex-autodl-remote"
repo_slug="LLYG0102/codex-autodl-remote-skill"
repo_ref="${CODEX_AUTODL_REMOTE_REF:-main}"
codex_home="${CODEX_HOME:-"$HOME/.codex"}"
target_dir="$codex_home/skills/$skill_name"
download_tmp_dir=""

cleanup() {
  if [ -n "$download_tmp_dir" ] && [ -d "$download_tmp_dir" ]; then
    rm -rf "$download_tmp_dir"
  fi
}
trap cleanup EXIT

find_local_skill_dir() {
  local script_dir
  script_dir="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd || pwd)"
  if [ -d "$script_dir/skills/$skill_name" ]; then
    printf '%s\n' "$script_dir/skills/$skill_name"
    return 0
  fi
  return 1
}

download_skill_dir() {
  local tmp_dir archive extracted skill_dir
  tmp_dir="$(mktemp -d)"
  download_tmp_dir="$tmp_dir"
  archive="$tmp_dir/source.tar.gz"
  curl -fsSL "https://github.com/$repo_slug/archive/refs/heads/$repo_ref.tar.gz" -o "$archive"
  tar -xzf "$archive" -C "$tmp_dir"
  extracted="$(find "$tmp_dir" -mindepth 1 -maxdepth 1 -type d | head -n 1)"
  skill_dir="$extracted/skills/$skill_name"
  if [ ! -d "$skill_dir" ]; then
    echo "Could not find skills/$skill_name in $repo_slug@$repo_ref" >&2
    exit 1
  fi
  printf '%s\n' "$skill_dir"
}

source_dir="$(find_local_skill_dir || download_skill_dir)"

mkdir -p "$codex_home/skills"
rm -rf "$target_dir"
cp -R "$source_dir" "$target_dir"
chmod +x "$target_dir/scripts/update_ssh_config.py"

echo "Installed $skill_name to $target_dir"
echo "Restart Codex, then invoke: Use \$$skill_name to configure my AutoDL server."
