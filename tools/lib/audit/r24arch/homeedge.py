# The home edge piece by piece, MLB beside ours (gemini/home-edge.md). Always home hitters (visiting pitchers) less visiting hitters (home pitchers).   python3 -I homeedge.py CACHE.pkl OC.pkl DIR..
import pandas as pd,numpy as np,glob,sys,os; from multiprocessing import Pool
C='game_pk game_date at_bat_number pitch_number inning inning_topbot batter pitcher stand p_throws balls strikes pitch_type release_speed pfx_x pfx_z release_extension plate_x plate_z sz_top sz_bot description bb_type events launch_speed launch_angle bat_speed swing_length attack_angle attack_direction miss_distance home_team swing whiff outs_when_up n_thruorder_pitcher spray hc_x hc_y'.split(); TX={'inning_topbot','stand','p_throws','pitch_type','description','bb_type','events','home_team','game_date'}
W={'walk':.69,'hit_by_pitch':.72,'single':.88,'double':1.25,'triple':1.58,'home_run':2.03}
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    if not len(d): return None
    for c in d:
        if c not in TX: d[c]=pd.to_numeric(d[c],errors='coerce')
    d['src']=os.path.dirname(p); d['y']=int(d.game_date.iloc[0][:4]) if '/ruled/' in p else abs(hash(d.src.iloc[0]))%10**6; d['h']=(d.inning_topbot.str[0]=='B').astype(int); hw=np.where(d.sz_top>0,(d.sz_top-d.sz_bot)/2,.8); mid=np.where(d.sz_top>0,(d.sz_top+d.sz_bot)/2,2.55); d['e']=np.maximum(abs(d.plate_x)-.83,abs(d.plate_z-mid)-hw-.12)*12; d['ev']=d.events.fillna('').str.strip(); d['pa']=~d.ev.isin(['','truncated_pa','pickoff_caught_stealing_2b','caught_stealing_2b','caught_stealing_3b','caught_stealing_home','pickoff_1b','pickoff_2b','other_out','stolen_base_2b','wild_pitch','intent_walk']); d['w']=d.ev.map(W).fillna(0.); d['k']=d.ev.str.startswith('strikeout'); d['cs']=d.description.eq('called_strike'); d['take']=d.cs|d.description.isin(['ball','blocked_ball']); return d
