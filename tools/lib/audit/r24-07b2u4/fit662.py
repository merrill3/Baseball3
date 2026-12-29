# 7b2u4 part 2: one round of the fit. Reads the rounds played and writes arms/l(ROUND+1).json, r(ROUND+1).json.   python3 -W ignore fit662.py DIR ROUND SEED ..
#   Each lever's own answer from each round, then the mean over the pool. STEAL.luck: least squares on the three thirds of gain (slopes 70, 78, 79 points a second of luck: luck662.py); CPU.steal.habit^2 + MLB's habit^2 - ours^2; green + MLB's slope of log tries on ft/s between the outer speed thirds less ours; feet x .93 / our spread at release.
#   The tables: fit659.py's way (every multiplier x MLB's cell over ours, together, until they agree), third's score its own; a try of an earlier round counts for what the new levers and tables would make of it (new over old: tables, habit's z, green).
#   THE POOL, written before round 3 was read: rounds 3 on (1 and 2 looked for the luck by the gap between the outer thirds alone, which ran the level of outs to 31 of 100; round 3 starts at the least-squares luck, out/luck-r2.txt). Stop at a round with every fitted row within one error, or at round 6; then the arm is the levers and tables fitted on rounds 3 to 6 together.
import sys; from lib662 import *
def lev(r): return json.load(open('%s/arms/l%s.json'%(H,r)))
def mult(w,t,k): return np.array(w['outs'][k])[t.outs]*(np.array(w['score3'])[t.sc] if k else np.array(w['score'])[t.late,t.sc])*np.array(w['hand'][k])[t.left]
Sd=lambda l:(.07**2+(l/1.7)**2)**.5
def solve(new,O,LV,Z,M):      # new: levers with tables to start from (changed in place)
    for k,b in ((0,1),(1,2)):
        n0='second third'.split()[k]; C=[]
        for r in O:
            c=O[r]['C']; c=c[c.base==b][['y','who','v','outs','sc','late','left','tr']].copy(); l=LV[r]; c['w0']=0.; m=(c.tr==1).values; f=c[m]; z=np.array([Z.get((y,i),0.) for y,i in zip(f.y,f.who)]); c.loc[m,'w0']=np.exp((new['habit']-l['habit'])*z+(new['green']-l['green'])*(f.v-27.5))/mult(l['when'],f,k); C.append(c)
        c=pd.concat(C,ignore_index=True); f=c[c.tr==1].copy(); w=new['when']
        cell=[('outs',(k,i),'outs %d'%i,lambda d,i=i:d.outs==i) for i in range(3)]+([('score',(l,i),('7th on, ' if l else None,i),lambda d,i=i,l=l:(d.sc==i)&(d.late==l)) for l in (0,1) for i in range(7)] if k==0 else [('score3',(i,),'score '+SC[i],lambda d,i=i:d.sc==i) for i in range(7)])+[('hand',(k,i),('right-hander','left-hander')[i],lambda d,i=i:d.left==i) for i in range(2)]
        tg=[]
        for n,i,nm,g in cell:
            if isinstance(nm,tuple):     # score before the 7th isn't printed: worked out from all innings and the 7th on, by our chances' share of each
                a=M[n0,'score '+SC[nm[1]]][0]; q=M[n0,'7th on, '+SC[nm[1]]][0]; sh=((c.sc==nm[1])&(c.late==1)).sum()/(c.sc==nm[1]).sum(); t=q if nm[0] else (a-sh*q)/(1-sh)
            else: t=M[n0,nm][0]
            tg.append((n,i,t/100,g(c).sum(),np.flatnonzero(g(f))))
        o,sc,la,le,w0=[f[x].values for x in ('outs','sc','late','left','w0')]
        for _ in range(200):
            for n,i,q,ch,ix in tg:
                x=f.iloc[ix] if 0 else None; s=np.array(w['score3'])[sc[ix]] if k else np.array(w['score'])[la[ix],sc[ix]]
                p=(w0[ix]*np.array(w['outs'][k])[o[ix]]*s*np.array(w['hand'][k])[le[ix]]).sum()/ch
                if len(i)==1: w[n][i[0]]*=q/p
                else: w[n][i[0]][i[1]]*=q/p
        for n in ('outs','hand'):        # the level sits in the score: outs and hand average 1 over our chances
            v=np.array(w[n][k])[c.outs if n=='outs' else c.left].mean(); w[n][k]=[q/v for q in w[n][k]]
            if k: w['score3']=[q*v for q in w['score3']]
            else: w['score']=[[q*v for q in s] for s in w['score']]
    new['when']={a:([round(float(q),3) for q in t] if a=='score3' else [[round(float(q),3) for q in s] for s in t]) for a,t in new['when'].items()}
