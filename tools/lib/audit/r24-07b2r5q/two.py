# 7b2r5q part 3: MLB's runner on first on the ground under two out, and with two out: start and ask.   python3 -W ignore two.py > out/two.txt
import sys; sys.path[:0]=['../r24-07b2r5p']; from reader import *
A='104,105,106,107,112,113,114,115'; Z='120,121,122,123,124,125,126,127'
if __name__=='__main__':
    bt=pickle.load(open('/root/w9/bat.pkl','rb')); X=frames(); G_=(.14,.35); B=10
    P={'MLB 24-25':(X['MLB 24-25'],bt['MLB 24-25','all']),'24-25, game\'s batter':(X['MLB 24-25'],G_),'MLB 2026':(X['MLB 2026'],bt['MLB 2026','all']),'ours A':(played('hb10','/root/w/r88',A),G_),'ours B':(played('hb10','/root/w/r620',Z),G_)}
    J=[];K=[];ob={}
    for n,c in (G[7],G[8]):
        for w,(d,b) in P.items():
            x=ob[n,w]=D3(d[c(d)],b)
            for h,hold in (('ask',dict(F_,d=0.)),('start',dict(F_,a=0.)),('both',F_)): K+=[(n,w,h,z) for z in [None]+list(range(B))]; J+=[(x,hold,.2,z,S0) for z in [None]+list(range(B))]
    with Pool(4) as p: R=dict(zip(K,p.map(boot,J,3)))
    pickle.dump(R,open('/root/w9/two622.pkl','wb')); e=lambda n,w,h,q:np.std([R[n,w,h,z][0][q] for z in range(B)],ddof=1)
    for n in (G[7][0],G[8][0]):
        print(n)
        for w in P:
            x=ob[n,w]; t=x.t.sum(); o=100*x.o.sum()/t; best=R[n,w,'both',None][1]; print('  %s [%d] tries %.1f outs %.1f (%.1f); nothing: %.1f points under'%(w,x.n,100*x.t.mean(),o,(o*(100-o)/t)**.5,best-x.lls(0.,.75,.34,.23,0.).sum()))
            for h in ('ask','start','both'): q,l=R[n,w,h,None]; r_=x.rate(q['d'],.75,.34,.23,q['a']); print('     %-5s sooner %+.3f (%.3f) asks %+.3f (%.3f) | %.1f under | tries %.1f outs %.1f'%(h,q['d'],e(n,w,h,'d'),q['a'],e(n,w,h,'a'),best-l,*r_))
        for y in ('MLB 24-25','24-25, game\'s batter','MLB 2026'):
            for h in ('both','ask','start'): f=lambda q:(R[n,y,h,None][0][q]-(R[n,'ours A',h,None][0][q]+R[n,'ours B',h,None][0][q])/2,np.hypot(e(n,y,h,q),(e(n,'ours A',h,q)**2+e(n,'ours B',h,q)**2)**.5/2)); print('  SIZE %-22s %-5s: sooner %+.3f (%.3f), asks %+.3f (%.3f)'%(y,h,*f('d'),*f('a')))
        x=ob[n,'MLB 2026']; q=R[n,'MLB 24-25','both',None][0]; print('  2026 with 24-25\'s both: %.1f points under its own best; tries %.1f outs %.1f'%(R[n,'MLB 2026','both',None][1]-x.lls(q['d'],.75,.34,.23,q['a']).sum(),*x.rate(q['d'],.75,.34,.23,q['a'])))
