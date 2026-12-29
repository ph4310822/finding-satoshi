#!/bin/bash
# usage: cdx.sh <url-pattern> [extra cdx params...]
# compact, retries when Internet Archive returns the "Temporarily Offline" page
url="$1"; shift
out=/tmp/cdx_$$.txt
for i in 1 2 3 4 5; do
  curl -sS -m 90 "https://web.archive.org/cdx/search/cdx?url=${url}&output=text&$*" -o "$out"
  if grep -q "Temporarily Offline" "$out" 2>/dev/null; then
    sleep $((i*3)); continue
  fi
  break
done
if grep -q "Temporarily Offline" "$out" 2>/dev/null; then echo "[IA offline after 5 tries]"; else head -n 80 "$out"; fi
rm -f "$out"
