import sys,numpy as np; sys.path.insert(0,__file__.rsplit('/',1)[0]); from lib import *
m=load(); S=Rows(m); P=packet(); t=S.t
print('touched balls in the steps (packet 642173):',len(t['gm']),'| for F (packet 684579):',len(S.a['gm']),'| side cuts %.2f %.2f, height cuts'%tuple(S.cut[1]),*('%.2f'%v for v in S.cut[0]),'(packet -0.28 0.20; 1.81 2.14 2.41 2.68 3.00)')
J=((S.gy==2026)|(S.go==1)).astype(float); A=np.ones(S.ng); print('games judged',int(J.sum()),'all',S.ng)
pk=lambda g,nm,col:np.array([P[(g,nm%('%+d'%s))][col] for s in ST])
NM=dict(fair=('A','fair, %s'),foul25=('A','foul 25 up, %s'),turnSD=('B','turn SD, %s'),ev50=('D','speed 50th, %s'),ev90=('D','speed 90th, %s'))
f=lambda a,fm='%6.2f':' '.join(fm%v for v in a)
for nm,mg,col in (('ALL THREE YEARS',A,'all'),('JUDGED',J,'judged')):
    print('\n=====',nm,'(steps -8 .. +8); mine = cells empty at a step dropped, the rest reweighted to the one mix')
    V=dict(plain=S.rows(mg,detail=True),min5=S.rows(mg,minn=5),common1=S.rows(mg,common=True,detail=True),common3=S.rows(mg,minn=3,common=True),ownbase=S.rows(mg,own_base=True))
    for k,(g,n) in NM.items():
        p=pk(g,n,col); e=pk(g,n,'err'); print(' %-7s packet   '%k,f(p)); print('         its error',f(e))
        for v,R in V.items():
            if v=='ownbase' and k in ('fair','foul25'): continue
            print('   mine %-9s'%v,f(R[k]),'| in packet errors',f((R[k]-p)/e,'%+5.1f'))
    R=V['plain']; print(' under my plain hold: balls',f(R['balls'],'%6.0f'),'| of the mix kept',f(R['cover'],'%5.1f'),'| effective balls',f(R['effn'],'%6.0f'))
    for c in ('z','ins','dep','two'): print('   held mean %-4s'%c,f(R['held_'+c],'%6.3f'),'| as played',f(R['played_'+c],'%6.3f'))
    print('   held kinds: fast',f(100*R['held_kind0'],'%5.1f'),'| breaking',f(100*R['held_kind1'],'%5.1f'),'| off',f(100*R['held_kind2'],'%5.1f'))
    R=V['common1']; print(' cells present at all nine steps: of the mix kept',f(R['cover'],'%5.1f'),'| effective balls',f(R['effn'],'%6.0f'))
    for c in ('z','ins','dep','two'): print('   held mean %-4s'%c,f(R['held_'+c],'%6.3f'))
    E=S.rowsE(mg); pe=np.array([P[('E','fair 95 up a game, '+n)][col] for n in ('25 to 32','32 to 40','40 to 50','50 up')]); ee=np.array([P[('E','fair 95 up a game, '+n)]['err'] for n in ('25 to 32','32 to 40','40 to 50','50 up')])
    print(' E fair 95 up a game: mine',f(E,'%.3f'),'| packet',f(pe,'%.3f'),'| its error',f(ee,'%.3f'),'| in errors',f((E-pe)/ee,'%+.1f'))
    F=S.rowsF(mg); nmF=('d in cells, SD','mph an inch, all','mph an inch, inside','mph an inch, fast 93 up'); pf=np.array([P[('F',n)][col] for n in nmF]); ef=np.array([P[('F',n)]['err'] for n in nmF]); mine=F[[0,2,3,4]]
    print(' F: SD of d in cells, mph an inch all, inside, fast 93 up: mine',f(mine,'%.4f'),'(SD with no reweighting %.4f)'%F[1],'| packet',f(pf,'%.3f'),'| its error',f(ef,'%.4f'),'| in errors',f((mine-pf)/np.maximum(ef,1e-9),'%+.1f'))
np.save(H+'/cut.npy',np.concatenate(S.cut))
