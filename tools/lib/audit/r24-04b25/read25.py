# MLB's own balls: what MLB made of them beside tosses of them through a copy's field (toss25.js), and our played balls beside, by launch, speed and side (state.md 521).
#   SCR=.. python3 read25.py BALLS NAME=TOSS.f32 .. [NAME=DIR,DIR ..]     (a DIR: exported seasons)
import sys,os,glob,numpy as np,pandas as pd; S=os.environ['SCR']; K=['1B','2B','3B','HR']
CO='i code who t x y lr lt ld wt wh fence hr caught lfx lfy cfx cfy rfx rfy'.split()
def balls(n): b=pd.read_pickle(f'{S}/m/{n}.pkl').reset_index(drop=True); b['k']=b.events.map({'single':1,'double':2,'triple':3,'home_run':4}).fillna(0).astype(int); b['ev'],b['la']=b.launch_speed,b.launch_angle; return b
def toss(f,b):
    t=pd.DataFrame(np.fromfile(f,'<f4').reshape(-1,20),columns=CO); t['i']=t.i.astype(int); t=t[t.code>0]; t['k']=np.where(t.code>=8,t.code-7,0).astype(int); return t.join(b[['ev','la','pull','stand','home_team']],on='i')
def seasons(v):
    C='game_pk events launch_speed launch_angle inplay bunt stand spray home_team hit_distance_sc'.split(); d=pd.concat([pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False) for x in v.split(',') for p in sorted(glob.glob(x+'/pitches-*'))]); g=2*d.game_pk.nunique(); d=d[(d.inplay==1)&(d.bunt!=1)&d.launch_speed.notna()].copy()
    d['ev'],d['la']=d.launch_speed,d.launch_angle; d['pull']=np.where(d.stand=='R',-d.spray,d.spray); d['k']=d.events.map({'single':1,'double':2,'triple':3,'home_run':4}).fillna(0).astype(int); d=d[(d.home_team!='MTL')&(d.home_team!='NM')]; return d
def get(a,b): n,_,v=a.partition('='); return n,(toss(v,b) if os.path.isfile(v.split(',')[0]) else seasons(v))
def tab(t,Z,rows,f,fmt='%6.3f'):
    print(t); print('   %-22s'%'',' '.join('%7s'%n for n,_ in Z),'   balls',' '.join('%7s'%n for n,_ in Z))
    for l,m in rows:
        q=[d[m(d)] for _,d in Z]; print('   %-22s'%l,' '.join(('%7s'%(fmt%f(x)) if len(x)>20 else '      -') for x in q),'        ',' '.join('%7d'%len(x) for x in q))
def cut(c,e): return [('%s %g..%g'%(c,u,v),lambda d,u=u,v=v:d[c].between(u,v,inclusive='left')) for u,v in zip(e,e[1:])]
stay=lambda d:d.k<4; hits=lambda x:x.k.between(1,3).mean(); share=lambda k:(lambda x:(x.k==k).mean())
if __name__=='__main__':
    b=balls(sys.argv[1]); Z=[('MLB',b)]+[get(a,b) for a in sys.argv[2:]]
    H=[(n,d[(d.ev>=95)&d.la.between(25,50)]) for n,d in Z]; print('hard flies (95+, 25 to 50): homers',' '.join('%s %.3f'%(n,(d.k==4).mean()) for n,d in H),'| hits when it stays in',' '.join('%s %.4f'%(n,hits(d[stay(d)])) for n,d in H))
    I=[(n,d[stay(d)]) for n,d in H]; tab('hard flies that stay in: hits a ball',I,cut('la',[25,30,35,40,50])+cut('ev',[95,98,101,104,125])+cut('pull',[-45,-30,-15,0,15,30,45]),hits)
    for t,k in(('doubles',2),('triples',3),('homers',4)): tab('all balls: %s for 100 balls'%t,Z,cut('la',[-90,0,10,15,20,25,30,35,40,50,90])+cut('ev',[0,70,80,90,95,100,105,130])+cut('pull',[-45,-30,-15,0,15,30,45])+[('all',lambda d:d.k>=0)],lambda x,k=k:100*(x.k==k).mean(),'%.2f')
    tab('all balls that stay: hits a ball',[(n,d[stay(d)]) for n,d in Z],cut('la',[-90,0,10,15,20,25,30,35,40,50,90]),hits)
