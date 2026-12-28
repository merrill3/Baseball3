# 7b2r5p step 2: first to third in the air under two out: he asks less, starts sooner, or both.   python3 -W ignore jump.py > out/jump.txt
from reader import *
if __name__=='__main__':
    bt=pickle.load(open('/root/w9/bat.pkl','rb')); X=frames(); X['hb10']=played('hb10','/root/w/r88'); B=10; GB=(.14,.35); K=[];J=[]
    A=lambda d:d[(d.la>=10)&(d.outs<2)]
    P={'MLB 24-25':(X['MLB 24-25'],bt['MLB 24-25','10 up']),'MLB 24-25, game\'s batter':(X['MLB 24-25'],GB),'MLB 2026':(X['MLB 2026'],bt['MLB 2026','10 up']),'MLB 2026, game\'s batter':(X['MLB 2026'],GB),'ours, hb10':(X['hb10'],GB)}
    ob={w:D3(A(d),b) for w,(d,b) in P.items()}; cl={w+', clearly drops':D3(A(d)[A(d).ph<.2],b) for w,(d,b) in P.items() if 'batter' not in w}; ob.update(cl)
    H={'nothing':None,'ask':dict(F_,d=0.),'start':dict(F_,a=0.),'both':F_}
    for w,x in ob.items():
        for h,hold in H.items():
            if hold: K+=[(w,h,z) for z in [None]+list(range(B))]; J+=[(x,hold,.2,z,S0) for z in [None]+list(range(B))]
    with Pool(4) as p: R=dict(zip(K,p.map(boot,J,3)))
    e=lambda w,h,k:np.std([R[w,h,z][0][k] for z in range(B)],ddof=1)
    for w,x in ob.items():
        t=x.t.sum(); o=100*x.o.sum()/t; print('%s [%d] tries %.1f, outs %.1f (%.1f)'%(w,x.n,100*x.t.mean(),o,(o*(100-o)/t)**.5)); z=x.lls(0.,.75,.34,.23,0.).sum(); best=R[w,'both',None][1]
        for h in H:
            q=dict(F_,d=0.,a=0.) if h=='nothing' else R[w,h,None][0]; l=z if h=='nothing' else R[w,h,None][1]; r_=x.rate(q['d'],.75,.34,.23,q['a']); print('   %-8s sooner %+.3f %s asks %+.3f %s | %.1f points under both | tries %.1f outs %.1f'%(h,q['d'],'(%.3f)'%e(w,h,'d') if h in('start','both') else '       ',q['a'],'(%.3f)'%e(w,h,'a') if h in('ask','both') else '       ',best-l,*r_))
    s=R['MLB 24-25','start',None][0]['d']-R['ours, hb10','start',None][0]['d']; e_=np.hypot(e('MLB 24-25','start','d'),e('ours, hb10','start','d')); print('SIZE, start alone, MLB 24-25 less ours: %+.3f (%.3f); 2026 less ours: %+.3f'%(s,e_,R['MLB 2026','start',None][0]['d']-R['ours, hb10','start',None][0]['d']))
    x=ob['MLB 2026']; d=R['MLB 24-25','start',None][0]['d']; print('2026 with 24-25\'s start: %.1f points under its own best start; tries %.1f outs %.1f'%(R['MLB 2026','start',None][1]-x.lls(d,.75,.34,.23,0.).sum(),*x.rate(d,.75,.34,.23,0.)))
