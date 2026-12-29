# 7b2y: the plays as rows alike, MLB's (from m645.pkl) and ours (play645.sh's .ev files). mlb() and ours() give: y (year or seed), pos (who had it first), air, hit, outs made, E1 (the error that lost the play's first out: F fumble or drop, T throw, C catch of a throw missed), b1 (the base he tried), by (who is charged), Eh (error on a hit), Eo (error on an out), the ends.
import pandas as pd,numpy as np,re,json,os
PN={1:'P',2:'C',3:'1B',4:'2B',5:'3B',6:'SS',7:'LF',8:'CF',9:'RF'}; NP={v:k for k,v in PN.items()}; G=lambda d:d.game_pk.nunique()
BASE={1:(63.64,63.64),2:(0,127.28),3:(-63.64,63.64),4:(0,0)}
XF={1:.75,2:.72,3:.65,4:.6,5:.75,6:.67}; ARM={1:80,2:80,3:74.7,4:78,5:84,6:83.5}
def parse(ev,loc):
    e=re.sub(r'[!?#]','',ev); head,_,av=e.partition('.'); b=head.split('/')[0]; mods=head.split('/')[1:]; er=[]; first=None
    m=re.match(r'E(\d)$',b)
    if m: first=int(m[1]); er.append(('T' if any(x.startswith('TH') for x in mods) else 'F',first,None,'B',1))
    m=m or re.match(r'(\d*)(\d)E(\d)$',b)
    if m and not er: first=int((m[1]+m[2])[0]); er.append(('C',int(m[3]),int(m[2]),'B',1))
    if first is None:
        m=re.match(r'(?:FC|S|D|T|DGR|H|HR)?(\d)',b); first=int(m[1]) if m else None
    for a in filter(None,av.split(';')):
        m=re.match(r'([B123])([-X])([123H])(.*)$',a)
        if not m: continue
        for p in re.findall(r'\(([^()]*E\d[^()]*)\)',m[4]):
            q=re.match(r'(\d*)E(\d)(/TH)?',p)
            if q and '/INT' not in p and '/OBS' not in p: er.append(('C' if q[1] and not q[3] else 'T' if q[3] else 'F',int(q[2]),int(q[1][-1]) if q[1] else None,m[1],4 if m[3]=='H' else int(m[3])))
    if first is None and er: first=er[0][2] or er[0][1]
    if first is None and loc==loc: first=int(loc)
    return b,first,er,mods
def mlb():
    f='/root/w/m645p.pkl'
    if os.path.exists(f): return pd.read_pickle(f)
    b=pd.read_pickle('/root/w/m645.pkl'); b=b[~b.bunt&b.ev.notna()].reset_index(drop=True); R=[]
    for ev,loc,ends,bend,occ in zip(b.ev,b.hit_location,b.ends,b.bend,b.occ):
        bs,first,er,mods=parse(ev,loc); out=sum(v==0 for v in ends.values())+(bend==0); hit=bool(re.match(r'(S|D|DGR|T|H|HR)\d*$',bs)) ; hr=bool(re.match(r'(H|HR)\d*$',bs))
        e=er[0] if er else None; k=None if not e else 'hit' if hit else 'first' if out==0 else 'out'
        b1=np.nan
        if k=='first': b1=1 if e[3]=='B' else int(e[3])+1
        tr=any(re.match(r'[FLP](?!O$|L$)',m) for m in mods); gr=any(m.startswith('G') and not m.startswith('GDP') for m in mods)
        R.append((bs,first,hit,hr,out,k,e and e[0],e and e[1],e and e[2],e and e[3],b1,len(er),tr,gr,ends.get(1),ends.get(2),ends.get(3)))
    R=pd.DataFrame(R,columns='bs pos hit hr made k E by thr who b1 ne tr gr r1 r2 r3'.split()); b=pd.concat([b.drop(columns=['k']),R],axis=1)
    b['la']=b.launch_angle; b['ev0']=b.launch_speed; b['air']=np.where(b.la.notna(),b.la>=10,b.tr&~b.gr); b['o']=b.outs_when_up; b['bt']=b.bend; b['c']=b.air&b.hit.eq(False)
    b['fid']=np.nan
    for p in range(1,10):
        m=b.pos.eq(p); b.loc[m,'fid']=b.loc[m,'pitcher' if p==1 else 'fielder_%d'%p]
    b.to_pickle(f); return b
