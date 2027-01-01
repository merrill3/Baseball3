# 7b2y3b (730): MLB's side of errors on hits, the numbers 729's tables don't hold: the chances by cell, and who moves and how far. Counts only.
#   python3 -I -W ignore shares.py > out/shares.txt      (needs /root/w/m729.pkl's makings: ../r24-07b2y3a/HANDOFF.md)
import sys,os; H0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H0+'/../r24-07b2y3a')
from lib729 import *
M=mlb(); M=M[~M.bunt].copy(); HB={'single':1,'double':2,'triple':3}; M['hb']=M.events.map(HB); H=M[M.hit&M.hb.notna()&M.pos.notna()].copy(); H['hb']=H.hb.astype(int); H['occ']=H.occ.astype(int)
x=H.what.eq('hit'); of=H.pos.ge(7)
K={'misplay':x&of&H.by.ge(7)&H.E.eq('F'),'throw':x&of&H.by.ge(7)&H.E.eq('T'),'infield':x&H.pos.le(6)&H.ball.eq('ground')&H.E.eq('T')&H.by.eq(H.pos)}
print('balls in play a game MLB %.2f'%(len(M)/M.game_pk.nunique())); q=H[of]
print('1. outfield misplays of 1,000 hits: nobody on, somebody on')
for h in (1,2,3): print('  hit',h,*[rate(q[c],K['misplay'][q.index][c]) for c in (q.hb.eq(h)&q.occ.eq(0),q.hb.eq(h)&q.occ.gt(0))],sep=' | ')
print('2. outfield throws of 1,000 hits, somebody on: by outs')
for h in (1,2,3): print('  hit',h,*[rate(q[c],K['throw'][q.index][c]) for c in [q.hb.eq(h)&q.occ.gt(0)&q.o.eq(o) for o in (0,1,2)]],sep=' | ')
g=H[H.pos.le(6)&H.ball.eq('ground')]; k=K['infield'][g.index]; n=np.array([[((g.pos==p)&((g.occ>0)==s)).sum() for s in (0,1)] for p in range(1,7)],float); e=np.array([[(k&(g.pos==p)&((g.occ>0)==s)).sum() for s in (0,1)] for p in range(1,7)],float)
print('3. infield: own throw gets away / ground-ball hits he had, nobody and somebody on'); a=e.sum(1)/n.sum(1); f=np.ones(2)
for _ in range(200): a=e.sum(1)/(n*f).sum(1); f=e.sum(0)/(n*a[:,None]).sum(0); f/=f[0]
a_=a
for i in range(6): print('  %-2s errors %s of %s; cells %s; chance with nobody on %.5f'%(POS[i],e[i].astype(int),n[i].astype(int),(1000*e[i]/n[i]).round(1),a[i]))
print('  x with somebody on %.4f; both margins held: by man %s, by on %s'%(f[1],(1000*(n*f*a[:,None]).sum(1)/n.sum(1)).round(1),(1000*(n*f*a[:,None]).sum(0)/n.sum(0)).round(1)))
print('4. the batter, bases past the hit, of 100 (0 1 2 3); nobody on, somebody on')
H['m']=(H.bt-H.hb); 
for c,z in K.items():
    for s,w in (('nobody',H.occ.eq(0)),('somebody',H.occ.gt(0))):
        d=H[z&w]; print('  %-8s %-8s n %3d  %s  under 0 or out: %d'%(c,s,len(d),[round(100*float(d.m.eq(i).mean()),1) for i in (0,1,2,3)],(d.m<0).sum()))
    d=H[z&H.occ.gt(0)]; print('     by hit',{h:(len(y),[round(100*float(y.m.eq(i).mean()),1) for i in range(4)]) for h,y in d.groupby('hb')})
# 5. a runner: where he ends on error plays against where men end on the same hit, bases and outs with no error; the two matched in order (the least movement that turns one into the other)
base=H[~x].copy(); key=['pp','hb','occ','o']; H['pp']=of; base['pp']=of[base.index]
B={}
for i in (1,2,3):
    b=base[(base.occ&(1<<(i-1)))>0]; b=b[b['r%d'%i].fillna(i)>0]; t=b['r%d'%i].fillna(i).astype(int); B[i]=pd.crosstab([b[c] for c in key],t,normalize='index').reindex(columns=[1,2,3,4],fill_value=0)
