#!/usr/bin/env python3
import argparse,json,pathlib,re
EXT={'.c','.cc','.cpp','.cxx','.h','.hh','.hpp','.C','.H'}
def metric(p):
 t=p.read_text(errors='replace'); ls=t.splitlines(); ifs=re.findall(r'\bif\s*\(([^\n)]*)\)',t)
 return {'file':str(p),'bytes':len(t.encode()),'lines':len(ls),'tab_lines':sum('\t' in x for x in ls),'four_space_lines':sum(bool(re.match(r'^    \S',x)) for x in ls),'if_total':len(ifs),'if_space':len(re.findall(r'\bif\s+\(',t)),'if_nospace':len(re.findall(r'\bif\(',t)),'brace_same':len(re.findall(r'\)\s*\{',t)),'brace_next':len(re.findall(r'\)\s*\n\s*\{',t)),'slash_comments':len(re.findall(r'//',t)),'block_comments':len(re.findall(r'/\*',t)),'c_classes':len(re.findall(r'\bclass\s+C[A-Z]\w*',t)),'bool_f':len(re.findall(r'\bbool\s+f[A-Z]\w*',t)),'null':len(re.findall(r'\bNULL\b',t)),'namespace':len(re.findall(r'\bnamespace\b',t)),'wx':len(re.findall(r'\bwx[A-Z_]\w*',t)),'openssl':len(re.findall(r'\b(?:EVP_|ECDSA|SHA256|RIPEMD|BN_)\w*',t))}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('root');ap.add_argument('--out',required=True);a=ap.parse_args(); root=pathlib.Path(a.root); rows=[metric(p) for p in root.rglob('*') if p.is_file() and p.suffix in EXT]; pathlib.Path(a.out).write_text(json.dumps(rows,ensure_ascii=False,indent=2)); print('files',len(rows))
if __name__=='__main__':main()
