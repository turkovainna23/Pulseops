#!/bin/bash
# check_site.sh - checks if a site responds with HTTP 200
# usage: ./check_site.sh https://example.com

URL="${1:-https://example.com}"

RESULT=$(curl -o /dev/null -s -m 10 -w "%{http_code} %{time_total}" "$URL")
CODE=$(echo "$RESULT" | awk '{print $1}')
TIME=$(echo "$RESULT" | awk '{print $2}')

if [ "$CODE" = "200" ]; then
    echo "OK: $URL -> $CODE (${TIME}s)"
    exit 0
else
    echo "FAIL: $URL -> $CODE (${TIME}s)"
    exit 1
fi
