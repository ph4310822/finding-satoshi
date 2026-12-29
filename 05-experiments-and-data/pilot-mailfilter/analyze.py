#!/usr/bin/env python3
"""句号后双空格辨别力实测（pipermail mbox 解析）

输入：metzdowd.com pipermail/cryptography 的月度 mbox (.txt.gz)
输出：
  1) 每条消息的作者、词数、句界数、双空格句界数
  2) 按作者聚合，给出双空格率排行
方法口径（与 satoshi-profile.md 保持一致，但这里独立实现，见 report 中的说明）：
  - 只统计正文（去掉 header、去掉以 '>' 开头的引用行、去掉签名区）
  - 句界定义：标点 [.!?] （可选跟一个引号/括号）后面紧跟 1 个以上空格，且空格后是非空格字符
  - 双空格 = 该句界后是 >=2 个空格
  - 只在同一物理行内统计（mbox 不做硬换行，但行尾空格不计为句界）
"""
import gzip, glob, re, sys, json, collections

SENT = re.compile(r'[.!?]["\')\]]?( +)(?=\S)')


def strip_quotes_and_sig(body: str) -> str:
    out = []
    for line in body.split('\n'):
        s = line.strip()
        if s.startswith('>'):
            continue
        if s in ('--', '-- ', '--' + ' '):
            break
        if re.fullmatch(r'-{3,}', s):
            break
        out.append(line)
    return '\n'.join(out)


def parse_mbox_dir(pattern):
    msgs = []
    for f in sorted(glob.glob(pattern)):
        raw = gzip.open(f, 'rt', encoding='utf-8', errors='replace').read()
        for chunk in re.split(r'\n(?=From )', raw):
            if not chunk.startswith('From '):
                continue
            hdr, sep, body = chunk.partition('\n\n')
            if not sep:
                hdr, sep, body = chunk.partition('\n')
            frm = re.search(r'^From: (.+)$', hdr, re.M)
            subj = re.search(r'^Subject: (.+)$', hdr, re.M)
            date = re.search(r'^Date: (.+)$', hdr, re.M)
            msgs.append(dict(
                file=f,
                frm=(frm.group(1).strip() if frm else '?'),
                subj=(subj.group(1).strip() if subj else '?'),
                date=(date.group(1).strip() if date else '?'),
                body=body,
            ))
    return msgs


def author_of(frm: str) -> str:
    m = re.search(r'\(([^()]+)\)\s*$', frm)
    if m:
        return m.group(1).strip()
    return re.sub(r'<[^>]*>', '', frm).strip() or frm


def main(pattern):
    msgs = parse_mbox_dir(pattern)
    per_msg = []
    agg = collections.defaultdict(lambda: dict(words=0, bounds=0, double=0, msgs=0, files=set()))
    for m in msgs:
        body = strip_quotes_and_sig(m['body'])
        # 只保留正文中作者自己写的行
        words = len(re.findall(r"[A-Za-z][A-Za-z'\-]*", body))
        bounds = double = 0
        for mo in SENT.finditer(body):
            # 排除小数点/缩写误判：前一个字符是字母
            start = mo.start()
            if start > 0 and body[start - 1].isdigit():
                continue
            bounds += 1
            if len(mo.group(1)) >= 2:
                double += 1
        a = author_of(m['frm'])
        if words >= 20 and bounds >= 3:
            per_msg.append(dict(author=a, file=m['file'], words=words, bounds=bounds, double=double,
                                date=m['date'], subj=m['subj'][:60]))
        ag = agg[a]
        ag['words'] += words
        ag['bounds'] += bounds
        ag['double'] += double
        ag['msgs'] += 1
        ag['files'].add(m['file'])
    return msgs, per_msg, agg


if __name__ == '__main__':
    pattern = sys.argv[1] if len(sys.argv) > 1 else '20*.txt.gz'
    minb = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    msgs, per_msg, agg = main(pattern)
    print(f"# messages={len(msgs)}  qualifying_msgs={len(per_msg)}  authors={len(agg)}")
    rows = []
    for a, v in agg.items():
        if v['bounds'] < minb:
            continue
        rows.append((v['double'] / v['bounds'], v['bounds'], v['double'], v['words'], v['msgs'], a))
    rows.sort(reverse=True)
    print(f"# authors with >= {minb} sentence boundaries: {len(rows)}")
    print("\n## 双空格率排行（作者 | 率 | 句界 | 双空格 | 词 | 消息数）")
    for r in rows[:40]:
        print(f"{r[0]*100:6.1f}%  {r[1]:5d}  {r[2]:5d}  {r[3]:6d}  {r[4]:3d}  {r[5]}")
    # 阈值统计
    for th in (0.9, 0.8, 0.7, 0.5):
        n = sum(1 for r in rows if r[0] >= th)
        print(f"# 双空格率 >= {th:.0%}: {n} 作者 / {len(rows)}")
    json.dump([dict(author=r[5], ratio=r[0], bounds=r[1], double=r[2], words=r[3], msgs=r[4]) for r in rows],
              open('author_doublespace.json', 'w'), ensure_ascii=False, indent=1)
