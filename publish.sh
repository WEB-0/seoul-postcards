#!/usr/bin/env bash
set -euo pipefail

cd "$GITHUB_WORKSPACE"
python3 "$GITHUB_ACTION_PATH/seoul-pixel/render.py" \
  --theme "$POSTCARD_THEME" --output profile --readme README.md

image="profile/${POSTCARD_THEME}.png"
git add -- README.md "$image"
if git diff --cached --quiet -- README.md "$image"; then
  echo "The postcard is up to date."
  exit 0
fi
git -c user.name='github-actions[bot]' \
    -c user.email='41898282+github-actions[bot]@users.noreply.github.com' \
    commit --only -m "Refresh Seoul postcard ($POSTCARD_THEME)" -- README.md "$image"
git pull --rebase
git push
