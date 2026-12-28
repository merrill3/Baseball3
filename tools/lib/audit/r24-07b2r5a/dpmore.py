# 7b2r5a: does part A move double plays? A team-game's double plays, arm less arm, season by season (the same seed in both), then which plays carry it: dp75.py's bases on the ground, by outs, each split into how many such balls there are and how many of 100 are doubled.
#   SEEDS=108,.. python3 -W ignore dpmore.py DIR ARM LESS
import pandas as pd,numpy as np,glob,sys,os; D,A,G=sys.argv[1:4]; S=[int(s) for s in os.environ.get('SEEDS','108,109,110,111,112,113,114,115').split(',')]; U=['game_pk','events','launch_angle','on_1b','on_2b','on_3b','outs_when_up']
def one(q,s):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=U,low_memory=False) for f in glob.glob('%s/%s-%d/*.gz'%(D,q,s))]); n=2*d.game_pk.nunique(); d=d[d.events.notna()]; y=d.events.isin(['double_play','grounded_into_double_play']); g=(d.launch_angle<10); a,b,c=d.on_1b.notna(),d.on_2b.notna(),d.on_3b.notna(); o=d.outs_when_up; r={'all':(len(d)/n,y.sum()/n)}
    M={'ground':g,'not ground':~g,'ground, first on, under 2 out':g&a&(o<2),'  first only':g&a&~b&~c&(o<2),'  first and second':g&a&b&~c&(o<2),'  third on too':g&a&c&(o<2),'  first only, none out':g&a&~b&~c&(o==0),'  first only, one out':g&a&~b&~c&(o==1),'under 2 out, first on, any ball':a&(o<2)&d.launch_angle.notna()}
    for k,m in M.items(): r[k]=(m.sum()/n,(y&m).sum()/n)
    return r
X={(q,s):one(q,s) for q in (A,G) for s in S}; e=lambda v:v.std(ddof=1)/len(v)**.5
print('%s less %s, seeds %s; a team-game (error by season)'%(A,G,S))
for k in X[(A,S[0])]:
    a=np.array([X[(A,s)][k] for s in S]); g=np.array([X[(G,s)][k] for s in S]); z=a-g; p=100*(a[:,1]/a[:,0]-g[:,1]/g[:,0])
    print('  %-32s double plays %.4f %.4f %+.4f (%.4f) | balls %.4f %.4f %+.4f (%.4f) | of 100 %.2f %.2f %+.2f (%.2f) | %s'%(k,a[:,1].mean(),g[:,1].mean(),z[:,1].mean(),e(z[:,1]),a[:,0].mean(),g[:,0].mean(),z[:,0].mean(),e(z[:,0]),100*(a[:,1]/a[:,0]).mean(),100*(g[:,1]/g[:,0]).mean(),p.mean(),e(p),' '.join('%+.3f'%x for x in z[:,1])))
