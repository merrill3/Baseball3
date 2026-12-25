# Whole shapes, not averages: our distributions beside MLB's at four levels: a ball, a plate appearance, a team-game, a player-season (state.md 496f).
# python3 -I shapes.py SEASONDIR ..  (seasons from node tools/audit.js engine-cache); MLB: cache v1. "Shape": the largest gap between the two curves after centring each on its own median, in points.
import pandas as pd,numpy as np,glob,os,sys; from multiprocessing import Pool
num='game_pk at_bat_number pitch_number inning batter pitcher outs_when_up on_1b on_2b on_3b release_speed plate_x plate_z launch_speed launch_angle bat_speed swing whiff inplay bunt'.split(); OUT=['strikeout','strikeout_double_play']
def load(a):
    p,n=a; use=num+['events','inning_topbot','pitch_type']; d=pd.concat([pd.read_csv(f,sep='\t',usecols=use,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    for c in num: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d=d.sort_values(['game_pk','at_bat_number','pitch_number'],kind='stable'); d['on']=d[['on_1b','on_2b','on_3b']].notna().sum(axis=1); ev=d.events.fillna('').astype(str); d['ev']=ev; k=['game_pk','at_bat_number']
    g=d.groupby(k,sort=False); a=g.agg(b=('batter','last'),p=('pitcher','last'),inn=('inning','first'),tb=('inning_topbot','first'),o=('outs_when_up','first'),on=('on','first'),ev=('ev','last'),n=('ev','size')).reset_index(); x=a.shift(-1); same=(x.game_pk==a.game_pk)&(x.inn==a.inn)&(x.tb==a.tb); hit=a.ev.isin(['single','double','triple','home_run'])
    a['r']=np.where(same,(1+a.on-(x.o-a.o)-x.on).clip(0,4),np.where((x.game_pk!=a.game_pk)&hit,1,0)); a['h']=hit; a['hr']=a.ev=='home_run'; a['k']=a.ev.str.startswith('strikeout'); a['bb']=a.ev=='walk'
    R={}; t=a.groupby(['game_pk','tb'])[['r','h','hr','k','bb','n']].sum(); [R.__setitem__('team-game: '+m,t[c].values.astype(float)) for c,m in (('r','runs'),('h','hits'),('hr','homers'),('k','strikeouts'),('bb','walks'),('n','pitches'))]
    i=a.groupby(['game_pk','inn','tb'])['r'].sum().values.astype(float); R['half-inning: runs']=i; R['plate appearance: pitches']=a.n.values.astype(float)
    b=d[(d.inplay==1)&(d.bunt!=1)]; R['ball: exit speed']=b.launch_speed.dropna().values; R['ball: launch']=b.launch_angle.dropna().values; R['ball: exit speed, 10 to 25']=b.launch_speed[b.launch_angle.between(10,25)].dropna().values; R['ball: exit speed, 25 to 50']=b.launch_speed[b.launch_angle.between(25,50)].dropna().values; R['ball: exit speed, grounders']=b.launch_speed[b.launch_angle<10].dropna().values
    s=d[(d.swing==1)&(d.bat_speed>=50)]; R['swing: bat speed']=s.bat_speed.values; R['swing: bat speed less own usual']=(s.bat_speed-s.groupby('batter').bat_speed.transform('mean')).values; F=d[d.pitch_type=='FF']; R['pitch: four-seamers, mph']=F.release_speed.dropna().values; R['pitch: height']=d.plate_z.dropna().values; R['pitch: side']=d.plate_x.dropna().values
    for w,nm,lo in (('b','hitter',350),('p','pitcher',350)):
        q=a.groupby(w).agg(n=('ev','size'),h=('h','sum'),hr=('hr','sum'),k=('k','sum'),bb=('bb','sum')); q=q[q.n>=lo]; 
        for c,m in (('k','strikeouts, %'),('bb','walks, %'),('hr','homers, %'),('h','hits, %')): R[f'{nm}-season: {m}']=(100*q[c]/q.n).values
        gg=a[a[w].isin(q.index)].groupby([w,'game_pk']).agg(n=('ev','size'),h=('h','sum'),k=('k','sum')); R[f'{nm}-game: hits']=gg.h[gg.n>=(4 if w=='b' else 18)].values.astype(float); R[f'{nm}-game: strikeouts']=gg.k[gg.n>=(4 if w=='b' else 18)].values.astype(float)
    return R
if __name__=='__main__':
    C='/root/b3-audit/cache'; J=[(f'{C}/pitches-{y}-*.tsv.gz',str(y)) for y in (2024,2025,2026)]+[(x+'/pitches-*.tsv.gz',x) for x in sys.argv[1:]]
    with Pool(3) as p: Z=p.map(load,J)
    def gap(a,b):
        a=a-np.median(a); b=b-np.median(b); g=np.unique(np.concatenate([np.quantile(a,np.linspace(0,1,400)),np.quantile(b,np.linspace(0,1,400))])); return 100*np.abs(np.searchsorted(np.sort(a),g,'right')/len(a)-np.searchsorted(np.sort(b),g,'right')/len(b)).max()
    L=[]
    for k in Z[0]:
        M,O=np.concatenate([z[k] for z in Z[:3]]),np.concatenate([z[k] for z in Z[3:]]); own=max(gap(Z[i][k],Z[j][k]) for i,j in ((0,1),(0,2),(1,2))); f=lambda v:'%7.2f %6.2f %7.1f %7.1f %7.1f %7.1f'%(v.mean(),v.std(),*np.quantile(v,[.01,.1,.9,.99])); L.append((gap(M,O)-own,k,gap(M,O),own,f(M),f(O)))
    L.sort(reverse=True); print('%-36s %6s %6s | MLB mean, spread, 1st, 10th, 90th, 99th            | ours'%('','shape','MLB own'))
    for x in L: print('%-36s %6.1f %6.1f | %s | %s'%(x[1],x[2],x[3],x[4],x[5]))
