# Double plays on grounders, step by step: chances, then what becomes of them, by how hard, where and who; MLB beside played seasons.   SCR=.. python3 dp.py NAME=ARM:901,902 ..
import sys,os,numpy as np,pandas as pd; S=os.environ['SCR']
def mlb():
    b=pd.read_pickle(S+'/m/bip.pkl'); G=2*b.game_pk.nunique(); e=b.events.fillna(''); d=pd.DataFrame(dict(ev=b.launch_speed,la=b.launch_angle,pull=b.pull,spray=b.spray,L=(b.stand=='L').astype(int),on=b.on_1b.notna()*1+b.on_2b.notna()*2+b.on_3b.notna()*4,outs=b.outs_when_up,bunt=b.bunt,batter=b.batter,y=b.y,inn=b.inning))
    d['k']=np.select([e.eq('grounded_into_double_play'),e.isin(['double_play','sac_fly_double_play','triple_play']),e.isin(['force_out','fielders_choice','fielders_choice_out']),e.eq('single'),e.isin(['double','triple']),e.eq('home_run'),e.str.contains('error')],['DP','xDP','FC','1B','XB','HR','E'],'out'); d['who']=b.hit_location; d['des']=b.des
    return d[~d.bunt],G
def ours(a):
    n,s=a.split(':'); o=[]; s=s.split(',')
    for i in s: o.append(np.fromfile(f'{S}/pit/{n}-{i}.bip','<f4').reshape(-1,17))
    x=np.concatenate(o); c=x[:,5].astype(int); d=pd.DataFrame(dict(ev=x[:,0],la=x[:,1],spray=x[:,2],pull=x[:,3],L=x[:,4].astype(int),on=x[:,9].astype(int),outs=x[:,10].astype(int),who=x[:,6]+1,dv=x[:,14],tp=x[:,11],t1=x[:,12],tb=x[:,13],r=x[:,15],hang=x[:,8],code=c)); d['k']=np.array(['x','out','out','out','out','DP','FC','E','1B','XB','XB','HR'])[c]
    d.loc[(d.dv==3)&(d.k=='out'),'k']='xDP'; return d,4860*len(s)
if __name__=='__main__':
    A={'MLB':mlb()}; [A.__setitem__(a.split('=')[0],ours(a.split('=')[1])) for a in sys.argv[1:]]; K=['DP','FC','out','1B','XB','E']
    for n,(d,G) in A.items():
        g=d[(d.la<10)]; r1=(g.on&1)>0; c=g[r1&(g.outs<2)]; f=d[((d.on&1)>0)&(d.outs<2)]
        print(f'{n}: a team-game: balls in play {len(d)/G:.2f}, runner on first and under two out {len(f)/G:.2f}, of them grounders {len(c)/G:.3f} ({100*len(c)/len(f):.1f} %) | DP on them {(c.k=="DP").sum()/G:.3f}, all grounder DP {(d.k=="DP").sum()/G:.3f}, others in play {(d.k=="xDP").sum()/G:.3f}, for 100 chances {100*(c.k=="DP").mean():.1f}'); print('   what becomes of a chance, %:',' '.join('%s %.1f'%(k,100*(c.k==k).mean()) for k in K),'| by outs 0, 1: DP',' '.join('%.1f'%(100*(c.k[c.outs==o]=='DP').mean()) for o in(0,1)),'| bases 1, 12, 13, 123: share',' '.join('%.1f'%(100*(c.on==o).mean()) for o in(1,3,5,7)),'DP',' '.join('%.1f'%(100*(c.k[c.on==o]=='DP').mean()) for o in(1,3,5,7)))
    def cut(t,col,E,sel=lambda c:c):
        print('by',t,E)
        for n,(d,G) in A.items():
            c=d[(d.la<10)&((d.on&1)>0)&(d.outs<2)]; c=sel(c); q=pd.cut(c[col],E,right=False); z=c.groupby(q,observed=False).k
            print('  %-5s share'%n,' '.join('%5.1f'%v for v in 100*z.size()/len(c)),'| DP',' '.join('%5.1f'%v for v in 100*z.apply(lambda v:(v=='DP').mean())),'| FC',' '.join('%5.1f'%v for v in 100*z.apply(lambda v:(v=='FC').mean())),'| batter out',' '.join('%5.1f'%v for v in 100*z.apply(lambda v:(v=='out').mean())),'| hits',' '.join('%5.1f'%v for v in 100*z.apply(lambda v:v.isin(['1B','XB']).mean())))
    cut('exit speed','ev',[0,60,70,80,90,95,100,105,130]); cut('launch','la',[-91,-40,-25,-15,-8,-2,4,10]); cut('direction, third to first','spray',[-46,-36,-27,-18,-9,0,9,18,27,36,46]); cut('batter side','L',[0,1,2]); cut('fielder P C 1B 2B 3B SS OF','who',[1,2,3,4,5,6,7,10])
