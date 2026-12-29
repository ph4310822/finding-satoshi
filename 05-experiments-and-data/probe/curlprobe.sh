#!/bin/bash
# usage: curlprobe.sh <listfile>  (lines: label|url)
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
while IFS='|' read -r label url; do
  [ -z "$url" ] && continue
  rm -f /tmp/cp.body; out=$(curl -sSL --max-time 25 --compressed -A "$UA" -o /tmp/cp.body -w "%{http_code}|%{size_download}|%{content_type}|%{url_effective}" "$url" 2>/dev/null)
  code=$(echo "$out" | cut -d'|' -f1); size=$(echo "$out" | cut -d'|' -f2); ct=$(echo "$out" | cut -d'|' -f3); eff=$(echo "$out" | cut -d'|' -f4)
  title=$(python3 -c "
import re,sys,html
try:
    b=open('/tmp/cp.body',errors='replace').read()
    m=re.search(r'(?is)<title[^>]*>(.*?)</title>',b)
    t=html.unescape(re.sub(r'\s+',' ',m.group(1))) if m else re.sub(r'\s+',' ',re.sub(r'(?s)<[^>]+>',' ',b))[:120]
    print(t[:110])
except Exception as e: print('')
")
  printf "%-40s http=%-4s size=%-9s %-28s | %s\n" "${label:0:40}" "${code:-ERR}" "${size:-0}" "${ct:0:28}" "$title"
done < "$1"
