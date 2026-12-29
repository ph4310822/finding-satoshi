#!/bin/bash
# Fetch Debian snapshot metadata (package version list + srcfiles) with retries.
# usage: snapmeta.sh <pkg> [debian-version]
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
cd "$(dirname "$0")/.." || exit 1

get(){ # out url tries
  local out="$1" url="$2" tries="${3:-12}" code size i
  for i in $(seq 1 "$tries"); do
    code=$(curl -sS -L -m 60 -A "$UA" -H "Accept-Language: en-US,en;q=0.9" -H "Accept: application/json,text/html;q=0.9,*/*;q=0.8" -o "$out.part" -w '%{http_code}' "$url" 2>/dev/null)
    size=$([ -f "$out.part" ] && wc -c < "$out.part" | tr -d ' ' || echo 0)
    if [ "$code" = "200" ] && [ "$size" -gt 100 ]; then mv "$out.part" "$out"; echo "OK $code $size $url"; return 0; fi
    rm -f "$out.part"; sleep $((i*2))
  done
  echo "FAIL code=$code size=$size $url"; return 1
}

pkg="$1"; ver="$2"
get "meta/mr-$pkg.json" "https://snapshot.debian.org/mr/package/$pkg/" 12 || exit 1
if [ -n "$ver" ]; then
  safe=$(echo "$pkg/$ver" | tr '/~+' '___')
  get "meta/srcfiles-$safe.json" "https://snapshot.debian.org/mr/package/$pkg/$ver/srcfiles" 12 || exit 1
  get "meta/page-$safe.html" "https://snapshot.debian.org/package/$pkg/$ver/" 12 || true
fi
exit 0
