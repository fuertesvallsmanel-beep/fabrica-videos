#!/usr/bin/env bash
# Puja Shorts acabats a la branca media amb nom NOU (la memòria cau de GitHub serveix el vell 5 min) i comprova l'md5.
# motor3d/puja.sh videos/S04-gener/hipo [més dirs] → URL per a vidIQ. Cada dir ha de passar «porta_short.py final».
set -euo pipefail
R="$(cd "$(dirname "$0")/.." && pwd)"; cd "$R"; S=$(date -u +%m%d%H%M); T=$(mktemp -d)
for d in "$@"; do python3 porta_short.py "$d" final >/dev/null || { echo "✗ $d no passa la porta final"; exit 1; }; done
git fetch -q origin media; git worktree prune; git worktree add -q --detach "$T/m" FETCH_HEAD; trap 'git -C "$R" worktree remove --force "$T/m"' EXIT
for d in "$@"; do cp "$d/short.mp4" "$T/m/$(basename "$d")_$S.mp4"; done
cd "$T/m"; git add -A; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "media: $*"; git push -q origin HEAD:media; sleep 3
for d in "$@"; do f="$(basename "$d")_$S.mp4"; u="https://raw.githubusercontent.com/fuertesvallsmanel-beep/fabrica-videos/media/$f"
  [ "$(md5sum < "$f")" = "$(curl -sf "$u" | md5sum)" ] && echo "✓ $u" || { echo "✗ md5 diferent: $u"; exit 1; }; done
