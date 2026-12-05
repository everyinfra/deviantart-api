#!/usr/bin/env bash
# DeviantArt API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the DeviantArt API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search "fantasy art"
#   bash examples/curl.sh popular
#   bash examples/curl.sh gallery pixelbypixel # 用户名 / a username
#   bash examples/curl.sh profile pixelbypixel # 用户名 / a username
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|popular|gallery|profile> <value>"}
value=${2:-}
need() { [ -n "$value" ] || { echo "value: a keyword or a username" >&2; exit 2; }; }

case "$action" in
  search)            need; params="{\"keyword\":\"$value\"}" ;;
  popular)           params="{}" ;;
  gallery | profile) need; params="{\"username\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, popular, gallery or profile)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"deviantart\",\"action\":\"$action\",\"params\":$params}"
echo
