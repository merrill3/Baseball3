# 7b2f (543): what a season should read: the base's seasons moved by what MLB's balls show between the arms (r less i).   python3 -W ignore told.py "SEEDS"
from lib43 import *
m=real(); d=season('i',sys.argv[1].split()); a,b=toss('i'),toss(sys.argv[2] if len(sys.argv)>2 else 'r')
for R in (True,False):
    M,k=by(S(m,R)); s=by(S(d,R))[0]; e=by(S(b,R))[0]-by(S(a,R))[0]; g=s-M; t=g+e; ok=k>=300; x=1000*(S(b,R).thru.mean()-S(a,R).thru.mean()); print('RL'[not R],'base season less MLB',s4(g,'%+4.0f'),'| told',s4(t,'%+4.0f'),'| past 8: base %d, told %d'%((g[ok].abs()>8).sum(),(t[ok].abs()>8).sum()),'| of 1,000 base %.0f, told %.0f, MLB %.0f'%(1000*S(d,R).thru.mean(),1000*S(d,R).thru.mean()+x,1000*S(m,R).thru.mean()))
f=lambda q:np.array(who(q)); print('outs by P 1B 2B 3B SS: MLB',s4(who(m)),'base',s4(who(d)),'told',s4(f(d)+f(b)-f(a)))
f=lambda q:np.array(hits(q)); print('hits by launch: MLB',s4(hits(m),'%5.1f'),'base',s4(hits(d),'%5.1f'),'told',s4(f(d)+f(b)-f(a),'%5.1f'),'| all',round(100*(d.hit.mean()+b.hit.mean()-a.hit.mean()),1))
I=lambda q:1000*((q.hit>0)&~q.thru).mean(); print('infield hits: MLB %.0f base %.0f told %.0f'%(I(m),I(d),I(d)+I(b)-I(a)))
B=[-25,-10,-3,0,2,4,6,8,10]; f=lambda q:q.groupby(pd.cut(q.la,B,labels=False)).hit.mean().values*100; print('hits by launch on sum7.py\'s bins, r less i:',s4(f(b)-f(a),'%+5.1f'),'| base judged in 542 10.2 19.3 32.3 35.6 39.2 44.1 53.1 73.6 | told',s4(np.array([10.2,19.3,32.3,35.6,39.2,44.1,53.1,73.6])+f(b)-f(a),'%5.1f'))
