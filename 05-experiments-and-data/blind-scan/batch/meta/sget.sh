#!/bin/bash
# usage: sget.sh <outfile> <url> [tries]
out="$1"; url="$2"; tries="${3:-8}"
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
for i in $(seq 1 $tries); do
  code=$(curl -sS -L -m 240 -A "$UA" -H "Accept-Language: en-US,en;q=0.9" -o "$out" -w '%{http_code}' "$url" 2>/dev/null)
  size=$([ -f "$out" ] && wc -c < "$out" | tr -d ' ' || echo 0)
  if [ "$code" = "200" ] && [ "$size" -gt 200 ]; then echo "OK $code $size $url"; exit 0; fi
  echo "retry $i code=$code size=$size $url" >&2
  sleep $((i*4))
done
echo "FAIL code=$code size=$size $url"; exit 1
