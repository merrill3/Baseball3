# MLB: what a better bat-to-ball skill goes with. A hitter's misses a swing for the pitches seen (type, place, speed, two strikes), from every other game; results from the games between, so luck isn't shared; bat speed, chases, launch and squared up held (state.md 517d).   python3 -I contactmlb.py [DIR ..: our seasons]
import pandas as pd,numpy as np,glob,sys
H={'single','double','triple','home_run'};KS={'strikeout','strikeout_double_play'}
OUT=KS|{'field_out','grounded_into_double_play','force_out','double_play','field_error','fielders_choice','fielders_choice_out','triple_play'}
cols='game_pk game_date at_bat_number pitch_number batter balls strikes pitch_type release_speed plate_x plate_z events launch_speed launch_angle bat_speed bunt swing whiff foul inplay'.split()
def season(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=cols,low_memory=False) for p in ps]); d=d[d.bunt!=1]
    for c in cols:
        if c not in('game_date','pitch_type','events'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d['odd']=pd.factorize(d.game_pk,sort=True)[0]%2; e=d.events; d['H']=e.isin(H);d['K']=e.isin(KS);d['AB']=e.isin(OUT|H);d['HR']=e=='home_run';d['BB']=e=='walk';d['PA']=e.isin(OUT|H|{'walk','hit_by_pitch','sac_fly'})
    s=d[(d.swing==1)&d.plate_x.notna()&d.plate_z.notna()].copy(); s['cell']=s.pitch_type.astype(str)+'_'+(s.plate_x/.33).round().clip(-5,5).astype(int).astype(str)+'_'+(s.plate_z/.4).round().clip(0,12).astype(int).astype(str)+'_'+(s.strikes==2).astype(int).astype(str)
    g=s.groupby('cell').whiff.agg(['mean','size']); s['miss']=s.whiff-s.cell.map((g['mean']*g['size']+.25*20)/(g['size']+20))
    z=(d.plate_x.abs()<=.83)&d.plate_z.between(1.5,3.5); d['oz']=~z&d.plate_x.notna(); d['ch']=d.oz&(d.swing==1); ip=d.inplay==1; d['ip']=ip; d['ev']=d.launch_speed.where(ip); d['la']=d.launch_angle.where(ip)
    d['hard']=(d.ev>=95).where(d.ev.notna()).astype(float); d['weak']=(d.ev<70).where(d.ev.notna()).astype(float); d['line']=d.la.between(8,32).where(d.la.notna()).astype(float); d['pop']=(d.la>50).where(d.la.notna()).astype(float); d['low']=(d.la<-10).where(d.la.notna()).astype(float); d['bs']=d.bat_speed.where((d.swing==1)&(d.bat_speed>=50)); d['fl']=d.foul
    R=[]
    for o in (0,1):
        a=s[s.odd==o].groupby('batter').miss.agg(['mean','size']); x=d[d.odd==o].groupby('batter'); y=d[d.odd!=o].groupby('batter')
        S=y[['H','K','AB','HR','BB','PA','swing','fl','ip','whiff']].sum(); M=y[['ev','la','hard','weak','line','pop','low']].mean()
        r=pd.DataFrame(dict(miss=100*a['mean'],n=a['size'],bs=x.bs.mean(),ch=x.ch.sum()/x.oz.sum(),lift=x.la.mean(),AVG=1000*S.H/S.AB,K=100*S.K/S.PA,BB=100*S.BB/S.PA,HR=100*S.HR/S.PA,BABIP=1000*(S.H-S.HR)/(S.AB-S.K-S.HR),H_con=1000*S.H/(S.AB-S.K),whiff=100*S.whiff/S.swing,foul=100*S.fl/S.swing,inplay=100*S.ip/S.swing,EV=M.ev,hard=100*M.hard,weak=100*M.weak,LA=M.la,low=100*M.low,line=100*M.line,pop=100*M['pop'],PA=S.PA)); R.append(r[(r.n>=250)&(r.PA>=120)].reset_index())
    return pd.concat(R)
Y=['AVG','K','BB','HR','BABIP','H_con','whiff','foul','inplay','EV','hard','weak','LA','low','line','pop']
def fit(T,X):
    A=np.column_stack([np.ones(len(T))]+[(T[c]-T[c].mean()) for c in X]); w=T.PA.values; I=np.linalg.inv(A.T@(A*w[:,None])); o=[]
    for y in Y:
        b=I@(A.T@(w*T[y].values)); e=T[y].values-A@b; S=np.zeros((A.shape[1],)*2)
        for i in np.unique(T.batter): k=(T.batter==i).values; s=(A[k]*(w[k]*e[k])[:,None]).sum(0); S+=np.outer(s,s)
        o.append((b[1],np.sqrt((I@S@I)[1,1])))
    return o
def go(n,L):
    T=[]
    for ps in L: t=season(ps); T.append(t.assign(**{c:t[c]-np.average(t[c],weights=t.PA)+0 for c in Y+['miss','bs','ch','lift']}))
    T=pd.concat(T).dropna(); 
    # reliability of the miss: both halves of a hitter-season
    print(f'\n{n}: {len(T)} half-seasons, misses spread {T.miss.std():.2f} points; for 5 points FEWER misses a swing in the other half of the games')
    for l,X in (('nothing held',['miss']),('bat speed held',['miss','bs']),('bat speed, chases, launch held',['miss','bs','ch','lift'])):
        o=fit(T,X); k=dict(zip(Y,o)); f=-5/ k['whiff'][0]*1.0; sc=-5/ (k['whiff'][0]); print('  %-32s'%l,' | '.join('%s %+.2f (%.2f)'%(y,sc*k[y][0],abs(sc)*k[y][1]) for y in Y))
go('MLB',[sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)) for y in (2024,2025,2026)])
if len(sys.argv)>1: go('ours',[glob.glob(p+'/pitches-*') for p in sys.argv[1:]])
