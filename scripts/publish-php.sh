#!/usr/bin/env bash
set -euo pipefail
[[ "$MIRROR" == bialyjack/petlium-sdk-php ]]
[[ "$GITHUB_REF_NAME" =~ ^php/v[0-9]+\.[0-9]+\.[0-9]+$ ]]
: "${PACKAGIST_TOKEN:?Missing Packagist safe token}"
tag=${GITHUB_REF_NAME#php/}
# The mirror pulls the tested archive with its own repository-scoped GITHUB_TOKEN.
sha256sum artifacts/petlium-php.zip > php-publish.sha256
if gh release view "$GITHUB_REF_NAME" --json assets --jq '.assets[].name' | grep -Fxq php-publish.sha256; then
  gh release download "$GITHUB_REF_NAME" -p php-publish.sha256 -D "$RUNNER_TEMP"
  cmp "$RUNNER_TEMP/php-publish.sha256" php-publish.sha256
else
  gh release upload "$GITHUB_REF_NAME" php-publish.sha256
fi
url="https://github.com/$MIRROR.git"
for attempt in {1..60}; do
  if git ls-remote --exit-code "$url" "refs/tags/$tag"; then break; fi
  sleep 60
done
git ls-remote --exit-code "$url" "refs/tags/$tag"
printf 'header = "Authorization: Bearer bialyjack:%s"\n' "$PACKAGIST_TOKEN" |
  curl -fsS --config - -H 'Content-Type: application/json' https://packagist.org/api/update-package \
    -d "{\"repository\":\"https://github.com/$MIRROR\"}" | jq -e '.status == "success"'
