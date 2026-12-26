# r24arch/doubleskind.py with our launch in whole degrees, as Savant gives MLB's (state.md 521)
# Doubles and triples a team-game by launch, exit speed and side, MLB beside ours: do totals agree by faults that hide each other? (state.md 520a).   python3 -I doubleskind.py DIR..
import pandas as pd,numpy as np,glob,sys
C='game_pk events launch_speed launch_angle hc_x hc_y inplay bunt stand spray'.split()
def load(ps,yrs):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False) for p in ps]); g=2*2430*yrs; d=d[(d.inplay==1)&(d.bunt!=1)].copy(); d['launch_angle']=np.floor(d.launch_angle.astype(float)+.5); a=d.spray.astype(float) if 'spray' in d else np.degrees(np.arctan2(d.hc_x.astype(float)-126,205-d.hc_y.astype(float))); d['pull']=np.where(d.stand=='R',-a,a); return d,g
M,gm=load([p for y in (2024,2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)],3); O,go=load([p for x in sys.argv[1:] for p in glob.glob(x+'/pitches-*')],len(sys.argv)-1)
def tab(t,col,b):
    print(t,'| doubles a team-game MLB, ours, gap | triples MLB, ours | balls a team-game MLB, ours | hits (no homers) a ball MLB, ours')
    for x,z in zip(b[:-1],b[1:]):
        u,v=M[M[col].between(x,z,inclusive='left')],O[O[col].between(x,z,inclusive='left')]; f=lambda d,k,g:(d.events==k).sum()/g; h=lambda d:d[d.events!='home_run'].events.isin(['single','double','triple']).mean()
        print('   %4d..%4d  %.3f %.3f %+.3f | %.3f %.3f | %5.2f %5.2f | %.3f %.3f'%(x,z,f(u,'double',gm),f(v,'double',go),f(v,'double',go)-f(u,'double',gm),f(u,'triple',gm),f(v,'triple',go),len(u)/gm,len(v)/go,h(u),h(v)))
print('all: doubles %.3f %.3f, triples %.3f %.3f'%tuple((d.events==k).sum()/g for k in ('double','triple') for d,g in ((M,gm),(O,go))))
tab('launch','launch_angle',(-90,0,10,15,20,25,30,40,60,91)); tab('side (pull +)','pull',(-50,-30,-15,0,15,30,50)); tab('exit speed','launch_speed',(0,70,80,90,95,100,105,130))