def ours(d='/root/w/r645/hbfw-',S=(631,632,633,634)):
    f='/root/w/o645p.pkl'
    if os.path.exists(f): return pd.read_pickle(f)
    R=[]; g=0; h=None
    for s in S:
        for l in open(d+'%d.ev'%s):
            x=json.loads(l)
            if x.get('k')=='levers': assert x['n']==58,x; continue
            if x.get('k')=='game': g+=1; h=x['h']; R.append(dict(y=s,game_pk=g,home_team=h,game=1,fe=x['fe'])); continue
            R.append(dict(y=s,game_pk=g,home_team=h,game=0,k0=x.get('k'),P=x.get('pos'),fid=x.get('id'),hands=x.get('hands'),t=x.get('t'),p=x.get('p'),st=x.get('st'),q=x.get('q'),dive=x.get('dive'),tb=x.get('tb'),spd=x.get('spd'),b=x.get('b'),d=x.get('d'),car=x.get('car'),m=x.get('m'),fo=x.get('fo'),cv=x.get('cv'),rl=x.get('rl'),rid=x.get('rid'),rm=x.get('rm'),hard=x.get('hard'),fair=x.get('fair'),
                o=x['o'],occ=sum(1<<i for i in range(3) if x['on'][i]),foul=x['foul'],code=x.get('code'),bb=x.get('bb'),caught=x['c'],ev0=x['ev'],la=x['la'],bt=x.get('bt'),r1=(x.get('rn') or [None]*3)[0],r2=(x.get('rn') or [None]*3)[1],r3=(x.get('rn') or [None]*3)[2],err=x['err'] if isinstance(x['err'],str) else (x['err'] or {}).get('pos') if x['err'] else None,x=x['x']))
    o=pd.DataFrame(R); o['pos']=o.P.map(NP); o['air']=o.la>=10; o['hit']=o.code.isin(['1B','2B','3B','HR']); o['E']=None; o['kk']=None
    f1=o.code.eq('E')&o.k0.eq('g')&o.b.isna(); t1=o.code.eq('E')&o.k0.eq('g')&o.b.notna(); d1=o.code.eq('E')&o.k0.eq('a')
    o.loc[f1|d1,'E']='F'; o.loc[t1,'E']='T'; o.loc[f1|t1|d1,'kk']='first'; o.loc[o.x.eq(1)&o.hit,['E','kk']]=['x','hit']; o.loc[o.x.eq(1)&~o.hit,['E','kk']]=['T','out']; o=o.rename(columns={'kk':'k'})
    o['by']=np.where(o.k.eq('out'),o.rl,o.P); o['by']=o.by.map(NP); o['b1']=np.where(t1,o.b,np.nan); o['made']=[(sum(v==0 for v in (a,b,c) if v==v and v is not None)+(z==0)) if z==z else np.nan for a,b,c,z in zip(o.r1,o.r2,o.r3,o.bt)]
    o.to_pickle(f); return o
def rate(d,m,by,per=1000):
    """of `per`, with one error: the plays' own, or the years' spread over root of their number, the larger"""
    k,n=int(m.sum()),len(m)
    if n==0: return np.nan,np.nan,[],0,0
    p=k/n; s=np.sqrt(max(p*(1-p),1e-12)/n); q=m.groupby(by).mean(); z=q.std()/np.sqrt(len(q)) if len(q)>1 else 0
    return per*p,per*max(s,z),list((per*q).round(1)),k,n
def show(lab,m,by,per=1000):
    r=rate(None,m,by,per); print('  %-34s %6.1f (%.1f)  by year %-24s [%d of %d]'%(lab,r[0],r[1],' '.join('%.1f'%v for v in r[2]),r[3],r[4])); return r
