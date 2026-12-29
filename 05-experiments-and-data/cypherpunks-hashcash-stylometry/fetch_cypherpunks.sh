#!/bin/bash
# Fetch cypherpunks yearly archives 1992-1998 from GitHub raw (Famicoman mirror)
set -u
OUT=cypherpunks-hashcash-stylometry/raw/cypherpunks
EV=cypherpunks-hashcash-stylometry/evidence
BASE="https://raw.githubusercontent.com/Famicoman/cypherpunks-mailing-list-archives/master/cryptome.org"
for y in 1992 1993 1994 1995 1996 1997 1998; do
  echo "=== cyp-$y.txt ==="
  curl -sS -m 900 --retry 3 -D "$EV/http-cyp-$y.headers.txt" \
    -w "cyp-%{filename_effective} http_code=%{http_code} size=%{size_download} bytes time=%{time_total}s\n" \
    -o "$OUT/cyp-$y.txt" "$BASE/cyp-$y.txt" \
  2>&1 | sed 's/^/  /'
done
echo "ALL DONE"
ls -l "$OUT"