FITW=['gain third 1','gain third 2','gain third 3','habit','tries third 1','tries third 2','tries third 3']
def line(k,m,o,err=None): e=((err or m[1])**2+o[1]**2)**.5; z=(o[0]-m[0])/max(e,1e-9); return z,'  %-16s MLB %6.2f (%.2f) | ours %6.2f (%.2f) | %+5.1f %-3s | %.2f to %.2f'%(k,*m,o[0],o[1],z,'***' if abs(z)>3 else '**' if abs(z)>2 else '',min(o[2]),max(o[2]))
def zmap(D,rs,S): 
    Z={}
    for r in rs:
        for s in S:
            q=_z('%s/r%d-%d.z'%(D,r,s))
            if q is not None: Z.update({(s,i):v for i,v in zip(q.who,q.z)})
    return Z
from lib662 import _z
if __name__=='__main__':
    D=sys.argv[1]; R=int(sys.argv[2]); S=[int(x) for x in sys.argv[3:]]; M=mlbcells(); MW=mlbrows(); rs=list(range(3,R+1)) if R>2 else [R]; O={r:ours(D,'r%d'%r,S) for r in rs}; LV={r:lev(r) for r in rs}; Z=zmap(D,[2,R],S)
    c=cells(O[R]); print('==== ROUND %d as played, seeds %s; feet %.2f luck %.3f habit %.3f green %.3f. Fitted rows are inputs read back.'%(R,' '.join(map(str,S)),*[LV[R][k] for k in ('feet','luck','habit','green')])); z=show(M,c,CELLS+[('second','all'),('third','all'),('second','outs of 100 tries')])
    W={}
    for r in rs:
        f='%s/r%d.reader.json'%(D,r); W[r]=json.load(open(f)) if os.path.exists(f) else reader(O[r],LV[r]['feet']); json.dump({k:[float(v[0]),float(v[1]),[float(q) for q in v[2]]] for k,v in W[r].items()},open(f,'w'))
    zz={}
    for k in MW:
        if k in W[R]: zz[k],t=line(k,MW[k],W[R][k]); print(t+(' fitted' if k in FITW else ''))
    x=[(c['x21',k][0]-M['x21',k][0])/np.hypot(c['x21',k][1],M['x21',k][1]) for k in [(i,j) for i in range(3) for j in range(7)]]; print('  outs by score, second: past two errors %d of 21, past three %d'%(sum(abs(q)>2 for q in x),sum(abs(q)>3 for q in x)))
    F=[z[k] for k in CELLS]+[zz[k] for k in FITW]; print('  fitted rows past one error: %d of %d, past two: %d'%(sum(abs(q)>1 for q in F),len(F),sum(abs(q)>2 for q in F)))
    g=lambda k,r:W[r][k][0]; G3=['gain third 1','gain third 2','gain third 3']; SL=np.array([70.,78.,79.]); T3=np.array([MW[k][0] for k in G3]); E3=np.array([MW[k][1] for k in G3]); new=json.loads(json.dumps(LV[R])); new['feet']=round(float(np.mean([LV[r]['feet']*MW['release'][0]/g('release',r) for r in rs])),3)
    own={r:(LV[r]['luck']+((T3-np.array([g(k,r) for k in G3]))*SL/E3**2).sum()/(SL**2/E3**2).sum(),max(LV[r]['habit']**2+MW['habit'][0]**2-g('habit',r)**2,0)**.5,LV[r]['green']+MW['gap'][0]/MW['vgap'][0]-g('gap',r)/g('vgap',r)) for r in rs}
    for r in rs: print('  round %d alone asks: luck %.3f, habit %.3f, green %.3f'%(r,*own[r]))
    new['luck'],new['habit'],new['green']=[round(float(np.mean([own[r][i] for r in rs])),3) for i in range(3)]
    use=[r for r in rs if abs(LV[r]['luck']-new['luck'])<=.02 or r==R]; solve(new,{r:O[r] for r in use},LV,Z,M)
    json.dump(new,open('%s/arms/l%d.json'%(H,R+1),'w')); print('  next: feet %(feet).3f luck %(luck).3f habit %(habit).3f green %(green).3f'%new,'tables on rounds',use,'| z known for',len(Z)); [print('   ',a,t) for a,t in new['when'].items()]
    os.system('python3 -I %s/arms662.py %s/arms/l%d.json %s/arms/r%d.json'%(H,H,R+1,H,R+1))
