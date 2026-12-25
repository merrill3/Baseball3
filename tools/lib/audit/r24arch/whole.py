# Whole curves, not averages: how much of each of our distributions sits in the wrong place, beside how much an MLB season's does (the owner, Dec 25, 2026; state.md 510c).
# python3 -I whole.py [--where] NAME=DIR,DIR,.. NAME=..     season folders: node tools/audit.js engine-cache; MLB: /root/b3-audit/ruled
# "wrong": 100 x half the summed gaps between two histograms, the share of balls (games, players) that would have to move. MLB: each year against the other two, the worst of three. x: ours over that. --where: where the last arm has too many and too few.
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
N='game_pk at_bat_number pitch_number inning batter pitcher release_speed plate_x plate_z launch_speed launch_angle hc_x hc_y spray swing whiff inplay bunt bat_speed outs_when_up on_1b on_2b on_3b bat_score post_bat_score'.split(); C='events inning_topbot pitch_type stand p_throws count description'.split(); HIT={'single':1,'double':2,'triple':3,'home_run':4}; T='FF SI FC SL ST CU CH FS'.split()
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in N+C,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    for c in N:
        if c in d: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    r=d.spray if 'spray' in d and d.spray.notna().any() else np.degrees(np.arctan2(d.hc_x-126.,205.-d.hc_y)); d['pull']=np.where(d.stand=='R',-r,r); d['pitch_type']=d.pitch_type.replace({'KC':'CU','CS':'CU'}); d['ev']=d.events.fillna('').astype(str); d['away']=d.plate_x*np.where(d.stand=='R',1,-1)
    return d.sort_values(['game_pk','at_bat_number','pitch_number'],kind='stable')
def h1(v,e): v=np.asarray(v,float); v=v[np.isfinite(v)]; return np.histogram(np.clip(v,e[0]+1e-6,e[-1]-1e-6),e)[0]
def h2(a,b,e,f): k=np.isfinite(a)&np.isfinite(b); return np.histogram2d(np.clip(a[k],e[0]+1e-6,e[-1]-1e-6),np.clip(b[k],f[0]+1e-6,f[-1]-1e-6),[e,f])[0]
EV=np.arange(40,120,4.); LA=np.arange(-70,81,10.); PU=np.arange(-48,49,8.)
def one(p):
    d=load(p); H={}; ok=d.bunt!=1; b=d[(d.inplay==1)&ok&d.launch_speed.notna()&d.launch_angle.notna()]; e,l,u=b.launch_speed.values,b.launch_angle.values,b.pull.values; B=b.ev.map(HIT).fillna(0).values
    S=lambda k,h,*g: H.__setitem__(k,(h,g))
    S('BALLS|exit speed',h1(e,EV),EV); S('BALLS|launch angle',h1(l,LA),LA); S('BALLS|direction',h1(u,PU),PU); S('BALLS|exit speed x launch',h2(e,l,np.arange(40,120,8.),np.arange(-70,81,15.)),np.arange(40,120,8.),np.arange(-70,81,15.)); S('BALLS|launch x direction',h2(l,u,np.arange(-70,81,15.),np.arange(-48,49,16.)),np.arange(-70,81,15.),np.arange(-48,49,16.))
    for n,lo,hi in(('grounders',-91,10),('liners',10,25),('flies',25,50),('pop-ups',50,91)): k=(l>=lo)&(l<hi); S(f'BALLS|{n}: exit speed',h1(e[k],EV),EV); S(f'BALLS|{n}: direction',h1(u[k],PU),PU)
    for n,v in((1,'singles'),(2,'doubles'),(4,'homers')): k=B==n; S(f'HITS|{v}: exit speed x launch',h2(e[k],l[k],np.arange(56,120,8.),np.arange(-40,61,10.)),np.arange(56,120,8.),np.arange(-40,61,10.)); S(f'HITS|{v}: direction',h1(u[k],PU),PU)
    for t in T: k=(b.pitch_type==t).values; S(f'TYPE|{t}: exit speed',h1(e[k],EV),EV); S(f'TYPE|{t}: launch',h1(l[k],LA),LA)
    X=np.arange(-2,2.01,.5); Z=np.arange(0,5.01,.5); s=d[(d.swing==1)&ok]; w=s[s.whiff==1]
    for n,q in(('all pitches',d),('swings',s),('misses',w)): S(f'PLACE|{n}',h2(q.away.values,q.plate_z.values,X,Z),X,Z)
    for t in T: q=w[w.pitch_type==t]; S(f'PLACE|misses, {t}: height',h1(q.plate_z,Z),Z)
    v=s.bat_speed.values; S('SWING|bat speed',h1(v[v>=50],np.arange(50,90,2.)),np.arange(50,90,2.))
    d[['on_1b','on_2b','on_3b']]=d[['on_1b','on_2b','on_3b']].fillna(0)   # 'first' skips blanks: a runner who stole was on two bases (512)
    a=d.groupby(['game_pk','at_bat_number'],sort=False).agg(n=('pitch_number','size'),b=('batter','last'),p=('pitcher','last'),inn=('inning','first'),tb=('inning_topbot','first'),o=('outs_when_up','first'),x1=('on_1b','first'),x2=('on_2b','first'),x3=('on_3b','first'),ev=('ev','last')).reset_index(); a['on']=(a[['x1','x2','x3']]>0).sum(axis=1); x=a.shift(-1); same=(x.game_pk==a.game_pk)&(x.inn==a.inn)&(x.tb==a.tb); a['h']=a.ev.isin(HIT); a['hr']=a.ev=='home_run'; a['k']=a.ev.str.startswith('strikeout'); a['bb']=a.ev=='walk'; a['r']=np.where(same,(1+a.on-(x.o-a.o)-x.on).clip(0,4),0); a.loc[~same,'r']=np.where(a.hr[~same],1+a.on[~same],0)
    I=lambda m:np.arange(-.5,m+1.); S('GAME|pitches a plate appearance',h1(a.n,I(10)),I(10)); g=a.groupby(['game_pk','tb'])[['r','h','hr','k','bb']].sum()
    for c,n,m in(('r','runs a team',14),('h','hits a team',18),('hr','homers a team',5),('k','strikeouts a team',18),('bb','walks a team',10)): S('GAME|'+n,h1(g[c],I(m)),I(m))
    S('GAME|runs a half-inning',h1(a.groupby(['game_pk','inn','tb']).r.sum(),I(6)),I(6))
    a['ab']=~a.ev.isin(['walk','hit_by_pitch','sac_fly','sac_bunt','intent_walk','catcher_interf','sac_fly_double_play']); a['tb_']=a.ev.map(HIT).fillna(0)
    for w,nm in(('b','HITTERS'),('p','PITCHERS')):
        q=a.groupby(w).agg(n=('ev','size'),ab=('ab','sum'),h=('h','sum'),hr=('hr','sum'),k=('k','sum'),bb=('bb','sum'),t=('tb_','sum')); q=q[q.n>=350]
        for c,n,g in((100*q.k/q.n,'strikeouts %',np.arange(6,43,4.)),(100*q.bb/q.n,'walks %',np.arange(2,19,2.)),(100*q.hr/q.n,'homers %',np.arange(0,9,1.)),(q.h/q.ab,'average',np.arange(.18,.35,.02)),((q.t-q.h)/q.ab,'extra-base power',np.arange(.03,.34,.04)),((q.h-q.hr)/(q.ab-q.k-q.hr),'hits on balls in play',np.arange(.2,.4,.02))): S(f'{nm}|{n}',h1(c,g),g)
    return H
