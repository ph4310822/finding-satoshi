#!/usr/bin/env python3
import argparse, pathlib, re, json

def analyze(root):
    files=[p for p in pathlib.Path(root).rglob('*') if p.suffix.lower() in {'.c','.cc','.cpp','.cxx','.h','.hpp'}]
    text='\n'.join(p.read_text(errors='replace') for p in files)
    lines=text.splitlines(); nonempty=[x for x in lines if x.strip()]
    def count(p, flags=0): return len(re.findall(p,text,flags))
    ifs=re.findall(r'\bif\s*\(([^\n)]*)\)',text)
    if_space=sum(bool(re.match(r'\s',x)) for x in ifs)
    if_nospace=sum(bool(re.match(r'\S',x)) for x in ifs)
    brace_same=count(r'\)\s*\{')
    brace_next=count(r'\)\s*\n\s*\{')
    classes=re.findall(r'\bclass\s+(C[A-Z][A-Za-z0-9_]*)',text)
    return {
      'files':len(files),'lines':len(lines),'nonempty_lines':len(nonempty),
      'tabs':sum(x.count('\t') for x in lines),'tab_lines':sum('\t' in x for x in lines),
      'four_space_lines':sum(bool(re.match(r'^    \S',x)) for x in lines),
      'if_total':len(ifs),'if_inner_space':count(r'\bif\s+\('),'if_inner_nospace':count(r'\bif\('),
      'brace_same_line':brace_same,'brace_next_line':brace_next,
      'comments_slash':count(r'//'),'comments_block':count(r'/\*'),
      'c_prefix_classes':len(classes),'c_prefix_names':sorted(set(classes)),
      'bool_f':count(r'\bbool\s+f[A-Z]\w*'),'bool_b':count(r'\bBOOL\s+b[A-Z]\w*'),
      'null':count(r'\bNULL\b'),'nullptr':count(r'\bnullptr\b'),
      'namespace':count(r'\bnamespace\b'),'raw_pointer':count(r'\b(?:char|int|long|short|void|unsigned|float|double|[A-Z]\w*)\s*\*\s*\w+'),
      'wx':count(r'\bwx[A-Z_]\w*|wx-config'), 'openssl':count(r'\b(?:OpenSSL|EVP_|ECDSA|SHA256|RIPEMD|BN_)\w*'),
      'stl':count(r'\b(?:std::)?(?:vector|map|multimap|string|list|set)\b'),
      'include_cpp':count(r'^\s*#\s*include\s*[<"]',re.M),
      'copyright_lines': [x.strip() for x in lines if re.search(r'copyright|@author|author',x,re.I)][:20]
    }

def main():
 p=argparse.ArgumentParser();p.add_argument('root');p.add_argument('--out');a=p.parse_args(); d=analyze(a.root); print(json.dumps(d,ensure_ascii=False,indent=2));
 if a.out:pathlib.Path(a.out).write_text(json.dumps(d,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
