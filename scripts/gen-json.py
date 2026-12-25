"""Reshape the Hugo JSON dump into the three index files the site expects."""
import json, os, io, sys, shutil, html

# Hugo's typographer writes entities into index.json (a straight apostrophe
# becomes &rsquo;), but the carousel and the search results insert these
# strings as text, so an entity arrives on screen as the literal "&rsquo;".
# Decode them once here, at the single point all three indexes pass through.
def text(value):
    return html.unescape(value or '')

# The content field goes through plainify, which escapes the already-escaped
# body a second time, so it needs one more pass than titles and descriptions.
def body(value):
    return html.unescape(text(value))

PUB = sys.argv[1] if len(sys.argv) > 1 else 'public'
src = os.path.join(PUB, 'index.json')
with io.open(src, encoding='utf-8') as fh:
    data = json.load(fh)

posts = data['p']  # already newest first

def month_abbr(iso):
    return iso  # replaced below

import datetime
import calendar
def parse(iso):
    return datetime.datetime.fromisoformat(iso)

def months_before(dt, months):
    y, m = dt.year, dt.month - months
    while m <= 0:
        m += 12
        y -= 1
    day = min(dt.day, calendar.monthrange(y, m)[1])
    return dt.replace(year=y, month=m, day=day)

# The featured carousel draws only from the last two months of publishing, so a
# post from 2022 cannot surface on the home page. The window ends at the newest
# post rather than at build time, which keeps a quiet week from emptying it.
FEATURED_WINDOW = 2
cutoff = months_before(parse(posts[0]['d']), FEATURED_WINDOW) if posts else None

search = []
featured = []
index = []
for p in posts:
    dt = parse(p['d'])
    search.append({
        'title': text(p['t']),
        'url': p['u'],
        'categories': p['c'],
        'tags': p['g'],
        'date': dt.strftime('%Y-%m-%d %H:%M:%S %z'),
        'content': body(p['x']),
    })
    if cutoff is None or dt >= cutoff:
        featured.append({
            'u': p['u'],
            't': text(p['t']),
            'd': '%d %s %d' % (dt.day, dt.strftime('%b'), dt.year),
            's': text(p['s']),
            'e': p.get('e', ''),
        })
    index.append({'t': text(p['t']), 'u': p['u'], 'd': dt.strftime('%Y%m%d')})

os.makedirs(os.path.join(PUB, 'assets/js/data'), exist_ok=True)
os.makedirs(os.path.join(PUB, 'assets/data'), exist_ok=True)

def dump(path, obj):
    with io.open(path, 'w', encoding='utf-8') as fh:
        json.dump(obj, fh, ensure_ascii=False, separators=(',', ':'))

dump(os.path.join(PUB, 'assets/js/data/search.json'), search)
dump(os.path.join(PUB, 'assets/data/featured.json'), {'p': featured})
dump(os.path.join(PUB, 'assets/data/posts-index.json'), {
    'n': len(posts),
    'c': data['c'],
    'a': posts[-1]['d'][:4] if posts else '',
    'b': posts[0]['d'][:4] if posts else '',
    'p': index,
})
os.remove(src)
print('search %d | featured %d (from %s) | index %d | categories %d' % (
    len(search), len(featured), cutoff.strftime('%Y-%m-%d') if cutoff else '-', len(index), data['c']))