def z(a,b,s=100): n1,n0=len(a),len(b); return '-' if min(n1,n0)<2 else '%+.2f ± %.2f'%(s*(a.mean()-b.mean()),s*(a.var()/n1+b.var()/n0)**.5)
def dif(q,c,s=100): return z(q[q.h==1][c].astype(float).dropna(),q[q.h==0][c].astype(float).dropna(),s)
def lev(q,c,s=100): return '%.2f/%.2f'%(s*q[q.h==1][c].astype(float).mean(),s*q[q.h==0][c].astype(float).mean())
def go(D,n):
    print('=====',n,len(D)); P=D[D.pa].copy(); 
    for a,e in (('bb','walk'),('hbp','hit_by_pitch'),('b1','single'),('b2','double'),('b3','triple'),('hr','home_run')): P[a]=P.ev.eq(e)
    P['bip']=~(P.k|P.bb|P.hbp|P.hr); P['hit']=P.b1|P.b2|P.b3; B=P[P.bip&~P.ev.str.contains('bunt')]
    print('A per 100 PA, home / away, difference: '+' | '.join('%s %s %s'%(c,lev(P,c),dif(P,c)) for c in ('w','k','bb','hbp','b1','b2','b3','hr')),'| babip',lev(B,'hit'),dif(B,'hit'),'PA',len(P))
    print('A by year: '+' | '.join('%s w %s k %s bb %s hr %s babip %s'%(y,dif(q,'w'),dif(q,'k'),dif(q,'bb'),dif(q,'hr'),dif(B[B.y==y],'hit')) for y,q in P.groupby('y')))
    print('B by inning, w / k / bb: '+' | '.join('%s %s, %s, %s'%(l,dif(q,'w'),dif(q,'k'),dif(q,'bb')) for l,a,b in (('1',1,1),('2-3',2,3),('4-6',4,6),('7-8',7,8),('9+',9,30)) for q in [P[P.inning.between(a,b)]]))
    o=P.sort_values(['game_pk','at_bat_number']).groupby(['game_pk','h']).cumcount()+1; P['po']=o.reindex(P.index); print('B2 by the team s batter number: '+' | '.join('%s %s, k %s'%(l,dif(q,'w'),dif(q,'k')) for l,a,b in (('1-3',1,3),('4-9',4,9),('10-18',10,18),('19-27',19,27),('28-36',28,36)) for q in [P[P.po.between(a,b)]]))
    D=D.assign(inz=D.e<=0,sw=D.swing.eq(1)); s=D[D.sw]; 
    print('C pitches: in zone %s | swing in zone %s out %s | miss a swing %s: in zone %s, out %s | first-pitch swing %s first-pitch zone %s'%(dif(D,'inz'),dif(D[D.inz],'sw'),dif(D[~D.inz],'sw'),dif(s,'whiff'),dif(s[s.inz],'whiff'),dif(s[~s.inz],'whiff'),dif(D[(D.balls==0)&(D.strikes==0)],'sw'),dif(D[(D.balls==0)&(D.strikes==0)],'inz')))
    print('C2 swing by distance from the edge, in (<0 inside): '+' | '.join('%s %s %s'%(l,lev(q,'sw'),dif(q,'sw')) for l,a,b in (('<-5',-20,-5),('-5:-2',-5,-2),('-2:0',-2,0),('0:2',0,2),('2:5',2,5),('5:9',5,9),('9+',9,60)) for q in [D[(D.e>a)&(D.e<=b)]]))
    print('C3 miss a swing by type: '+' | '.join('%s %s %s'%(t,lev(q,'whiff'),dif(q,'whiff')) for t in ('FF','SI','SL','ST','CU','CH','FS') for q in [s[s.pitch_type.replace({'KC':'CU'})==t]]))
    print('C4 miss a swing by strikes: '+' | '.join('%d %s'%(k,dif(s[s.strikes==k],'whiff')) for k in (0,1,2)),'| chase by strikes',' | '.join('%d %s'%(k,dif(D[~D.inz&(D.strikes==k)&(D.e<9)],'sw')) for k in (0,1,2)))
    T=D[D['take']]; print('D called strike on takes by distance: '+' | '.join('%s %s %s'%(l,lev(q,'cs'),dif(q,'cs')) for l,a,b in (('-4:-2',-4,-2),('-2:-1',-2,-1),('-1:0',-1,0),('0:1',0,1),('1:2',1,2),('2:4',2,4)) for q in [T[(T.e>a)&(T.e<=b)]]),'| by year within 2 in',' '.join('%s %s'%(y,dif(q,'cs')) for y,q in T[abs(T.e)<=2].groupby('y')))
    X=D[D.launch_speed.notna()&D.bb_type.fillna('').str.strip().ne('')&~D.description.fillna('').str.contains('foul')].copy(); X['hit']=X.ev.isin(['single','double','triple']); X['hr']=X.ev.eq('home_run'); X['hh']=X.launch_speed>=95; X['sweet']=X.launch_angle.between(8,32)
    print('E contact: exit speed %s, 95+ %s, launch 8 to 32 %s, launch %s'%(dif(X,'launch_speed',1),dif(X,'hh'),dif(X,'sweet'),dif(X,'launch_angle',1)),'| exit speed 10 30 50 70 90 %%: home %s, away %s'%tuple(' '.join('%.1f'%v for v in X[X.h==h].launch_speed.quantile([.1,.3,.5,.7,.9])) for h in (1,0)))
    if D.bat_speed.notna().sum()>1e5: b=D[D.bat_speed>50]; print('E2 bat speed %s, swing length %s, attack angle %s, attack direction (pull side) %s, spread of attack direction %.2f/%.2f, timing: miss distance %s'%(dif(b,'bat_speed',1),dif(b,'swing_length',1),dif(b,'attack_angle',1),dif(b,'attack_direction',1),b[b.h==1].attack_direction.std(),b[b.h==0].attack_direction.std(),dif(b,'miss_distance',1)))
    X['c1']=(X.launch_speed//4).clip(12,29); X['c2']=(X.launch_angle//5).clip(-8,12); X['c3']=X.home_team; x=X[~X.hr]; g=x.groupby(['c1','c2']).hit.transform('mean'); x=x.assign(r=x.hit-g); print('F hits over what exit speed and launch give (homers out): %s | grounders (<8) %s, 8 to 25 %s, 25+ %s'%(dif(x,'r'),dif(x[x.launch_angle<8],'r'),dif(x[x.launch_angle.between(8,25)],'r'),dif(x[x.launch_angle>25],'r')))
    f=D[D.pitch_type=='FF']; print('G pitchers: four-seam speed %s (level %s), rise %s, extension %s; share of fastballs %s'%(dif(f,'release_speed',1),lev(f,'release_speed',1),dif(f,'pfx_z',12),dif(f,'release_extension',12),dif(D.assign(fb=D.pitch_type.isin(['FF','SI','FC'])),'fb')))
    t=P.groupby(['y','home_team','h']).w.mean().unstack(); r=(t[1]-t[0])*100; u=r.unstack(0); print('H home hitters less visitors in one park, by team-year: mean %.2f SD %.2f, noise SD %.2f, year to year %s'%(r.mean(),r.std(),(P.w.var()*1e4*2/ (len(P)/len(t)/2))**.5,' '.join('%.2f'%u.iloc[:,i].corr(u.iloc[:,i+1]) for i in range(u.shape[1]-1)) if u.shape[1]>1 else ''))
    m=P.groupby('home_team').agg(v=('w','size')); kk=P.groupby(['home_team','h']).k.mean().unstack(); kd=(kk[1]-kk[0])*100; print('H2 strikeouts by park, three years: '+' '.join('%s %+.1f'%i for i in kd.sort_values().round(1).items()))
    sf=P.sort_values(['game_pk','at_bat_number']).groupby(['game_pk','h']).pitcher.transform('first').eq(P.pitcher); print('I starters: w %s k %s bb %s | relievers: w %s k %s bb %s'%tuple(dif(q,c) for q in (P[sf],P[~sf]) for c in ('w','k','bb')))
    same=P.stand==P.p_throws; print('I2 same side w %s k %s | other side w %s k %s'%tuple(dif(q,c) for q in (P[same],P[~same]) for c in ('w','k')))
    if n=='MLB':
        G=P[P.h==0].groupby(['home_team','game_date']).batter.agg(set).reset_index().sort_values(['home_team','game_date']); s=[];pr=None
        for ht,dt,b in G.itertuples(index=False): k=1 if pr is None or pr[0]!=ht or len(b&pr[1])<4 else k+1; s.append(k); pr=(ht,b)
        G['sg']=s; Q=P.merge(G[['home_team','game_date','sg']],on=['home_team','game_date']); print('J by game of the series: '+' | '.join('%s %s k %s'%(l,dif(q,'w'),dif(q,'k')) for l,a,b in (('1',1,1),('2',2,2),('3+',3,9)) for q in [Q[Q.sg.between(a,b)]]))
if __name__=='__main__':
    with Pool(4) as Pp:
        w=sys.argv[3]
        if w=='mlb':
            c=sys.argv[1]
            if os.path.exists(c): M=pd.read_pickle(c)
            else: M=pd.concat(Pp.map(one,[p for y in (2024,2025,2026) for p in sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y))])).reset_index(drop=True); M.to_pickle(c)
            go(M,'MLB')
        else: go(pd.concat(Pp.map(one,[p for x in sys.argv[3:] for p in sorted(glob.glob(x+'/pitches-*'))])).reset_index(drop=True),'OURS')
