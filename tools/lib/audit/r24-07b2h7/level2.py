# 7b2h7, 1b: why the two numbers of level.py leave the hard flies short: the gap by exit speed; then the same fit with the five sides' mean (hard flies, 1.5 ft) among its rows, small steps.   python3 -W ignore level2.py
from lib7 import *; from multiprocessing.pool import ThreadPool
EB=(64,76,84,90,95,100,114); UB=((15,20),(20,25),(25,30),(30,40),(40,60))
def speed(nm,o):
    a,b=o; e=np.clip(a.r-D.dist,-90,90); z=np.clip(b.t-(S.t-SL*(S.dist-b.r)),-1,1); print('\n'+nm+': 2024 and 2026, by launch (rows) and exit speed',EB,'feet | seconds | balls')
    for u,v in UB: k=(D.y!=2025)&(D.la0>=u)&(D.la0<v); q=(S.y!=2025)&S.has&(S.la0>=u)&(S.la0<v); print('  %d-%d'%(u,v),T([e[k&(D.ev0>=x)&(D.ev0<y)].mean() for x,y in zip(EB,EB[1:])],'%+5.1f'),'|',T([z[q&(S.ev0>=x)&(S.ev0<y)].mean() if (q&(S.ev0>=x)&(S.ev0<y)).sum()>40 else np.nan for x,y in zip(EB,EB[1:])],'%+5.2f'),'|',T([(k&(D.ev0>=x)&(D.ev0<y)).sum() for x,y in zip(EB,EB[1:])],'%5.0f'))
G4=json.load(open(HERE+'/../r24-07b2h4/arms/g4.json')); ST={'BALL.lift':-.05,'BALL.drag':.01,'BALL.bend.sat':.1,'BALL.bend.W':.1}
kD=(D.y!=2025)&(D.game_pk%2==0); kS=(S.y!=2025)&(S.game_pk%2==0); v=lambda o:np.r_[feet(o[0],kD)/3,secs(o[1],kS)/.05,five(o[0],kD).mean()/1.5]
if __name__=='__main__':
    o0=fl(); v0=v(o0); speed('today',o0); speed('lift x .946, drag x 1.0175',fl(None,{'BALL.lift':.94616,'BALL.drag':1.0175})); C={}
    J={n:(v(fl(None,{n:1+h}))-v0)/h for n,h in ST.items()}; print('\nwhat each moves, in gates per its step: feet x9, seconds x9, sides\' mean'); [print('  %-14s %+.2f'%(n,ST[n]),T(j*ST[n],'%+5.2f')) for n,j in J.items()]
    cost=lambda r:(r**2).sum()
    for free in (['BALL.lift','BALL.drag'],list(ST)):
        x=np.zeros(len(free)); r=v0; M=np.c_[tuple(J[n] for n in free)]; lim=np.array([.12,.05,.4,.4])[:len(free)] if len(free)>2 else np.array([.12,.05])
        for it in range(4):
            s=np.linalg.lstsq(np.r_[M,np.diag(.25/lim)],np.r_[-r,-x*.25/lim],rcond=None)[0]; s=np.clip(s,-lim/2,lim/2); o=fl(None,{n:1+a for n,a in zip(free,x+s)}); q=v(o)
            if cost(q)<cost(r)-.01: x,r,ob=x+s,q,o
            else: break
        C['+'.join(free)]={n:round(float(1+a),5) for n,a in zip(free,x)}; print('\n==',C['+'.join(free)],'rms in gates %.2f, worst %.2f (today %.2f, %.2f)'%(np.sqrt((r**2).mean()),abs(r).max(),np.sqrt((v0**2).mean()),abs(v0).max())); gates('odd games',o=ob,odd=True); gates('all games',o=ob); speed('it',ob)
    json.dump(C,open(O7+'level2.json','w'))
