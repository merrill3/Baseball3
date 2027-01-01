# 7b2f54: runs a team a game, each arm and its null copy (the recorders' .b files, as other50.py); then in front by feet to the side, the rule on both sides.   python3 -I -W ignore runs54.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib54 import *
F=open(OUT+'runs.txt','w')
def both(*a): print(*a); print(*a,file=F)
for a in ('off','t16f','k50','k75','k150'):
    o=[]
    for z in (a,a+'n'): r=[v[2]/v[0]/2 for s in (631,632,633,634) for v in [[float(x) for x in open(W+'s31/%s-%d.f32.b'%(z,s)).read().split()]]]; o.append('%.3f (%s)'%(np.mean(r),' '.join('%.2f'%v for v in r)))
    both(a,o[0],'null',o[1])
R=getR(); m=prep(M(),1); S=[('MLB',m,m.w.values)]+[(a,d,np.ones(len(d))) for a in ARMS for d in [prep(O(a),0)]]; both('in front of 100 by feet to the side (squares) 0-8, 8-20, 20 up; then feet in, 10th 25th 50th')
for p in (5,0):
    for t,a,b in SP:
        o=[]
        for nm,d,w in S:
            x=('tx','ty') if nm=='MLB' else ('qx','qz'); k=((d.man==p) if p else d.man.between(3,6)).values&d.trk.values&((d.ev>=a)&(d.ev<b)).values&(w>0); y=d[k]; v=w[k]; f=rule(y.sx,y.sy,y[x[0]],y[x[1]],R)==0; _,i,c,_=geo(y.sx,y.sy,y[x[0]],y[x[1]]); c=np.abs(c); o.append('%s %s; %s'%(nm,' '.join('%.0f'%(100*np.average(f[q],weights=v[q])) for l,h in ((0,8),(8,20),(20,999)) for q in [(c>=l)&(c<h)]),' '.join('%.0f'%z for z in wq(i,v,(10,25,50)))))
        both('third' if p else 'four',t,' | '.join(o))
