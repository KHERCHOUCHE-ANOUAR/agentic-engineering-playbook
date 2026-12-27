#!/usr/bin/env bash
# Install the playbook into a repository.
#   ./install.sh <target-repo> [--force]
# Copies Claude Code hooks/skills/agents into .claude/, Copilot files into .github/, and the
# AGENTS.md / CLAUDE.md templates if the repo doesn't have them. Existing files are kept unless --force.
set -euo pipefail
SRC=$(cd "$(dirname "$0")" && pwd)
DST=${1:?usage: install.sh <target-repo> [--force]}
FORCE=${2:-}
[[ -d "$DST/.git" ]] || { echo "$DST is not a git repository" >&2; exit 1; }

copy() {  # copy <src> <dst>
  if [[ -e "$2" && "$FORCE" != "--force" ]]; then echo "  keep   ${2#"$DST"/}"; return; fi
  mkdir -p "$(dirname "$2")"; cp -R "$1" "$2"; echo "  write  ${2#"$DST"/}"
}

echo "Installing agentic-engineering-playbook into $DST"
for f in "$SRC"/claude/hooks/*; do copy "$f" "$DST/.claude/hooks/$(basename "$f")"; done
chmod +x "$DST"/.claude/hooks/* 2>/dev/null || true
for d in "$SRC"/claude/skills/*/; do copy "$d" "$DST/.claude/skills/$(basename "$d")"; done
for f in "$SRC"/claude/agents/*.md; do copy "$f" "$DST/.claude/agents/$(basename "$f")"; done
copy "$SRC/claude/settings.json" "$DST/.claude/settings.json"
copy "$SRC/copilot/copilot-instructions.md" "$DST/.github/copilot-instructions.md"
for f in "$SRC"/copilot/instructions/*.md; do copy "$f" "$DST/.github/instructions/$(basename "$f")"; done
for f in "$SRC"/copilot/prompts/*.md; do copy "$f" "$DST/.github/prompts/$(basename "$f")"; done
copy "$SRC/templates/AGENTS.md" "$DST/AGENTS.md"
copy "$SRC/templates/CLAUDE.md" "$DST/CLAUDE.md"
echo "Done. Next: fill in AGENTS.md placeholders and add a 'check-fast' Makefile target (or .claude/quality-gate)."
