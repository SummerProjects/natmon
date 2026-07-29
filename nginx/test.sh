#!/usr/bin/env bash

set -e

check_status() {
  local name="$1"
  local url="$2"
  local expected="$3"

  actual=$(curl -s -o /dev/null -w "%{http_code}" "$url")

  if [ "$actual" = "$expected" ]; then
    echo "PASS: $name returned $actual"
  else
    echo "FAIL: $name returned $actual, expected $expected"
    exit 1
  fi
}

docker compose exec -T proxy nginx -t

check_status "Dashboard" "http://gxproject.test" "200"
check_status "Public website" "http://site.gxproject.test" "200"
check_status "File server authentication" "http://files.gxproject.test" "401"
check_status "Git authentication" "http://git.gxproject.test" "401"

echo
echo "All reverse-proxy tests passed."