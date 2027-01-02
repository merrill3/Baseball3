import sys,re,pickle,collections,json,glob
rows=pickle.load(open(sys.argv[1]+'/mine.pkl','rb')); C=collections.Counter()
for (y,gid,gt,inn,half,occ,outs,end,bat,made,basic,mods,av,pit) in rows:
    if gt!='regular': continue
    x=basic; m=re.match(r'^(K\d*|W|IW|I)\+(.*)$',basic)
    if m: x=m[2]
    sb=[{'2':2,'3':3,'H':4}[b] for b in re.findall(r'(?<![A-Z])SB([23H])',x)]
    cs=re.findall(r'(?:PO)?CS([23H])\(([^()]*)\)',x)
    for b,g in cs:
        if 'E' in g: C['CS with an error, runner safe (base %s)'%b]+=1; C['CS+E whole']+=1
        else: C['CS out']+=1
    if not sb: continue
    p=re.sub(r'[.>*]','',pit); po=bool(re.search(r'(?<!\+)[123]$',p)); lead=max(sb)
    if lead==4:
        C['steal of home plays']+=1
        if 2 in sb and 3 not in sb: C['home + second together (first and third)']+=1
        continue
    if po: continue
    err=bool(re.search(r'E\d',av+' '+basic)); extra=end[lead-1]-lead; third=(3 in occ) and lead==2; moved=err and (extra>0 or (third and end[3]==4))
    if len(sb)==2 and lead==3:
        C['double steals (third and second)']+=1
        if moved: C['double steal errors']+=1; C['  trailing runner ended at %d'%end[1]]+=1
    if lead==3 and len(sb)==1:
        C['single steals of third']+=1; C['single steals of third, errors']+=moved
        if 1 in occ: C['steal of third alone with first taken']+=1
    if lead==2 and third: C['second with third taken: man on third scored without any error']+= (not err and end[3]==4)
print(json.dumps(dict(sorted(C.items())),indent=0).replace('\n',' '))
T=collections.Counter()
for f in glob.glob(sys.argv[1]+'/sc-*.txt'):
    for L in open(f):
        for k,v in json.loads(L.split(' ',1)[1]).items(): T[k]+=v
print('engine, seeds 11-14 (4,000 games), y7:',dict(T))
