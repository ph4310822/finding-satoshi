#!/bin/bash
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
cd "$(dirname "$0")/.." || exit 1
get(){ out="$1"; url="$2"; for i in $(seq 1 10); do code=$(curl -sS -L -m 300 -A "$UA" -o "$out.part" -w '%{http_code}' "$url" 2>/dev/null); size=$([ -f "$out.part" ] && wc -c < "$out.part" | tr -d ' ' || echo 0); if [ "$code" = "200" ] && [ "$size" -gt 10000 ]; then mv "$out.part" "$out"; echo "OK $code $size $url"; return 0; fi; rm -f "$out.part"; echo "retry $i code=$code size=$size $out" >&2; sleep $((i*3)); done; echo "FAIL $url"; return 1; }
get xmule_1.9.5.orig.tar.gz "https://snapshot.debian.org/archive/debian/20050312T000000Z/pool/main/x/xmule/xmule_1.9.5.orig.tar.gz"
get amaya_9.4.orig.tar.gz "https://snapshot.debian.org/archive/debian/20060303T000000Z/pool/main/a/amaya/amaya_9.4.orig.tar.gz"
get boinc_5.4.11.orig.tar.gz "https://snapshot.debian.org/archive/debian/20060829T000000Z/pool/main/b/boinc/boinc_5.4.11.orig.tar.gz"
