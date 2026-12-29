#!/usr/bin/env python3
import argparse,json,subprocess,pathlib,collections,os,re
EXT=('.c','.cc','.cpp','.cxx','.h','.hh','.hpp')
def run(cmd,cwd): return subprocess.check_output(cmd,cwd=cwd,stderr=subprocess.DEVNULL,text=True)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('repo');ap.add_argument('--commit',required=True);ap.add_argument('--out',required=True);a=ap.parse_args(); root=pathlib.Path(a.repo)
 paths=run(['git','ls-tree','-r','--name-only',a.commit,'--','src'],str(root)).splitlines(); paths=[p for p in paths if p.endswith(EXT)]
 stats=collections.defaultdict(lambda: {'lines':0,'files':set()}); file_stats={}
 for i,p in enumerate(paths):
  try: out=run(['git','blame','--line-porcelain',a.commit,'--',p],str(root))
  except Exception: continue
  lines=out.splitlines(); cur=None; counts=collections.Counter(); j=0
  while j<len(lines):
   h=lines[j]
   if len(h)>=42 and re.match(r'^[0-9a-f]{40} \d+',h):
    cur=h[:40]; parts=h[40:].split(); n=int(parts[0]); author='?'; k=j+1
    while k<len(lines) and not (len(lines[k])>=42 and re.match(r'^[0-9a-f]{40} \d+',lines[k])):
     if lines[k].startswith('author '): author=lines[k][7:]
     k+=1
    counts[author]+=n; j=k
   else:j+=1
  total=sum(counts.values())
  file_stats[p]={'lines':total,'authors':counts}
  for au,n in counts.items(): stats[au]['lines']+=n; stats[au]['files'].add(p)
  if i%50==0: print(i,len(paths),flush=True)
 result={'commit':a.commit,'files_scanned':len(file_stats),'authors':{au:{'lines':v['lines'],'files':len(v['files'])} for au,v in stats.items()},'files':{p:{'lines':v['lines'],'authors':dict(v['authors'])} for p,v in file_stats.items()}}
 pathlib.Path(a.out).write_text(json.dumps(result,ensure_ascii=False,indent=2))
 print('done',len(file_stats),len(stats))
if __name__=='__main__':main()
