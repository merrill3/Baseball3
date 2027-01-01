# 7b2f54, part 2 (and 1c, 1e): the marks by 1b's rule, feet, outs by mark, first base's depth, near second, third's long throws: MLB and each arm.   python3 -I -W ignore part2.py ARM ..
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib54 import *
ar=sys.argv[1:] or ARMS; R=getR(); m=prep(M(),1); J=pd.read_pickle(W+'j52.pkl').rename(columns={'game_pk':'gp','at_bat_number':'ab'})
S=[('MLB',m,m.w.values)]+[(a,d,np.ones(len(d))) for a in ar for d in [prep(O(a),0)]]
for i,(nm,d,w) in enumerate(S):
    if i: d['tx'],d['ty']=d.qx,d.qz; d['feet']=np.hypot(d.rx-d.ax,d.rz-d.az)
    d['k_']=(d.trk&d.man.between(3,6)).values&(w>0); d['mk']=9; k=d.k_.values; x=d[k]; d.loc[d.k_,'mk']=rule(x.sx,x.sy,x.tx,x.ty,R); d['sqf']=np.hypot(d.tx-d.sx,d.ty-d.sy); d['in_']=np.nan; d.loc[d.k_,'in_']=geo(x.sx,x.sy,x.tx,x.ty)[1]
F=open(OUT+'part2.txt','w'); G=open(OUT+'named2.txt','w')
def both(*a): print(*a); print(*a,file=G)
def row(t,q,b,show=True,c=False):
    r=[share(d,w,np.asarray(q(d)),np.asarray(b(d))&(w>0)) for _,d,w in S]; z=lambda x:(x[0]-r[0][0])/np.hypot(x[1],r[0][1]); s='%-34s MLB %.1f (%s) e%.1f | '%(t,r[0][0],' '.join('%.0f'%x for x in r[0][2]),r[0][1])+' | '.join('%s %.1f e%.1f %+.1f'%(S[i][0],r[i][0],r[i][1],z(r[i])) for i in range(1,len(r))); print(s,file=F)
    if show: both(s)
SS=[('all',None),('nobody',0),('first<2',1)]
def sel(p,a,b,s): return lambda d:(d.k_&(d.man==p)&(d.ev>=a)&(d.ev<b)&((d.st==s) if s is not None else True)).values
def pq(x,w): return ' '.join('%.0f'%v for v in wq(x,w,(10,25,50,75,90)))
both('== in front of 100 had, by the rule on both sides; last number of each: errors off')
for sn,s in SS:
    for p,n in FOUR:
        for t,a,b in SP+[('all',0,200)]: row('front %s %s %s'%(n,t,sn),lambda d:d.mk==0,sel(p,a,b,s),s is None)
print('== feet in (+ toward home; squares), feet to the ball on the squares, ours true feet: 10 25 50 75 90',file=F); both('== feet, 50th: squares, all balls had | when in front | feet in (+), 50th')
for sn,s in SS:
    for p,n in FOUR:
        for t,a,b in SP:
            o=[]
            for nm,d,w in S:
                k=sel(p,a,b,s)(d); f=k&(d.mk==0).values; v=lambda c,q:wq(d[c].values[q],w[q],(50,))[0]; o.append('%s %.0f %.0f %.0f'%(nm,v('sqf',k),v('sqf',f),v('in_',k)))
                print('%s %s %s %s: all %s | front %s | in %s%s'%(nm,n,t,sn,pq(d.sqf.values[k],w[k]),pq(d.sqf.values[f],w[f]),pq(d.in_.values[k],w[k]),'' if nm=='MLB' else ' | true all %s, front %s'%(pq(d.feet.values[k],w[k]),pq(d.feet.values[f],w[f]))),file=F)
            if s is None: both('%-6s %-5s '%(n,t)+' | '.join(o))
both('== 1c. outs of 100 had, by mark (rule)')
for p,n in FOUR:
    for t,a,b in SP:
        for w_,c in (('front',0),('side',1)): row('outs %s %s %s'%(n,t,w_),lambda d:~d.hit.astype(bool)&~d.err.astype(bool),lambda d:sel(p,a,b,None)(d)&(d.mk==c).values,p==5)
both('== 1e. first base: pick-up feet from home 10 25 50 75 90 (50th by year or season); MLB tracked, then written')
for sn,s in SS:
    o=[]
    for nm,d,w in S:
        k=sel(3,0,200,s)(d); r=(np.hypot(d.tx,d.ty) if nm=='MLB' else np.hypot(d.rx,d.rz)).values; o.append('%s %s (%s)'%(nm,pq(r[k],w[k]),' '.join('%.0f'%wq(r[k&(d.y.values==y)],w[k&(d.y.values==y)],(50,))[0] for y in sorted(d.y.unique()))))
        if nm=='MLB': z=(d.man==3).values&((d.st==s).values if s is not None else True); o.append('written %s'%pq(np.hypot(d.x,d.z).values[z],np.ones(z.sum())))
    both(sn,' | '.join(o))
both('== all four, 50th pick-up feet (MLB tracked): '+' | '.join('%s %s'%(nm,' '.join('%s %.0f'%(n,wq((np.hypot(d.tx,d.ty) if nm=='MLB' else np.hypot(d.rx,d.rz)).values[k],w[k],(50,))[0]) for p,n in FOUR for k in [sel(p,0,200,None)(d)])) for nm,d,w in S))
both('== named'); row('under 15 ft of second, first only',lambda d:d.d2<15,lambda d:d.man.isin([4,6])&(d.st==1)); row('third, 135 ft up, all',lambda d:d.d1>=135,lambda d:d.man==5); row('third, 135 ft up, nobody',lambda d:d.d1>=135,lambda d:(d.man==5)&(d.st==0))
for p,n in MEN: row('had by %s, of 100 low balls'%n,lambda d:d.man==p,lambda d:np.ones(len(d),bool))
row('hits of 100 low balls',lambda d:d.hit.astype(bool),lambda d:np.ones(len(d),bool)); row('hits had by the four, of 100 low',lambda d:d.hit.astype(bool)&d.man.between(3,6),lambda d:np.ones(len(d),bool))
