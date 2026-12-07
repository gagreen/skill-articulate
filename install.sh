#!/usr/bin/env bash
# Install the articulate skill globally for Claude Code and Codex.
set -eu
src="$(cd "$(dirname "$0")" && pwd)/articulate"
for dir in "$HOME/.claude/skills" "$HOME/.codex/skills"; do
  mkdir -p "$dir"
  rm -rf "$dir/articulate"
  rsync -a --exclude evals "$src/" "$dir/articulate/"
  echo "installed: $dir/articulate"
done