tv=lambda a,b:50*np.abs(a/max(a.sum(),1)-b/max(b.sum(),1)).sum()
if __name__=='__main__':
    A=[a for a in sys.argv[1:] if a!='--where']; A=[(a.split('=')[0],a.split('=')[1].split(',')) for a in A]; P=[f'/root/b3-audit/ruled/pitches-{y}-*.tsv.gz' for y in(2024,2025,2026)]+[x+'/pitches-*.tsv.gz' for _,v in A for x in v]
    with Pool(3) as p: Z=p.map(one,P,chunksize=1)
    M=Z[:3]; i=3; O={}
    for n,v in A: O[n]=Z[i:i+len(v)]; i+=len(v)
    print('%-44s %5s '%('% in the wrong place','MLB')+' '.join('%12s'%n for n in O)); g0=''; tot={n:[] for n in O}; W=[]
    for k in M[0]:
        g,nm=k.split('|'); m=max(tv(M[j][k][0],sum(M[t][k][0]/M[t][k][0].sum() for t in range(3) if t!=j)) for j in range(3)); al=sum(z[k][0]/z[k][0].sum() for z in M)/3
        if g!=g0: print(g); g0=g
        c=[]
        for n in O: v=np.mean([tv(z[k][0],al) for z in O[n]]); tot[n].append(v/m); c.append('%5.1f (%4.1f)'%(v,v/m))
        print('  %-42s %5.1f '%(nm,m)+' '.join('%12s'%q for q in c)); n=list(O)[-1]; f=sum(z[k][0]/z[k][0].sum() for z in O[n])/len(O[n]); W.append((tot[n][-1],k,100*(f-al),M[0][k][1]))
    print('\n%-44s %5s '%('typical x; curves over 2x, over 4x','')+' '.join('%4.1f %3d %3d'%(np.median(v),(np.array(v)>2).sum(),(np.array(v)>4).sum()) for v in tot.values()),'of',len(W))
    if '--where' in sys.argv:
        print('\nThe worst of',n,'(points of the whole; too many +, too few -)')
        for x,k,f,e in sorted(W,key=lambda q:-q[0])[:16]:
            r=np.argsort(f.ravel()); lab=lambda j:'/'.join('%g..%g'%(e[a][t],e[a][t+1]) for a,t in enumerate(np.unravel_index(j,f.shape))); print('  x%4.1f %-34s'%(x,k),' '.join('%s %+.1f'%(lab(j),f.ravel()[j]) for j in r[::-1][:3]),'|',' '.join('%s %+.1f'%(lab(j),f.ravel()[j]) for j in r[:3]))
