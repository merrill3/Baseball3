# Doubles by exit speed: how much of each row's gap is which balls we hit (launch, side, speed) and how much is what becomes of like balls (state.md 521).   SCR=.. python3 speedrows.py DIR,DIR [TOSS.f32]
import sys; sys.path.insert(0,'tools/lib/audit/r24-04b25'); from read25 import *
M=pd.concat([pd.read_csv(p,sep='\t',usecols='game_pk events launch_speed launch_angle hc_x hc_y inplay bunt stand'.split(),low_memory=False) for y in(2024,2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)]); M=M[(M.inplay==1)&(M.bunt!=1)&M.launch_speed.notna()&M.hc_x.notna()].copy(); a=np.degrees(np.arctan2(M.hc_x.astype(float)-126,205-M.hc_y.astype(float))); M['pull']=np.where(M.stand=='R',-a,a); M['ev'],M['la']=M.launch_speed.astype(float),M.launch_angle.astype(float); M['k']=M.events.map({'single':1,'double':2,'triple':3,'home_run':4}).fillna(0).astype(int)
V=sys.argv[1].split(','); O=pd.concat([seasons(v) for v in V]); O['la']=np.floor(O.la.astype(float)+.5); gm,go=2*M.game_pk.nunique(),2*sum(seasons(v).game_pk.nunique() for v in V)
def cell(d): return np.digitize(d.la,[0,6,10,13,16,19,22,25,28,32,37,45])*1000+np.digitize(d.pull,[-39,-30,-22,-12,0,12,22,30,39])*20+np.digitize(d.ev,[60,70,75,80,85,90,95,97.5,100,102.5,105,108,111])
for d in(M,O): d['c']=cell(d)
r=M.groupby('c').k.agg(['size']+[]).join(pd.DataFrame({j:(M.k==j).groupby(M.c).mean() for j in(2,3,4)})); O=O.join(r,on='c'); O[[2,3,4]]=O[[2,3,4]].fillna(0)
print('speed | doubles MLB, ours, gap = our balls + what becomes of them | homers MLB, MLB on our balls, ours')
for l,h in((0,70),(70,80),(80,90),(90,95),(95,100),(100,105),(105,130),(0,130)):
    p,q=[d[d.ev.between(l,h,inclusive='left')] for d in(M,O)]; x,y,z=(p.k==2).sum()/gm,q[2].sum()/go,(q.k==2).sum()/go
    print('%3d-%3d | %.3f %.3f %+.3f = %+.3f %+.3f | %.3f %.3f %.3f'%(l,h,x,z,z-x,y-x,z-y,(p.k==4).sum()/gm,q[4].sum()/go,(q.k==4).sum()/go))
for l,h in((70,80),(100,105),(105,130)):
    print('balls a team-game at %d-%d by launch, MLB / ours:'%(l,h),'  '.join('%d..%d %.3f/%.3f'%(u,v,*[d[d.ev.between(l,h,inclusive='left')&d.la.between(u,v,inclusive='left')].shape[0]/g for d,g in((M,gm),(O,go))]) for u,v in((-90,0),(0,10),(10,15),(15,20),(20,25),(25,30),(30,40),(40,91))))
    print('   ... what becomes of them, by launch, 1000ths:','  '.join('%d..%d %+.0f'%(u,v,1000*((w:=O[O.ev.between(l,h,inclusive='left')&O.la.between(u,v,inclusive='left')]).k.eq(2).sum()-w[2].sum())/go) for u,v in((-90,0),(0,10),(10,15),(15,20),(20,25),(25,30),(30,40),(40,91))))
