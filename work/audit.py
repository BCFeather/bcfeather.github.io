import re,glob,json,collections
files=sorted(glob.glob('content/posts/*.md'))
rows=[]
for f in files:
    raw=open(f,encoding='utf-8').read()
    parts=raw.split('---',2)
    if len(parts)<3: rows.append((f,{'no_frontmatter':1})); continue
    fm,body=parts[1],parts[2]
    words=len(body.split())
    paras=[p for p in re.split(r'\n\s*\n',body.strip()) if p.strip()]
    d=collections.Counter()
    if words<480: d['short']=1
    if not (5<=len(paras)<=7): d['para_count']=1
    d['emdash']=len(re.findall(r'[—–]',body))
    d['curly']=len(re.findall(r"[‘’“”]",body))
    d['heading']=len(re.findall(r'(?m)^#{1,6}\s',body))
    d['bold']=len(re.findall(r'\*\*[^*]+\*\*',body))
    d['bullet']=len(re.findall(r'(?m)^\s*[-*+]\s+',body))
    d['link']=len(re.findall(r'\[[^\]]+\]\([^)]+\)',body))
    d['backtick']=len(re.findall(r'`',body))
    if body.count('\\(')!=body.count('\\)'): d['tex_unbalanced']=1
    if '$' in body: d['dollar_tex']=len(re.findall(r'\$',body))
    m=re.search(r'description:\s*"(.*)"',fm)
    desc=m.group(1) if m else ''
    if re.search(r'[\\^_$]',desc): d['desc_notation']=1
    if re.search(r'(?i)\bIn \*?[A-Z][A-Za-z&\s]{3,40}\*?,?\s+\d{1,2}\s+\w+\s+\d{4}',desc): d['desc_citation']=1
    if len(re.findall(r'[.!?](\s|$)',desc))>1: d['desc_multisent']=1
    d['toward']=len(re.findall(r'\btoward\b',body))
    d['aging']=len(re.findall(r'\baging\b',body))
    d['xray']=len(re.findall(r'\bx-ray\b',body))
    d['nvidia']=len(re.findall(r'\bNvidia\b',body))
    d['skhynix']=len(re.findall(r'\bSK Hynix\b',body))
    d['colontitle']=1 if re.match(r'title:\s*"[^"]*: ',fm) else 0
    d['theopen']=len([p for p in paras if p.startswith('The ')])
    if d['theopen']>2: d['theopen_over']=d['theopen']-2
    d['rather']=max(0,body.count('rather than')-2)
    d['notbut']=len(re.findall(r'\bnot\b[^.]{0,80}\bbut\b',body))*0
    d={k:v for k,v in d.items() if v}
    if d: rows.append((f,d))

agg=collections.Counter()
for f,d in rows:
    for k,v in d.items():
        if k in ('short','para_count','tex_unbalanced','desc_notation','desc_citation','desc_multisent','no_frontmatter'):
            agg[k]+=1
        else:
            agg[k]+=v
print('files with any issue:',len(rows),'of',len(files))
for k,v in agg.most_common(): print(f'{k:16} {v}')
json.dump({f:d for f,d in rows},open('work/audit.json','w'))
