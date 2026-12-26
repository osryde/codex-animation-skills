#!/usr/bin/env bash
# Links every skill in skills/ into ~/.agents/skills/ (for Codex)
# and runs the one-time kit setup. Re-run it after a git pull to pick up new skills.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST="${CODEX_SKILLS_DIR:-$HOME/.agents/skills}"
mkdir -p "$DEST"
for d in "$ROOT"/skills/*/; do
  name=$(basename "$d")
  if [ -e "$DEST/$name" ] || [ -L "$DEST/$name" ]; then
    [ "$DEST/$name" -ef "${d%/}" ] && continue
    echo "skip $name: $DEST/$name already exists"
    continue
  fi
  ln -sfn "${d%/}" "$DEST/$name"
  echo "linked \$$name"
done
bash "$ROOT/kit/setup.sh" "$@"
