# 7b2f2: how often runners take the extra base on singles an outfielder had, MLB (Savant's search files: where each man stands at the next batter) beside our seasons (rec48.js): first to third with second empty, second to home with first empty; by launch; by field.   python3 -W ignore adv.py "SEEDS" ARM ..
import pandas as pd,numpy as np,glob,sys,json; from multiprocessing import Pool
HC='code ev la sp L park who t x y sx sy outs r1 r2 r3 t1 t2 t3 bTo vb a2 a3 a4 err outb thr going ready _'.split()
def hits(a,S,D='/root/w/r8'): M=json.load(open('/root/w/parks.json'))['id'].index('MTL') if 0 else None; return pd.concat([pd.DataFrame(np.fromfile('%s/%s-%s.hit'%(D,a,s),'f4').reshape(-1,30).astype('f8'),columns=HC).assign(seed=s) for s in S],ignore_index=True)
C='game_pk at_bat_number inning inning_topbot events launch_angle hit_location on_1b on_2b on_3b outs_when_up bat_score post_bat_score'.split()
def one(p): return pd.read_csv(p,usecols=C+['des'],low_memory=False)
LB=((-90,14),(14,28),(28,90))
if __name__=='__main__':
    S=sys.argv[1].split(); print('of 100 singles an outfielder had: launch under 14 | 14 to 28 | 28 up; first to third or home: all (left center right) n; second to home n')
    # MLB: the search files hold balls in play only, so the next batter is known when he too put it in play; the runner's own place comes from the play's text instead
    m=pd.concat([one(f) for f in glob.glob('/root/w/bip/bip-*.csv')]).drop_duplicates(['game_pk','at_bat_number']); m=m[(m.events=='single')&(m.hit_location>=7)&~m.des.fillna('').str.contains('bunt|error')]
    q=m[m.on_1b.notna()&m.on_2b.isna()]; r=m[m.on_2b.notna()&m.on_1b.isna()&m.on_3b.isna()]; o=[]
    for a,b in LB: x=q[(q.launch_angle>=a)&(q.launch_angle<b)]; up=x.des.str.contains(r'to 3rd|scores')&~(x.on_3b.notna()&~x.des.str.contains('to 3rd')); y=r[(r.launch_angle>=a)&(r.launch_angle<b)]; o.append('%3.0f (%s) %5d; %3.0f %5d'%(100*up.mean(),' '.join('%2.0f'%(100*up[x.hit_location==p].mean()) for p in (7,8,9)),len(x),100*y.des.str.contains('scores').mean(),len(y)))
    print('%-10s'%'MLB',' | '.join(o))
    for n in sys.argv[2:]:
        d=hits(n,S); d=d[(d.code==1)&(d.err==0)]; q=d[(d.r1>0)&(d.r2==0)]; r=d[(d.r2>0)&(d.r1==0)&(d.r3==0)]; o=[]
        for a,b in LB: x=q[(q.la>=a)&(q.la<b)]; up=x.t1>=3; y=r[(r.la>=a)&(r.la<b)]; o.append('%3.0f (%s) %5d; %3.0f %5d'%(100*up.mean(),' '.join('%2.0f'%(100*up[x.who==p].mean()) for p in (7,8,9)),len(x),100*(y.t2==4).mean(),len(y)))
        print('%-10s'%n,' | '.join(o))