print('5. a runner who would end at second or third: bases more, of 100 (0 1 2), by what the batter took past the hit')
T={}
for c,z in K.items():
    for mm in (0,1,2):
        J=np.zeros((5,5))
        for i in (1,2,3):
            d=H[z&((H.occ&(1<<(i-1)))>0)&(H.m.clip(upper=2)==mm)]; d=d[d['r%d'%i].fillna(i)>0]
            for (pp,h,two),y in d.groupby(['pp','hb',d.o.eq(2)]):
                E=B[i].reindex(pd.MultiIndex.from_frame(y[key])).values.sum(0).tolist(); O=[(y['r%d'%i].fillna(i)==j).sum() for j in (1,2,3,4)]; u=v=0
                while u<4 and v<4:
                    t=min(E[u],O[v]); J[u+1,v+1]+=t; E[u]-=t; O[v]-=t
                    if E[u]<=1e-9: u+=1
                    elif O[v]<=1e-9: v+=1
        T[c,mm]=J
    for mm in (0,1,2):
        J=T[c,mm]; s='  %-8s batter +%d '%(c,mm)
        for e0 in (2,3):
            r=J[e0]; n=r.sum(); s+=' | would end at %d: n %.0f %s'%(e0,n,[round(100*float(r[min(e0,4):][j]/n),1) if n and e0+j<=4 else '-' for j in range(3)]+['back %.1f'%(100*r[:e0].sum()/n if n else 0)])
        print(s,'| at 1: n %.1f'%J[1].sum(),'| going home anyway %.0f'%J[4].sum())
# 6. a batter who stays where the hit put him: only if a runner could still move. How often one could, from men's ends on the same hits with no error
base['able']=sum((((base.occ&(1<<(i-1)))>0)&base['r%d'%i].fillna(i).between(1,3)).astype(int) for i in (1,2,3))>0; Q=base.groupby(key).able.mean()
print('6. somebody on, the batter of 100 (0 1 2 3) when a runner could still move (share of such plays from hits with no error); and when none could, nobody-on\'s shares')
for c,z in K.items():
    for hs in (((1,),(2,)) if c!='infield' else ((1,2),)):
        d=H[z&(H.occ>0)&H.hb.isin(hs)&(H.m>=0)]; q=Q.reindex(pd.MultiIndex.from_frame(d[key])).mean(); n0=(d.m==0).mean(); r=[(d.m==i).mean()/(1-n0) for i in (1,2,3)]; a=n0/q
        print('  %-8s hit %s n %d, could move %.3f, stays %.3f (%.3f of all); past it, of those who go: %s'%(c,hs,len(d),q,a,n0,[round(float(v),4) for v in r]))
    d=H[z&(H.occ==0)&(H.m>=1)]; print('  %-8s nobody on n %d: %s'%(c,len(d),[round(float((d.m==i).mean()),4) for i in (1,2,3)]))
# 7. the arm: joined plus ERR.onHit, every number above with its digits. Nothing typed by hand, nothing from our seasons.
import json
R4=lambda v:[round(float(t),4) for t in v]; R5=lambda v:round(float(v),5); Y={'miss':[],'toss':[],'inf':{},'on':round(float(f[1]),4),'bat':{},'run':{}}; W={'misplay':'miss','throw':'toss','infield':'inf'}
for h in (1,2,3):
    c=H[of&H.hb.eq(h)]; Y['miss'].append([R5(K['misplay'][c.index][c.occ.eq(0)].mean()),R5(K['misplay'][c.index][c.occ.gt(0)].mean())]); Y['toss'].append([R5(K['throw'][c.index][c.occ.gt(0)&c.o.eq(o)].mean()) for o in (0,1,2)])
for i in range(6): Y['inf'][POS[i]]=R5(a_[i])
for c,z in K.items():
    w=W[c]; d=H[z&(H.occ==0)&(H.m>=1)]; row=[]
    for hs in ((1,),(2,)):
        e1=H[z&(H.occ>0)&(H.m>=0)&(H.hb.isin(hs) if c!='infield' else True)]; qq=Q.reindex(pd.MultiIndex.from_frame(e1[key])).mean(); n0=(e1.m==0).mean(); row.append(R4([n0/qq]+[(e1.m==i).mean()/(1-n0) for i in (1,2,3)]))
    Y['bat'][w]={'none':R4([(d.m==i).mean() for i in (1,2,3)]),'some':row}
    Y['run'][w]=[[R4(T[c,mm][2][2:5]/T[c,mm][2][2:5].sum()),R4(T[c,mm][3][3:5]/T[c,mm][3][3:5].sum())] for mm in (0,1)]
arm=json.load(open(H0+'/../r24-07b2pt1/arms/joined.json')); arm['ERR.onHit']=Y; json.dump(arm,open(H0+'/arms/y1.json','w')); print('7. ERR.onHit =',json.dumps(Y))
