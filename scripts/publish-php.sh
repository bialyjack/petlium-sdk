#!/usr/bin/env bash
set -euo pipefail
[[ "$MIRROR" == bialyjack/petlium-sdk-php ]]
[[ "$GITHUB_REF_NAME" =~ ^php/v[0-9]+\.[0-9]+\.[0-9]+$ ]]
tag=${GITHUB_REF_NAME#php/}
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
umask 077
printf '%s\n' "$PHP_MIRROR_KEY" > "$work/key"
unset PHP_MIRROR_KEY
curl -fsS https://api.github.com/meta | jq -r '.ssh_keys[] | "github.com " + .' > "$work/hosts"
export GIT_SSH_COMMAND="ssh -i $work/key -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=$work/hosts"
git clone --branch main "git@github.com:$MIRROR.git" "$work/repo"
unzip -q artifacts/petlium-php.zip -d "$work/archive"
cd "$work/repo"
if git rev-parse --verify --quiet "refs/tags/$tag"; then
  git checkout --detach "refs/tags/$tag"
else
  git rm -rq --ignore-unmatch src composer.json README.md LICENSE
  cp -R "$work/archive/." .
  git add src composer.json README.md LICENSE
  git -c user.name=github-actions -c user.email=github-actions[bot]@users.noreply.github.com commit --allow-empty -m "Petlium PHP SDK $tag"
  git tag "$tag"
fi
diff -qr --exclude=.git "$work/archive" .
git push --atomic origin HEAD:refs/heads/main "refs/tags/$tag"
printf 'header = "Authorization: Bearer bialyjack:%s"\n' "$PACKAGIST_TOKEN" |
  curl -fsS --config - -H 'Content-Type: application/json' https://packagist.org/api/update-package \
    -d "{\"repository\":\"https://github.com/$MIRROR\"}" | jq -e '.status == "success"'
