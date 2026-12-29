import json, re, html, subprocess, sys, urllib.request, ssl
CTX=ssl.create_default_context(); CTX.check_hostname=False; CTX.verify_mode=ssl.CERT_NONE
UA="curl/8.7.1"
def get(url, t=45):
    req=urllib.request.Request(url, headers={"User-Agent":UA})
    try:
        with urllib.request.urlopen(req, timeout=t, context=CTX) as r:
            return r.status, r.read(600000).decode("utf-8","replace")
    except Exception as e:
        return None, str(e)
def text(b):
    b=re.sub(r'(?s)<script.*?</script>|<style.*?</style>',' ',b)
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'(?s)<[^>]+>',' ',b))).strip()
for host in sys.argv[1:]:
    st, body = get(f"http://archive.org/wayback/available?url={host}&timestamp=20261222")
    ts=None
    try:
        d=json.loads(body); s=d.get("archived_snapshots",{}).get("closest"); ts=s["timestamp"] if s else None
    except Exception: pass
    if not ts:
        print(f"### {host}: NO WAYBACK SNAPSHOT ({st})"); continue
    st2, b2 = get(f"http://web.archive.org/web/{ts}id_/http://{host}/")
    print(f"### {host} last snap {ts} (fetch {st2})")
    print("   ", text(b2)[:420])
    print()
