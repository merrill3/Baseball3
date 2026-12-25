# Checkpoints across the whole curve: ours beside MLB's at fixed places, not only at the average (state.md 496j; rules: docs/overhaul/r24/gap-scan.md).
# python3 -I checkpoints.py [--all] [--mlb] [--was DIR,DIR] SEASONDIR ..   seasons: node tools/audit.js engine-cache; MLB: cache v1 with 2026 on the older ruler (r24-rule2/ruler.py; state.md 501a). Prints the ones out; --all prints every one; --was adds the engine before; --mlb lists what an MLB season fails against the other two.
# The allowance: what MLB's own seasons and chance move a checkpoint by (halves drawn at random, and season to season), 2.5 of it, and never under 3 % of the value or 0.3, which nobody would feel. "x": the gap in allowances; over 1 is out.
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
num='game_pk at_bat_number pitch_number inning batter pitcher outs_when_up on_1b on_2b on_3b release_speed plate_x plate_z launch_speed launch_angle bat_speed hc_x hc_y swing whiff inplay bunt'.split()
HIT=['single','double','triple','home_run']; FB=['FF','SI','FC']; BR=['SL','ST','CU','KC','SV','CS']; OS=['CH','FS','FO','SC']
def load(p):
    want=num+['events','inning_topbot','pitch_type','stand','zone','count','spray']; d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in want,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    for c in num: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    if 'spray' in d: d['dir']=pd.to_numeric(d.spray,errors='coerce')
    else: d['dir']=np.degrees(np.arctan2(d.hc_x-125.42,198.27-d.hc_y))
    d['pull']=np.where(d.stand=='R',-d['dir'],d['dir']); d=d.sort_values(['game_pk','at_bat_number','pitch_number'],kind='stable'); d['ev']=d.events.fillna('').astype(str); d['on']=d[['on_1b','on_2b','on_3b']].notna().sum(axis=1)
    a=d.groupby(['game_pk','at_bat_number'],sort=False).agg(b=('batter','last'),p=('pitcher','last'),inn=('inning','first'),tb=('inning_topbot','first'),o=('outs_when_up','first'),on=('on','first'),ev=('ev','last')).reset_index()
    x=a.shift(-1); same=(x.game_pk==a.game_pk)&(x.inn==a.inn)&(x.tb==a.tb); a['h']=a.ev.isin(HIT); a['r']=np.where(same,(1+a.on-(x.o-a.o)-x.on).clip(0,4),np.where((x.game_pk!=a.game_pk)&a.h,1,0)); a['hr']=a.ev=='home_run'; a['k']=a.ev.str.startswith('strikeout'); a['bb']=a.ev=='walk'
    return d,a
def games(d,a):
    R={}; q=lambda v,ps,nm,dp=1:[R.__setitem__(f'{nm}, {p}th',(np.nanpercentile(v,p))) for p in ps]; pc=lambda m:100*np.mean(m)
    b=d[(d.inplay==1)&(d.bunt!=1)&d.launch_speed.notna()&d.launch_angle.notna()]; la,ls=b.launch_angle.values,b.launch_speed.values; h=b.ev.isin(HIT).values; hr=(b.ev=='home_run').values
    q(ls,(1,10,25,75,90,99),'ball, exit speed'); q(la,(10,25,75,90),'ball, launch')
    L=[(-91,-20),(-20,0),(0,10),(10,25),(25,35),(35,50),(50,91)]
    for lo,hi in L:
        m=(la>=lo)&(la<hi); n=f'{lo} to {hi}'; R['balls at '+n+', %']=pc(m); R['hits at '+n+', %']=pc(h[m])
    for nm,m in (('liners 10 to 25',(la>=10)&(la<25)),('flies 25 to 50',(la>=25)&(la<50)),('grounders under 10',la<10)):
        for lo,hi in ((0,75),(75,90),(90,100),(100,130)): z=m&(ls>=lo)&(ls<hi); R[f'{nm}, {lo} to {hi} mph, % of balls']=pc(z); R[f'{nm}, {lo} to {hi} mph, hits %']=pc(h[z])
    pu=b.pull.values; ok=np.isfinite(pu); R['grounders pulled 15+ deg, %']=pc(pu[(la<10)&ok]>15); R['grounders pushed 15+ deg, %']=pc(pu[(la<10)&ok]<-15); R['flies pulled 15+ deg, %']=pc(pu[(la>=25)&(la<50)&ok]>15)
    s=d[(d.swing==1)&(d.bunt!=1)]; t=s[s.bat_speed>=50]; q(t.bat_speed.values,(1,10,90,99),'swing, bat speed'); own=(t.bat_speed-t.groupby('batter').bat_speed.transform('median')).values; q(own,(1,10,90),'swing, bat speed less own usual')
    z=s.plate_z.values; w=s.whiff.values==1; v=s.release_speed.values; T=s.pitch_type
    for nm,k in (('fastballs',FB),('breaking balls',BR),('offspeed',OS)):
        m=T.isin(k).values
        for hn,lo,hi in (('low',-9,2),('middle',2,3),('high',3,9)): R[f'misses, {nm} {hn}, %']=pc(w[m&(z>=lo)&(z<hi)])
    m=(T=='FF').values
    for lo,hi in ((0,92),(92,95),(95,98),(98,110)): R[f'misses, four-seamers {lo} to {hi} mph, %']=pc(w[m&(v>=lo)&(v<hi)])
    f=d[d.pitch_type=='FF']; q(f.release_speed.values,(1,10,90,99),'pitch, four-seamers mph')
    out=(d.plate_x.abs()>.83)|(d.plate_z>3.5)|(d.plate_z<1.5); sw=d.swing==1
    for nm,cs in (('ahead',('0-1','0-2','1-2')),('even',('0-0','1-1','2-2')),('behind',('1-0','2-0','3-0','2-1','3-1')),('full',('3-2',))): m=d['count'].isin(cs); R[f'chases, pitcher {nm}, %']=pc(sw[m&out]); R[f'swings in the zone, pitcher {nm}, %']=pc(sw[m&~out])
    g=a.groupby(['game_pk','tb'])[['r','h','hr','k','bb']].sum(); i=a.groupby(['game_pk','inn','tb'])['r'].sum(); R['games: shutouts, %']=pc(g.r==0); R['games: 4 to 5 runs, %']=pc(g.r.between(4,5)); R['games: 10+ runs, %']=pc(g.r>=10); R['games: 3+ homers, %']=pc(g.hr>=3); R['games: 13+ strikeouts, %']=pc(g.k>=13); R['half-innings: scoreless, %']=pc(i==0); R['half-innings: 4+ runs, %']=pc(i>=4)
    return R
