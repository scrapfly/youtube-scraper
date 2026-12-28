#!/usr/bin/env bash
# Stage the maintained files from a full checkout of the collection.
set -euo pipefail
upstream=${1:?Pass the path to the source repository}
prefix=youtube-scraper
source_sha=$(git -C "$upstream" rev-parse --verify 'HEAD^{commit}')
previous=$(awk '$1=="source" {print $2}' UPSTREAM)
[[ $previous =~ ^[0-9a-f]{40}$ ]]
git -C "$upstream" merge-base --is-ancestor "$previous" "$source_sha"
git diff --quiet HEAD --
# Review the required job list if the upstream test contract changed.
git -C "$upstream" diff --quiet "$previous" "$source_sha" -- "$prefix/test.py"
git -C "$upstream" diff --quiet "$previous" "$source_sha" -- LICENSE
test "$(git hash-object LICENSE)" = "$(git -C "$upstream" rev-parse "$source_sha:LICENSE")"
tree=$(git -C "$upstream" rev-parse "$source_sha:$prefix")
split=$(git -C "$upstream" subtree split --quiet --prefix="$prefix" "$source_sha")
test "$(git -C "$upstream" rev-parse "$split^{tree}")" = "$tree"

for file in youtube.py run.py pyproject.toml; do
  test "$(git -C "$upstream" ls-tree "$split" -- "$file" | cut -d' ' -f1)" = 100644
  test -f "$file" && test ! -L "$file" || exit 1
  test "$(git hash-object "$file")" = "$(git -C "$upstream" rev-parse "$previous:$prefix/$file")"
done

if git -C "$upstream" diff --quiet "$previous" "$source_sha" -- "$prefix/youtube.py" "$prefix/run.py" "$prefix/pyproject.toml"; then
  echo "No module or dependency change at $source_sha ($tree)."
  exit 0
fi
for file in youtube.py run.py pyproject.toml; do
  git -C "$upstream" show "$split:$file" > "$file"
done
printf 'source %s\nprefix %s\nsplit %s\ntree %s\n' "$source_sha" "$prefix" "$split" "$tree" > UPSTREAM
git add -- youtube.py run.py pyproject.toml UPSTREAM
git diff --cached --check
git diff --cached --stat
