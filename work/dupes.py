import os,re,itertools,difflib,collections
d='content/posts'
f=sorted(x for x in os.listdir(d) if x.endswith('.md'))
def norm(s):
    s=re.sub(r'\.md$','',s); s=re.sub(r'^\d{4}-\d{2}-\d{2}-','',s)
    return s.lower()
g=collections.defaultdict(list)
for x in f: g[x[:7]].append(x)
out=[]
for m,items in g.items():
    for a,b in itertools.combinations(items,2):
        r=difflib.SequenceMatcher(None,norm(a),norm(b)).ratio()
        if r>0.6: out.append((round(r,3),a,b))
out.sort(reverse=True)
for p in out: print(p[0],p[1],'||',p[2])
print('pairs',len(out))
for y in ['2021','2022','2023','2024','2025','2026']: print(y,len([x for x in f if x.startswith(y)]), 'months')
