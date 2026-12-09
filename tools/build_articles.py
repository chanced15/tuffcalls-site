import yaml,glob,json,os,sys,datetime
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
