# 7b2f17 (681), part 1: the balls the pitcher touches first: how often, what happens, who ends with them; and infield hits off balls of 10 degrees and up. MLB beside our arms. Counts only.   python3 -I -W ignore part1.py ARM ..   (rows: rec17.js through play17.sh)
import sys,re; sys.path.insert(0,'../r24-07b2f15'); exec(open('../r24-07b2f15/read15.py').read())
W={'pitcher':'P','catcher':'C','first baseman':'1','second baseman':'2','third baseman':'3','shortstop':'S','left fielder':'o','center fielder':'o','right fielder':'o'}; PAT=re.compile('|'.join(W))
def ended(e,t,m):   # P himself, I another infielder, O an outfielder, from the order of the men named: on a hit or an error the first named is who ended with it; on an out of the batter alone, P-another man-first is a ball off the pitcher
    s=''.join(W[x] for x in PAT.findall(t)[:4])
    if not s: return 'x'
    if e in('field_out',) and m==1: return 'I' if len(s)>2 and s[0]=='P' and s[1] in '12S3C' and s[2]=='1' else 'P'
    if e in('single','double','triple'): return 'O' if s[0]=='o' else 'P' if s[0]=='P' else 'I'
    return 'P'
def mlb17():
    p='/root/w/mlb17.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    H={}
    for y in (2024,2025,2026):
        for r in csv.DictReader(open('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig')): H[y,int(r['player_id'])]=tuple(float(r[k]) if r[k] else np.nan for k in ('sprint_speed','hp_to_1b'))
    L=[]
    for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols=['launch_angle','launch_speed','hit_location','des','home_team','game_year','batter','events']); t=d.des.fillna('').str.lower(); d=d.assign(t=t)[~t.str.contains('bunt')&(d.home_team!='COL')&(d.events!='home_run')&d.launch_angle.notna()&d.launch_speed.notna()]
        m=d.hit_location.fillna(0).astype(int); k=[H.get((a,b),(np.nan,np.nan)) for a,b in zip(d.game_year,d.batter)]; hit=d.events.isin(['single','double','triple'])
        L.append(pd.DataFrame(dict(ev=d.launch_speed,la=d.launch_angle,man=m,y=d.game_year,v=[x[0] for x in k],h2f=[x[1] for x in k],hit=hit,err=d.events=='field_error',end=[ended(e,t,q) if q==1 or h else '-' for e,t,q,h in zip(d.events,d.t,m,hit)])))
    m=pd.concat(L,ignore_index=True); m.to_pickle(p); return m
def ours17(a):   # every fair ball: rec16's .y and rec17's .z
    L=[]
    for s in SEEDS:
        f='/root/w/s15/%s-%d.f32'%(a,s); d=pd.DataFrame(np.c_[np.fromfile(f+'.y','f4').reshape(-1,7),np.fromfile(f+'.z','f4').reshape(-1,2)].astype(float),columns='la v h2f code who past L ev lost'.split()); d['y']=s; L.append(d)
    o=pd.concat(L,ignore_index=True); o=o[o.code<11].copy(); o['hit']=o.code>=8; o['err']=o.code==7; o['w']=1.0; return o
E5=(('<75',0,75),('75',75,85),('85',85,95),('95',95,105),('105+',105,200)); TB=[0,4.25,4.45,4.65,99]; TN=['<4.25','4.25','4.45','4.65+']
def Pballs(o,low=True):   # ours he touched first: his own, and of those that went by his glove the share 675 counts (k); end: P, I, O
    lo=o[o.la<9.5]; g=(lo.past>=0)&(lo.who>=6)&lo.hit; k=min(1,KNOCKED/(1000*g.sum()/len(lo))); q=lo if low else o[o.la>=9.5]; by=(q.past==0)&(q.who!=0); t=q[(q.who==0)|by].copy(); t['by']=by[t.index]; t['w']=np.where(t.by,k,1.0); t['end']=np.where(t.who==0,'P',np.where(t.who<6,'I','O')); return t,k,len(lo)
def r3(d,wh):
    a=cell(d,wh); return '%5.1f (%.1f)'%(a[0],a[1])
