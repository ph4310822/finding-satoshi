#!/usr/bin/env python3
"""多轴文字指纹漏斗实测：在同期密码学邮件列表存档上，量出「能收多窄」。

对每个作者（达到最小样本量者）计算：
  1. 句号后双空格率
  2. 平均句长（词）
  3. em dash（— U+2014 或 —— ）出现次数
  4. ' -- '（双连字符破折号）出现次数
  5. e-mail / email 计数
  6. 英美拼写混用（colour/color、-ise/-ize）
  7. 第一人称单数 I vs 复数 we/our/us
并计算在「Satoshi 画像多轴同时约束」下还剩多少作者。
"""
import gzip, glob, re, sys, json, collections

SENT = re.compile(r'[.!?]["\')\]]?( +)(?=\S)')


def strip_quotes_and_sig(body: str) -> str:
    out = []
    for line in body.split('\n'):
        s = line.strip()
        if s.startswith('>'):
            continue
        if re.fullmatch(r'-{2,3}', s):
            break
        if re.fullmatch(r'-{3,}', s):
            break
        out.append(line)
    return '\n'.join(out)


def parse(pattern):
    for f in sorted(glob.glob(pattern)):
        raw = gzip.open(f, 'rt', encoding='utf-8', errors='replace').read()
        for chunk in re.split(r'\n(?=From )', raw):
            if not chunk.startswith('From '):
                continue
            hdr, sep, body = chunk.partition('\n\n')
            if not sep:
                hdr, sep, body = chunk.partition('\n')
            frm = re.search(r'^From: (.+)$', hdr, re.M)
            yield (frm.group(1).strip() if frm else '?'), body, f


def author_of(frm: str) -> str:
    m = re.search(r'\(([^()]+)\)\s*$', frm)
    if m:
        return m.group(1).strip()
    return re.sub(r'<[^>]*>', '', frm).strip() or frm


def feats(body):
    words_all = re.findall(r"[A-Za-z][A-Za-z'\-]*", body)
    words = len(words_all)
    bounds = double = 0
    for mo in SENT.finditer(body):
        if mo.start() > 0 and body[mo.start() - 1].isdigit():
            continue
        bounds += 1
        if len(mo.group(1)) >= 2:
            double += 1
    sentences = max(1, bounds)
    return dict(
        words=words, bounds=bounds, double=double,
        avg_sent=words / sentences,
        emdash=body.count('\u2014'),
        ddash=len(re.findall(r'(?<!\w)--(?!\w)', body)),
        email_hyph=len(re.findall(r'\be-mail', body, re.I)),
        email_plain=len(re.findall(r'(?<!-)\bemail', body, re.I)),
        brit=len(re.findall(r'\b(colour|favour|neighbour|behaviour|centre|organise|recognise|analyse)\b', body, re.I)),
        amer=len(re.findall(r'\b(color|favor|neighbor|behavior|center|organize|recognize|analyze)\b', body, re.I)),
        first_i=len(re.findall(r'(?<![\w\'])I(?![\w\'])', body)),
        first_we=len(re.findall(r'\b(we|our|us|We|Our|Us)\b', body)),
    )


def main(pattern, minbounds=100):
    agg = collections.defaultdict(lambda: collections.Counter())
    msgs = collections.Counter()
    for frm, body, f in parse(pattern):
        a = author_of(frm)
        body = strip_quotes_and_sig(body)
        if len(re.findall(r'[A-Za-z]', body)) < 50:
            continue
        ft = feats(body)
        agg[a].update(ft)
        msgs[a] += 1

    rows = []
    for a, c in agg.items():
        if c['bounds'] < minbounds:
            continue
        rows.append(dict(
            author=a, msgs=msgs[a], words=c['words'], bounds=c['bounds'],
            dbl=c['double'] / c['bounds'],
            avg_sent=c['words'] / c['bounds'],   # 聚合后重算，避免把逐条平均句长相加
            emdash=c['emdash'], ddash=c['ddash'],
            email_hyph=c['email_hyph'], email_plain=c['email_plain'],
            brit=c['brit'], amer=c['amer'],
            first_i=c['first_i'], first_we=c['first_we'],
        ))
    rows.sort(key=lambda r: -r['dbl'])
    print(f"# 作者总数(按 From) = {len(agg)}   达到 >= {minbounds} 句界者 = {len(rows)}")
    print("\n## 双空格率排行前 25")
    print("率      句界   词     均句长  —   --   e-mail email  brit amer  I   we/our  作者")
    for r in rows[:25]:
        print(f"{r['dbl']*100:5.1f}% {r['bounds']:6d} {r['words']:6d} {r['avg_sent']:6.1f}"
              f" {r['emdash']:3d} {r['ddash']:4d} {r['email_hyph']:5d} {r['email_plain']:5d}"
              f" {r['brit']:5d} {r['amer']:4d} {r['first_i']:4d} {r['first_we']:5d}  {r['author']}")

    print("\n## 逐轴淘汰（在各轴同时按 Satoshi 画像约束时剩下的作者数）")
    s1 = [r for r in rows if r['dbl'] >= 0.90]
    print(f"A 双空格 >= 90%                                  : {len(s1)}")
    s2 = [r for r in s1 if r['emdash'] == 0]
    print(f"B 且 em dash = 0                                 : {len(s2)}")
    s3 = [r for r in s2 if r['avg_sent'] <= 20]
    print(f"C 且 平均句长 <= 20 词                           : {len(s3)}")
    s4 = [r for r in s3 if (r['email_plain'] == 0 or r['email_hyph'] >= r['email_plain'])]
    print(f"D 且 用 e-mail 而非 email                        : {len(s4)}")
    s5 = [r for r in s4 if r['first_i'] >= r['first_we']]
    print(f"E 且 第一人称单数 I >= we/our/us                 : {len(s5)}")
    print("\n## 通过全部 E 层的作者")
    for r in s5:
        print(f"  {r['dbl']*100:5.1f}%  句界{r['bounds']:5d}  词{r['words']:6d}  均句{r['avg_sent']:5.1f}  "
              f"e-mail {r['email_hyph']}/{r['email_plain']}  I {r['first_i']}/we {r['first_we']}  {r['author']}")

    json.dump(rows, open('author_multiaxis.json', 'w'), ensure_ascii=False, indent=1)
    print("\n# 已写出 author_multiaxis.json")


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '20*.txt.gz',
         int(sys.argv[2]) if len(sys.argv) > 2 else 100)
