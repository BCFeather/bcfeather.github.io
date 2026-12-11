#!/usr/bin/env bash
# Publish an already-built public/ directory to gh-pages, then dispatch the deploy.
set -euo pipefail
cd /home/user/Doubao/chats/38448924076113666/repo
: "${GITHUB_TOKEN:?GITHUB_TOKEN is not set}"

work="$(mktemp -d)"
cp -a public/. "$work"/
touch "$work/.nojekyll"
cd "$work"
git init -q
git checkout -q -b gh-pages
git config user.name "BCFeather"
git config user.email "baoczhe@users.noreply.github.com"
git add -A
git commit -q -m "Publish site $(date -u +%Y-%m-%dT%H:%M:%SZ)"
git remote add origin "https://x-access-token:${GITHUB_TOKEN}@github.com/BCFeather/bcfeather.github.io.git"
git push -q --force origin gh-pages
echo "pushed $(find . -type f | wc -l) files to gh-pages"

curl -sS -X POST \
  -H "Authorization: Bearer ${GITHUB_TOKEN}" \
  -H "Accept: application/vnd.github+json" \
  "https://api.github.com/repos/BCFeather/bcfeather.github.io/actions/workflows/publish-prebuilt.yml/dispatches" \
  -d '{"ref":"main"}' -o /dev/null -w "dispatch %{http_code}\n"
cd /
rm -rf "$work"
echo done
