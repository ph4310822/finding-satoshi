import socket, re, sys
MULTI = {"100","101","215","220","221","222","224","225","230","231"}
class N:
    def __init__(self, host="news.gmane.io", port=119, timeout=30):
        self.s=socket.create_connection((host,port),timeout=timeout)
        self.f=self.s.makefile('rb')
        self.greet=self.f.readline().decode(errors='replace').strip()
    def cmd(self, c):
        self.s.sendall((c+"\r\n").encode())
        line=self.f.readline().decode(errors='replace').rstrip('\r\n')
        code=line[:3]
        if code in MULTI:
            body=[]
            while True:
                l=self.f.readline().decode(errors='replace').rstrip('\r\n')
                if l=='.': break
                body.append(l)
            return line, body
        return line, []
    def close(self):
        try: self.s.sendall(b"QUIT\r\n")
        except Exception: pass
        self.s.close()
if __name__=="__main__":
    n=N()
    print("greet:", n.greet)
    for grp in sys.argv[1:]:
        line,_=n.cmd(f"GROUP {grp}")
        print("="*80); print(grp, "->", line)
        m=re.match(r'^211 (\d+) (\d+) (\d+)', line)
        if not m: continue
        count,low,high=map(int,m.groups())
        for art in (low, high):
            h,body=n.cmd(f"HEAD {art}")
            hdr="\n".join(body)
            d=re.search(r'^Date: (.*)$',hdr,re.M); subj=re.search(r'^Subject: (.*)$',hdr,re.M)
            print(f"  art {art} [{h[:3]}]: {(d.group(1) if d else 'NO-DATE')} | {(subj.group(1)[:60] if subj else '')}")
    n.close()