if __name__=='__main__':
    M=mlb17(); D={'MLB':(lambda lo:(lo[lo.man==1].assign(w=1.0,by=False),len(lo)))(M[M.la<10])}; AL={'MLB':M}
    for a in sys.argv[1:]: AL[a]=ours17(a); t,k,n=Pballs(AL[a]); D[a]=(t,n); print('%s: of our balls by a glove %.2f count as touched (675); without them he touches %.1f of 1,000, %.1f more go by him'%(a,k,1000*(~t.by).sum()/n,1000*t.by.sum()/n))
    for a in D: D[a]=(D[a][0].assign(chop=D[a][0].la<(-15 if a=='MLB' else -15.5)),D[a][1])
    q=D['MLB'][0]; print('MLB: balls he touched first that an outfielder ended with (hits): %.2f of 1,000 low balls; no man named: %d'%(1000*(q.end=='O').sum()/D['MLB'][1],(q.end=='x').sum()))
    print('\n1. how often: of 1,000 low balls, he touches first (error); and of 1,000 low balls of that speed')
    LOW={a:(d[d.la<(10 if a=='MLB' else 9.5)]) for a,d in AL.items()}
    def F(a,q,n): ys=[1000*(q.y==y).mul(q.w).sum()/(LOW[a].y==y).sum() for y in LOW[a].y.unique()]; x=1000*q.w.sum()/n; return x,max(np.sqrt(x*1000/n),np.std(ys,ddof=1)/np.sqrt(len(ys)))
    R={}
    for a,(d,n) in D.items():
        S=[('all',d)]+[(nm,d[(d.ev>=lo)&(d.ev<hi)]) for nm,lo,hi in E5]+[('hard, no chop',d[(d.ev>=85)&~d.chop]),('hard chop',d[(d.ev>=85)&d.chop]),('soft, no chop',d[(d.ev<85)&~d.chop]),('soft chop',d[(d.ev<85)&d.chop])]
        R[a]={nm:F(a,q,n) for nm,q in S}; print('  %-5s %s'%(a,' | '.join('%s %.1f (%.1f)%s'%(nm,*v,'' if a=='MLB' else ' x%.2f'%(v[0]/R['MLB'][nm][0])) for nm,v in R[a].items())))
        print('        of that speed: '+' '.join('%s %.0f'%(nm,1000*d.w[(d.ev>=lo)&(d.ev<hi)].sum()/((LOW[a].ev>=lo)&(LOW[a].ev<hi)).sum()) for nm,lo,hi in E5))
    print('\nthe gap in hits off balls he touches first, of 1,000 low balls, split: how often and what happens, at the mean of the other, ten cells (five speeds, chop or not)')
    cel=lambda d:np.digitize(d.ev,[75,85,95,105])*2+d.chop
    def fr(a,wh): d,n=D[a]; c=cel(d); f=np.bincount(c,d.w,10); r=np.bincount(c,d.w*d[wh],10)/np.maximum(f,1e-9); return 1000*f/n,r
    for a in list(D)[1:]:
        for wh in ('hit','err'):
            f,r=fr('MLB',wh); g,s=fr(a,wh); print('  %-4s %s MLB %.2f ours %.2f, gap %.2f: how often %+.2f, what happens %+.2f'%(a,wh,(f*r).sum(),(g*s).sum(),(f*r).sum()-(g*s).sum(),((f-g)*(r+s)/2).sum(),((r-s)*(f+g)/2).sum()))
    print('\n2. what happens, of 100: out, hit, error; and who ends with it: himself, another infielder, an outfielder (hits among each)')
    def what(nm,s):
        for a,(d,n) in D.items():
            q=d[s(d)].assign(out=lambda x:~x.hit&~x.err); E=[(e,q[q.end==e]) for e in 'PIO']; print('  %-16s %-5s out %s hit %s err %s | %s | %d balls'%(nm,a,r3(q,'out'),r3(q,'hit'),r3(q,'err'),' '.join('%s %.1f (%.0f)'%(e,100*z.w.sum()/q.w.sum(),100*(z.w*z.hit).sum()/max(z.w.sum(),1e-9)) for e,z in E),len(q)))
    what('all',lambda d:d.ev>0)
    for nm,lo,hi in E5: what(nm,lambda d:(d.ev>=lo)&(d.ev<hi))
    for nm,h,c in (('hard, no chop',1,0),('hard chop',1,1),('soft, no chop',0,0),('soft chop',0,1)): what(nm,lambda d:((d.ev>=85)==h)&(d.chop==c))
    for h in (1,0):
        for i in range(4): what(('hard ' if h else 'soft ')+TN[i],lambda d:((d.ev>=85)==h)&~d.chop&(np.digitize(d.h2f,TB)-1==i)&d.h2f.notna())
    print('\n3. infield hits of balls of 10 degrees and up, of 100 balls in play, by who touched it first and by exit speed')
    for a,d in AL.items():
        N=len(d)
        if a=='MLB': q=d[(d.la>=10)&d.hit&d.man.between(1,6)]; z=q.man; w=np.ones(len(q)); end=q.end!='O'
        else: q=d[(d.la>=9.5)&d.hit&((d.who<6)|(d.past>=0))]; z=np.where(q.past>=0,q.past,q.who)+1; k=Pballs(d)[1]; w=np.where(q.who>=6,k,1.0); end=q.who<6
        c=lambda s:100*(w*s).sum()/N
        print('  %-5s all %.2f, ended with an infielder %.2f | %s | %s | 10-25 deg %.2f 25+ %.2f'%(a,c(np.ones(len(q))),c(end),' '.join('%s %.2f'%(n,c(z==p)) for n,p in (('P',1),('C',2),('1B',3),('2B',4),('3B',5),('SS',6))),' '.join('%s %.2f'%(n,c((q.ev>=lo)&(q.ev<hi))) for n,lo,hi in E5),c(q.la<25),c(q.la>=25))+('' if a=='MLB' else ' | after a misplay %.2f'%c(q.lost>0)))
        lw=d[d.la<(10 if a=='MLB' else 9.5)]; print('        balls in play %d; low balls %.1f of 100; 10 to 25 degrees %.1f'%(N,100*len(lw)/N,100*((d.la>=(10 if a=='MLB' else 9.5))&(d.la<25)).mean()))
