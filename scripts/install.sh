#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SOURCE_DIR="$REPO_ROOT/davinci"
TARGET_PARENT="$HOME/.agents/skills"
TARGET_DIR="$TARGET_PARENT/davinci"

if [[ ! -f "$SOURCE_DIR/SKILL.md" ]]; then
  echo "Missing source skill: $SOURCE_DIR/SKILL.md" >&2
  exit 1
fi

mkdir -p "$TARGET_PARENT"

if [[ -e "$TARGET_DIR" ]]; then
  BACKUP_DIR="${TARGET_DIR}.backup.$(date +%Y%m%d-%H%M%S)"
  echo "Existing install found. Moving it to:"
  echo "$BACKUP_DIR"
  mv "$TARGET_DIR" "$BACKUP_DIR"
fi

cp -R "$SOURCE_DIR" "$TARGET_DIR"

find "$TARGET_DIR" \( -name ".DS_Store" -o -name "__pycache__" -o -name "*.pyc" \) -prune -exec rm -rf {} +

python3 -m py_compile \
  "$TARGET_DIR/scripts/resolve_api_core.py" \
  "$TARGET_DIR/scripts/resolve_api_session.py"

find "$TARGET_DIR" \( -name ".DS_Store" -o -name "__pycache__" -o -name "*.pyc" \) -prune -exec rm -rf {} +

echo "Installed davinci skill to:"
echo "$TARGET_DIR"
