# Which fouls does a better contact hitter trade his misses for? Fouls by launch, by hitters' misses in fifths; and balls in play by kind: share and hits. MLB beside ours (state.md 517d).   python3 -I contactfouls.py [DIR ..]
import pandas as pd,numpy as np,glob,sys
H={'single','double','triple','home_run'}; cols='game_pk batter events launch_speed launch_angle bunt swing whiff foul inplay strikes'.split()
def go(n,L):
    A=[];B=[];C=[]
    for ps in L:
        d=pd.concat([pd.read_csv(p,sep='\t',usecols=cols,low_memory=False) for p in ps]); d=d[(d.bunt!=1)&(d.swing==1)]; g=d.groupby('batter').agg(s=('swing','size'),w=('whiff','sum')); g=g[g.s>=500]; g['f']=pd.qcut(g.w/g.s,5,labels=False); d=d[d.batter.isin(g.index)].copy(); d['f']=d.batter.map(g.f)
        la,ev=d.launch_angle,d.launch_speed; fo=d.foul==1; has=fo&la.notna(); C.append((has.sum()/fo.sum()))
        k=pd.DataFrame(dict(f=d.f,n=1,fo=fo,has=has,up=has&(la>50),down=has&(la<-20),flat=has&la.between(-20,50),flath=has&la.between(-20,50)&(ev>=80),ip=d.inplay==1)); A.append(k.groupby('f').sum())
        i=d[(d.inplay==1)&la.notna()]; t=np.select([i.launch_angle<10,i.launch_angle<25,i.launch_angle<=50],['ground','line','fly'],'pop'); h=i.events.isin(H); hr=i.events=='home_run'; q=pd.DataFrame(dict(t=t,h=h,hr=hr,ev=i.launch_speed,hard=i.launch_speed>=95)).groupby('t').agg(n=('h','size'),h=('h','mean'),hr=('hr','mean'),ev=('ev','mean'),hard=('hard','mean')); q['n']/=q.n.sum(); B.append(q)
    a=sum(A); print('\n'+n+' (fouls with a launch angle: %.0f %%)'%(100*np.mean(C))); print('  fifths, fewest misses first; of 100 swings: fouls | of them popped up over 50, chopped under -20, flat -20..50, flat and 80+ mph, no launch angle (ours: every one straight back or glanced) | in play | fouls among touched')
    for f,r in a.iterrows(): s=100/r.n; print('   %.1f | %.1f %.1f %.1f %.1f, %.1f | %.1f | %.1f %%'%(s*r.fo,s*r.up,s*r.down,s*r.flat,s*r.flath,s*(r.fo-r.has),s*r.ip,100*r.fo/(r.fo+r.ip)))
    b=sum(B)/len(B); print('  balls in play: share, hits, homers, exit speed, 95+ mph'); [print('   %-7s %.1f %%  .%03.0f  %.1f %%  %.1f  %.1f %%'%(k,100*r.n,1000*r.h,100*r.hr,r.ev,100*r.hard)) for k,r in b.loc[['ground','line','fly','pop']].iterrows()]
go('MLB',[sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)) for y in (2024,2025,2026)])
if len(sys.argv)>1: go('ours',[glob.glob(p+'/pitches-*') for p in sys.argv[1:]])
