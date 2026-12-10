import yaml,glob,json,os,sys,datetime,re,shutil,html
root=sys.argv[1]
arts=[]
for f in sorted(glob.glob(os.path.join(root,'_articles','*.md'))):
    t=open(f,encoding='utf-8').read(); _,fm,body=t.split('---',2)
    m=yaml.safe_load(fm) or {}
    if m.get('ready') is not True: continue
    d=m.get('date'); d=d if isinstance(d,str) else str(d)
    iso=d.strip().replace(' ','T')
    if len(iso)==16: iso+=':00'
    if not iso.endswith(('Z','-06:00','-05:00')) and '+' not in iso[10:]: iso+='-06:00'
    arts.append(dict(id=os.path.basename(f)[:-3],sport=m.get('sport','other'),author=m.get('author','Chance Durheim'),date=iso,
      title=m.get('title',''),dek=m.get('dek',''),img=m.get('cover') or '',alt=m.get('cover_alt') or '',body=body.strip()))
arts.sort(key=lambda a:a['date'],reverse=True)
json.dump(arts,open(os.path.join(root,'articles.json'),'w',encoding='utf-8'),ensure_ascii=False)
print(len(arts),'articles')

# ---- share pages: /a/<id>/ with preview tags for X, Facebook, iMessage etc. ----
SITE='https://tuffcalls.com'
DEFAULT_IMG='/graphics/tuffcalls-card.jpg'
adir=os.path.join(root,'a')
shutil.rmtree(adir,ignore_errors=True)
def ab(u): return u if u.startswith('http') else SITE+'/'+u.lstrip('/')
for a in arts:
    img=a['img'] or DEFAULT_IMG  # no cover set -> Tuff Calls card
    e=lambda x: html.escape(str(x or ''),quote=True)
    url=f"{SITE}/a/{a['id']}/"
    desc=a['dek'] or 'Tuff Calls: takes on NASCAR, football, soccer, basketball and whatever else is on.'
    alt=a['alt'] or a['title']
    page=f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>{e(a['title'])} · Tuff Calls</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Tuff Calls">
<meta property="og:title" content="{e(a['title'])}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{e(ab(img))}">
<meta property="og:image:alt" content="{e(alt)}">
<meta property="article:published_time" content="{e(a['date'])}">
<meta property="article:author" content="{e(a['author'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@TuffCallsMedia">
<meta name="twitter:title" content="{e(a['title'])}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{e(ab(img))}">
<meta name="twitter:image:alt" content="{e(alt)}">
<meta http-equiv="refresh" content="0;url=/#{a['id']}">
<script>location.replace('/#{a['id']}');</script>
</head><body><p><a href="/#{a['id']}">{e(a['title'])}</a> · Tuff Calls</p></body></html>
"""
    os.makedirs(os.path.join(adir,a['id']),exist_ok=True)
    open(os.path.join(adir,a['id'],'index.html'),'w',encoding='utf-8').write(page)
print(len(arts),'share pages')
