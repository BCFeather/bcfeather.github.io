#!/bin/sh
# Link the tracked hooks in scripts/hooks into .git/hooks.
# Run once after cloning, or again after a hook changes.

cd "$(git rev-parse --show-toplevel)" || exit 1

for hook in scripts/hooks/*; do
    name=$(basename "$hook")
    cp "$hook" ".git/hooks/$name"
    chmod +x ".git/hooks/$name"
    echo "installed .git/hooks/$name"
done