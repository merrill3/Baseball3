# 7b2f56: pick-up depth by man, hits of 100 had by man and band, double plays by band and where the gap falls.   python3 -I -W ignore part1.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib56 import *; sys.path.insert(0,AUD+'/r24-07b2f54'); from lib54 import *; OUT=None; ARM=['t16f','k75','P','Q','R','Pn']
p=Out('part1.txt'); O=wrap(O); m=prep(M(),1); S=[('MLB',m,m.w.values)]+[(a,d,np.ones(len(d))) for a in ARM for d in [prep(O(a),0)]]
p('pick-up, feet from home (squares, as MLB), 10 25 50 75 90; low balls had, caught ones out'); 
for q,n in FOUR:
    for s in (None,0,1):
        o=[]
        for nm,d,w in S[:-1]: k=(d.trk&(d.man==q)).values&(w>0)&((d.st==s).values if s is not None else True); r=(np.hypot(d.tx,d.ty) if nm=='MLB' else np.hypot(d.qx,d.qz)).values; o.append(nm+' '+' '.join('%.0f'%x for x in wq(r[k],w[k],(10,25,50,75,90))))
        t='%s %s: '%(n,['all','nobody','first<2'][0 if s is None else s+1])+' | '.join(o); p(t) if s is None else print(t,file=p.f)
p('hits of 100 had (MLB, error | each: value, errors off)')
def row(t,x,b):
    r=[share(d,w,np.asarray(x(d)).astype(bool),np.asarray(b(d))&(w>0)) for _,d,w in S]; p('%-16s MLB %.1f e%.1f | '%(t,r[0][0],r[0][1])+' | '.join('%s %.1f %+.1f'%(S[i][0],r[i][0],(r[i][0]-r[0][0])/np.hypot(r[i][1],r[0][1])) for i in range(1,len(r))))
for q,n in FOUR+[(0,'four')]:
    for t,a,b in SP+[('all',0,200)]: row('%s %s'%(n,t),lambda d:d.hit,lambda d:d.trk&((d.man==q) if q else d.man.between(3,6))&(d.ev>=a)&(d.ev<b))
# double plays on 717's frame: first only, under two outs, the four
sys.path.insert(0,AUD+'/r24-07b2f50'); from lib50 import O48,M48; B={a:(M48() if a=='MLB' else O48(a)) for a in ['MLB','t16f','k50','k75','k150','P','Q','R','Pn','t16fn']}
def dp(d,lo=0,hi=999,x='turn'): k=d.fd&d.end.between(3,6)&(d.ev>=lo)&(d.ev<hi); return k.sum(),d[x][k].sum(),[d[x][k&(d.y==y)].mean() for y in sorted(d.y.unique())]
p('double plays of 100 chances (first only, under two outs, the four): value (error) ; share of chances in the band ; double plays there, of 100 chances in all')
for t,a,b in SP+[('all',0,999)]:
    o=[]
    for k,d in B.items(): n,c,v=dp(d,a,b); N=dp(d)[0]; r=c/n; o.append('%s %.1f (%.1f) ; %.1f ; %.1f'%(k,100*r,100*max((r*(1-r)/n)**.5,np.std(v,ddof=1)/len(v)**.5),100*n/N,100*c/N))
    p('%-6s'%t,' | '.join(o))
p('gone for second of 100 chances by band: '+' | '.join('%s %s'%(k,' '.join('%.1f'%(100*x[1]/x[0]) for t,a,b in SP for x in [dp(d,a,b,'gone')])) for k,d in B.items()))
p('double plays by man and band: ')
for q,n in FOUR: p('  %-6s'%n,' | '.join('%s %s'%(k,' '.join('%.0f'%(100*d.turn[z].mean()) for t,a,b in SP for z in [d.fd&(d.end==q)&(d.ev>=a)&(d.ev<b)])) for k,d in B.items() if k[-1]!='n'))
