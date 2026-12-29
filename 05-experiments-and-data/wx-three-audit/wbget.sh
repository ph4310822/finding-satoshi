#!/bin/bash
# usage: wbget.sh <timestamp> <url> <outfile>
ts="$1"; url="$2"; out="$3"
for i in 1 2 3 4 5; do
  code=$(curl -sS -L -m 90 -o "$out" -w "%{http_code}" -A "Mozilla/5.0" "https://web.archive.org/web/${ts}id_/${url}")
  if [ "$code" = "200" ] && ! grep -q "Temporarily Offline" "$out" 2>/dev/null; then
    echo "$ts $url -> HTTP $code, $(wc -c < "$out") bytes, saved $out"; exit 0
  fi
  sleep $((i*4))
done
echo "$ts $url -> FAILED (last HTTP $code)"; exit 1
