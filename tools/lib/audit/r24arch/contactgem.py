# Gemini's tests of why better contact hitters foul less (state.md 517e). The skill from half of a hitter's games, results from the other half, for 5 points fewer misses.   python3 -I contactgem.py [DIR ..: ours, tests 1 and 4 only]
import pandas as pd,numpy as np,glob,sys
cols='game_pk batter strikes pitch_type release_speed plate_x plate_z sz_top sz_bot stand launch_speed launch_angle bat_speed swing_length swing_path_tilt attack_angle intercept_ball_minus_batter_pos_y_inches bunt swing whiff foul inplay'.split(); FB=['FF','SI','FC']; D='intercept_ball_minus_batter_pos_y_inches'
def season(ps):
    h=pd.read_csv(ps[0],sep='\t',nrows=1).columns; u=[c for c in cols if c in h]; d=pd.concat([pd.read_csv(p,sep='\t',usecols=u,low_memory=False) for p in ps])
    for c in cols:
        if c not in d: d[c]=np.nan
        if c not in('pitch_type','stand'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d=d[(d.bunt!=1)&d.plate_x.notna()&d.plate_z.notna()].copy(); d['odd']=pd.factorize(d.game_pk,sort=True)[0]%2; s=d[d.swing==1].copy()
    s['cell']=s.pitch_type.astype(str)+'_'+(s.plate_x/.33).round().clip(-5,5).astype(int).astype(str)+'_'+(s.plate_z/.4).round().clip(0,12).astype(int).astype(str)+'_'+(s.strikes==2).astype(int).astype(str)
    g=s.groupby('cell').whiff.agg(['mean','size']); s['miss']=s.whiff-s.cell.map((g['mean']*g['size']+5)/(g['size']+20)); z=(d.plate_x.abs()<=.83)&d.plate_z.between(1.5,3.5); d['oz']=~z; d['ch']=~z&(d.swing==1)
    s['bs']=s.bat_speed.where(s.bat_speed>=50); ip=s.inplay==1; la=s.launch_angle; fo=s.foul==1
    s['lev']=(fo&la.between(-20,50)); s['non']=fo&~la.between(-20,50); s['ip']=ip; s['fo']=fo
    s['ev']=s.launch_speed.where(ip); k=ip&s.ev.notna()&s.bs.notna(); b=np.polyfit(s.bs[k],s.ev[k],1); s['evb']=(s.ev-np.polyval(b,s.bs)).where(k); s['hard']=(s.ev>=95).where(ip&s.ev.notna()).astype(float); s['mid']=la.between(8,32).where(ip&la.notna()).astype(float); s['laip']=la.where(ip)
    f=s.pitch_type.isin(FB); t=(s.plate_z-s.sz_bot)/(s.sz_top-s.sz_bot); s['easy']=f&(s.plate_x.abs()<.55)&t.between(1/3,2/3)&(s.strikes<2); s['tough']=(s.strikes==2)|(s.plate_x.abs()>.83)|(t<0)|(t>1)|~f
    return d,s
Y=['fo','lev','non','ip','whiff','ev','evb','hard','mid','depsd']
def rows(d,s,sel):
    R=[]
    for o in (0,1):
        A=s[s.odd==o]; B=s[(s.odd!=o)&sel.reindex(s.index) if sel is not None else (s.odd!=o)]; a=A.groupby('batter'); x=d[d.odd==o].groupby('batter'); y=B.groupby('batter'); m=y[['fo','lev','non','ip','whiff','hard','mid']].mean()*100; e=y[['ev','evb']].mean(); dep=B[B.ip].groupby('batter')[D].std()
        r=pd.DataFrame(dict(miss=100*a.miss.mean(),n=a.size(),bs=a.bs.mean(),ch=x.ch.sum()/x.oz.sum(),lift=a.laip.mean(),sl=a.swing_length.mean(),tilt=a.swing_path_tilt.mean(),w=y.size())).join(m).join(e).join(dep.rename('depsd')); R.append(r[(r.n>=250)&(r.w>=30)].reset_index())
    return pd.concat(R)
def fit(T,X,ys):
    o={}
    for y in ys:
        U=T.dropna(subset=X+[y]); 
        if len(U)<100: o[y]=(np.nan,np.nan); continue
        M=np.column_stack([np.ones(len(U))]+[U[c]-U[c].mean() for c in X]); w=U.w.values; I=np.linalg.inv(M.T@(M*w[:,None])); b=I@(M.T@(w*U[y].values)); e=U[y].values-M@b; S=np.zeros((M.shape[1],)*2)
        for i,q in U.assign(_e=e).reset_index(drop=True).groupby('batter').indices.items(): v=(M[q]*(w[q]*e[q])[:,None]).sum(0); S+=np.outer(v,v)
        o[y]=(b[1],np.sqrt((I@S@I)[1,1]))
    return o
def tell(l,T,X,ys=Y,sc=None):
    o=fit(T,X,ys); k=sc if sc else -5/o['whiff'][0]; print('  %-34s'%l,' | '.join('%s %+.2f (%.2f)'%(y,k*o[y][0],abs(k)*o[y][1]) for y in ys)); return k
X=['miss','bs','ch','lift']
def go(n,L,mlb):
    P=[season(ps) for ps in L]; g=lambda f:pd.concat([rows(d,s,f(s) if f else None).assign(y=i) for i,(d,s) in enumerate(P)])
    def c(T):
        q=['miss','bs','ch','lift','sl','tilt']+Y; T=T.copy(); T[q]=T[q]-T.groupby('y')[q].transform('mean'); return T
    print('\n'+n); A=c(g(None)); k=tell('all swings',A,X)
    print('  the same hitters, by pitch:'); E=c(g(lambda s:s.easy)); H=c(g(lambda s:s.tough)); tell('   easy (heart fastball, <2 strikes)',E,X,sc=k); tell('   tough',H,X,sc=k)
    if mlb:
        print('  swing length and tilt held too:'); tell('   all swings',A,X+['sl','tilt']); o=fit(A.assign(whiff=A.whiff),X,['sl','tilt','whiff']); q=-5/o['whiff'][0]; print('   5 points fewer misses go with: swing length %+.2f ft (%.2f), tilt %+.2f degrees (%.2f)'%(q*o['sl'][0],abs(q)*o['sl'][1],q*o['tilt'][0],abs(q)*o['tilt'][1]))
    # table F again: fastballs off the plate by where, misses beside the league's for the same pitch and place
    Q=[]
    for i,(d,s) in enumerate(P):
        f=s.pitch_type.isin(FB); t=(s.plate_z-s.sz_bot)/(s.sz_top-s.sz_bot); wd=s.plate_x.abs()>.95; hi=(t>1.06)&~wd; lo=(t<-.06)&~wd; z=(s.plate_x.abs()<=.83)&t.between(0,1); r={}
        for nm,q in (('zone',f&z),('zone, top third',f&z&(t>.67)),('zone, lower',f&z&(t<=.67)),('off, any',f&(wd|hi|lo)),('above',f&hi),('to the side',f&wd),('below',f&lo)):
            for v in ('whiff','miss'):
                a=s[q].groupby(['batter','odd'])[v].agg(['mean','size']).unstack(); a=a[(a['size']>=20).all(axis=1)]['mean']; a=a-a.mean()
                for o in (0,1): r[(nm,v,o)]=a[o]
        x=pd.DataFrame(r); x['y']=i; Q.append(x)
    J=pd.concat(Q)
    for v,l in (('whiff','as swung at'),('miss','beside the league, same pitch and place')):
        N=['zone','zone, top third','zone, lower','off, any','above','to the side','below']; co=lambda a,b:(lambda p:np.cov(p.iloc[:,0],p.iloc[:,1])[0,1])(J[[a,b]].dropna()); V={m:co((m,v,0),(m,v,1)) for m in N}
        print('  fastballs, '+l+': true spread '+' | '.join('%s %.1f'%(m,100*max(V[m],0)**.5) for m in N)); rr=lambda a,b:(co((a,v,0),(b,v,1))+co((a,v,1),(b,v,0)))/2/(V[a]*V[b])**.5
        print('     goes with zone fastballs: '+' | '.join('%s %.2f'%(m,rr('zone',m)) for m in N[3:])+' || with the zone\'s top third: above %.2f, side %.2f, below %.2f, zone lower %.2f'%tuple(rr('zone, top third',m) for m in('above','to the side','below','zone, lower')))
go('MLB',[sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)) for y in (2024,2025,2026)],1)
if len(sys.argv)>1: go('ours',[glob.glob(p+'/pitches-*') for p in sys.argv[1:]],0)
