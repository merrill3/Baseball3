# 3(d): my own resampling of whole games inside each year, 200 draws, JUDGED games; errors of every by-step row under my plain hold and under my writing of the borrowing rule
import sys,numpy as np; sys.path.insert(0,__file__.rsplit('/',1)[0]); from lib2 import *
m=load(); S=Rows(m); Hh=Holder(S); P=packet(); J=((S.gy==2026)|(S.go==1)); r=np.random.default_rng(20270102); KS=('fair','foul25','turnSD','ev50','ev90')
B=[[],[]]; EF=[]
for i in range(200):
    mg=np.zeros(S.ng)
    for y in YS: g=np.flatnonzero(J&(S.gy==y)); mg+=np.bincount(r.choice(g,len(g)),minlength=S.ng)
    a,b=Hh.both(mg); B[0].append(np.concatenate([a[k] for k in KS])); B[1].append(np.concatenate([b[k] for k in KS])); EF.append(np.concatenate([S.rowsE(mg),S.rowsF(mg)]))
B=np.array(B); np.save(H+'/boot.npy',B); np.save(H+'/bootEF.npy',np.array(EF)); sd=B.std(1,ddof=1)
pb=np.load('/root/w/b757-judged.npy'); ps=pb.std(0,ddof=1)   # the architect's replay of the packet's draws (400)
idx=dict(fair=0,foul25=9,turnSD=36,ev50=80,ev90=98); f=lambda a,fm='%5.2f':' '.join(fm%v for v in a)
NMp=dict(fair=('A','fair, %s'),foul25=('A','foul 25 up, %s'),turnSD=('B','turn SD, %s'),ev50=('D','speed 50th, %s'),ev90=('D','speed 90th, %s'))
for n,k in enumerate(KS):
    print(k); print('   sampling error, my draws, my plain hold     ',f(sd[0][n*9:n*9+9])); print('   sampling error, my draws, the borrowing rule',f(sd[1][n*9:n*9+9])); print('   sampling error, packet draws (replay, 400)   ',f(ps[idx[k]:idx[k]+9]))
    print('   the packet\'s printed error (s or y)          ',' '.join('%5.2f%s'%(P[(NMp[k][0],NMp[k][1]%('%+d'%s))]['err'],P[(NMp[k][0],NMp[k][1]%('%+d'%s))]['flag']) for s in ST))
e=np.array(EF).std(0,ddof=1); print('E hard balls a game, my sampling error',f(e[:4],'%.3f'),'| packet draws',f(ps[107:111],'%.3f')); print('F SD of d, mph an inch (all, inside, fast): mine',f(e[[4,6,7,8]],'%.4f'),'| packet draws',f(ps[[120,124,125,126]],'%.4f'))
se=lambda v:v/np.sqrt(2*199)
print('the three rows asked: A fair +4: mine %.3f (borrowing rule %.3f), packet %.3f | D median 0: mine %.3f (%.3f), packet %.3f | B SD -4: mine %.3f (%.3f), packet %.3f'%(sd[0][6],sd[1][6],ps[6],sd[0][27+4],sd[1][27+4],ps[84],sd[0][18+2],sd[1][18+2],ps[38]))
print('an error from 200 draws is itself known to about 5 of 100 of its size; from 400, 3.5 of 100')
