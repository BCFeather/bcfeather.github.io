import os,re,itertools,collections
d='content/posts'
f=sorted(x for x in os.listdir(d) if x.endswith('.md'))
def body(x):
    t=open(os.path.join(d,x),encoding='utf-8').read()
    p=t.split('---',2)
    b=p[2] if len(p)>2 else t
    return set(re.findall(r"[a-z']+", b.lower()))
S={x:body(x) for x in f}
def jac(a,b):
    if not a or not b: return 0
    return len(a&b)/len(a|b)
g=collections.defaultdict(list)
for x in f: g[x[:7]].append(x)
out=[]
for m,items in g.items():
    for a,b in itertools.combinations(items,2):
        j=jac(S[a],S[b])
        if j>0.42: out.append((round(j,2),a,b))
out.sort(reverse=True)
for p in out[:40]: print(p[0],p[1],'||',p[2])
print('monthpairs',len(out))
# same day, different slug
byday=collections.defaultdict(list)
for x in f: byday[x[:10]].append(x)
multi=[(k,v) for k,v in byday.items() if len(v)>1]
print('days with >1 post:',len(multi))
for k,v in sorted(multi):
    print(k, len(v))
