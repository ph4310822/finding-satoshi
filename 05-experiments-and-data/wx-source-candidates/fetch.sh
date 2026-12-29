#!/bin/bash
# usage: fetch.sh <outfile> <url>
out="$1"; url="$2"
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
for i in 1 2 3; do
  code=$(curl -sS -L -m 90 -A "$UA" -H "Accept-Language: en-US,en;q=0.9" -o "$out" -w "%{http_code}" "$url" 2>/dev/null)
  size=$(wc -c < "$out" | tr -d ' ')
  if [ "$code" = "200" ] && [ "$size" -gt 100 ]; then echo "OK $code $size $url"; exit 0; fi
  sleep $((i*3))
done
echo "FAIL $code $size $url"