def players(q,w):
    R={}
    for c,m in (('k','strikeouts'),('bb','walks'),('hr','homers'),('h','hits')):
        v=(100*q[c]/q.n).values
        for p in (10,50,90): R[f'{w}, {m} %, {p}th']=np.percentile(v,p)
    return R
def one(x):
    p,mlb=x; d,a=load(p); r=np.random.default_rng(7); R=games(d,a); D={}; Q={}
    for w,nm in (('b','hitters'),('p','pitchers')): q=a.groupby(w).agg(n=('ev','size'),h=('h','sum'),hr=('hr','sum'),k=('k','sum'),bb=('bb','sum')); Q[nm]=q[q.n>=350]; R.update(players(Q[nm],nm))
    if mlb:
        G=d.game_pk.unique(); S={k:[] for k in R}
        for _ in range(4):
            H=set(r.permutation(G)[:len(G)//2]); m,n=d.game_pk.isin(H),a.game_pk.isin(H); A,B=games(d[m],a[n]),games(d[~m],a[~n])
            for nm in Q: o=r.permutation(len(Q[nm])); A.update(players(Q[nm].iloc[o[::2]],nm)); B.update(players(Q[nm].iloc[o[1::2]],nm))
            [S[k].append((A[k]-B[k])/2) for k in R]
        D={k:float(np.sqrt(np.mean(np.square(v)))) for k,v in S.items()}
    return R,D
def read(M,Dn,O,K=2.5):
    r={}
    for k in M[0]:
        m=np.array([z[k] for z in M]); o=np.array([z[k] for z in O]); ch=np.sqrt(np.mean([z[k]**2 for z in Dn])); s=max(ch,m.std(ddof=1) if len(m)>1 else 0); al=max(K*s*np.sqrt(1/len(m)+1/len(o)+.5),.03*abs(m.mean()),.3); r[k]=(m.mean(),o.mean(),al,(o.mean()-m.mean())/al)
    return r
if __name__=='__main__':
    A=sys.argv[1:]; al='--all' in A; A=[x for x in A if x not in('--all','--mlb')]; was=[]
    if '--was' in A: i=A.index('--was'); was=A[i+1].split(','); del A[i:i+2]
    C='/root/b3-audit/ruled'; assert glob.glob(C+'/pitches-2026-*'),'first: python3 -I tools/lib/audit/r24-rule2/ruler.py /root/b3-audit/cache /root/b3-audit/ruled'; J=[(f'{C}/pitches-{y}-*.tsv.gz',1) for y in (2024,2025,2026)]+[(x+'/pitches-*.tsv.gz',0) for x in A+was]
    with Pool(3) as p: Z=p.map(one,J,chunksize=1)
    M=[z[0] for z in Z[:3]]; Dn=[z[1] for z in Z[:3]]; N=read(M,Dn,[z[0] for z in Z[3:3+len(A)]]); W=read(M,Dn,[z[0] for z in Z[3+len(A):]]) if was else {}
    H=[[(round(abs(v[3]),1),k) for k,v in read([M[j] for j in range(3) if j!=i],[Dn[j] for j in range(3) if j!=i],[M[i]]).items() if abs(v[3])>1] for i in range(3)]; t=[len(h) for h in H]
    if '--mlb' in sys.argv: [print(2024+i,sorted(h,reverse=True)) for i,h in enumerate(H)]
    print(f'{sum(abs(v[3])>1 for v in N.values())} of {len(N)} checkpoints out'+(f' (before: {sum(abs(v[3])>1 for v in W.values())})' if W else '')+f'; an MLB season read against the other two: {t}'); print('%-46s %8s %8s %8s %6s%s'%('','MLB','ours','allowed','x','   before' if W else ''))
    for k,v in sorted(N.items(),key=lambda x:-abs(x[1][3])):
        if al or abs(v[3])>1 or (W and abs(W[k][3])>1): print('%-46s %8.2f %8.2f %8.2f %6.1f%s'%(k,*v,'   %6.1f'%W[k][3] if W else ''))
