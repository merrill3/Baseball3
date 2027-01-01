# 7b2y3c3 (741): 736's and 740's reader on the seasons of SEEDS for joined2, y5 and their null copies, then 740a's rule as plan.md fixes it. Packed rows are made anew each run.   SEEDS=".." python3 -I -W ignore read741.py > out/read741.txt   (after play741.sh hit)
import os,sys,glob; HH=os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode=True; P=HH+'/../r24-07b2y3c/'; H=HH+'/../r24-07b2y3c2'; sys.path.insert(0,P); SE=tuple(int(s) for s in os.environ['SEEDS'].split())
for f in glob.glob('/root/w/o741-*.pkl'): os.remove(f)
t=open(P+'read736.py').read()
def put(a,b,n=1):
    global t
    assert t.count(a)==n,(a,t.count(a)); t=t.replace(a,b)
put("H=os.path.dirname(os.path.abspath(__file__)); ",""); put("g={'__file__'","L=L.replace('S=(631,632,633,634)','S=%r'%(SE,)); assert 'S=%r;'%(SE,) in L\ng={'__file__'")
t=t.replace('y4','y5').replace('/root/w/r736/','/root/w/r740/').replace('o736-','o741-'); put("from shares736 import side,tracked,SIDE,AIR","from shares736 import side,tracked,SIDE,AIR"); exec(t,globals()); assert all(set(o.y.unique())==set(SE) for o in O.values())
AA=('joined2','y5','y5n','joined2n'); Z['joined2n']=(lambda z:z.assign(D=z.what.eq('drop')))(O['joined2n'][lambda z:z.k0.eq('a')&(z.foul==0)&z.ball.isin(AIR)])
W=json.load(open(H+'/arms/y5.json'))['ERR.drop']; oB=W['outBall']
def num(d,m): r=1000*m.sum()/len(d); yy=[1000*m[d.y==y].mean() for y in sorted(d.y.unique())]; return r,max(1000*m.sum()**.5/len(d),np.std(yy,ddof=1)/len(yy)**.5)
cnt2=lambda d,m:sea(d,m)[:2]
print('\nI. INPUTS READ BACK: lever | y5 (error), gap in our own errors | y5n. The count\'s error is taken at the lever')
def back(n,lev,d,x):   # lev: the lever for each row of d; x: what came
    p=lev.mean(); v=[x[d.y==s].mean()-lev[(d.y==s).values].mean() for s in SE]; e=max((p*(1-p)/len(d))**.5,np.std(v,ddof=1)/2); return 1000*p,1000*x.mean(),1000*e,(x.mean()-p)/e,int(x.sum()),p*len(d)
bad=[]
def show(n,f):
    r={a:f(a) for a in ('y5','y5n')}; r={a:back(n,*v) for a,v in r.items()}; print('  %-26s %5.2f | '%(n,r['y5'][0])+' | '.join('%.2f (%.2f) %+.2f, %d for %.0f'%q[1:] for q in r.values())); 
    if abs(r['y5'][3])>3: bad.append(n)
def dr(ps,bs,far,l): return lambda a:(lambda q:(np.full(len(q),l/1000),q,q.D))(Z[a][lambda z:z.fair.eq(1)&z.pos.isin(ps)&z.ball.isin(bs)&((z.ft>=80).eq(far) if far is not None else True)])
OF=[7,8,9]; IN=[1,2,3,4,5,6]
show('outfield under 80',dr(OF,AIR,False,1000*W['out'][0])); show('outfield 80 or more',dr(OF,AIR,True,1000*W['out'][1])); show('liners under 80',dr(OF,['line'],False,1000*W['out'][0]*oB['line'][0])); show('the rest under 80',dr(OF,['fly','pop'],False,1000*W['out'][0]*oB['fly'][0]))
for b in AIR: show('infield '+b,dr(IN,[b],None,1000*W['inf']['popup' if b=='pop' else b]))
def th(a): u=O[a]; u=u[u.k0.eq('g')&u.b.notna()&u.car.eq(0)&(u.foul==0)].copy(); u['X']=u.what.eq('catch'); return u[~(u.b.eq(2)&u.o.lt(2)&u.pos.isin([1,3,4,5,6]))&(u.X|(u.made>0))]
lv=lambda b,v:(E4[str(int(b))][v] if isinstance(E4[str(int(b))],dict) else E4[str(int(b))])*HD[v]
TH={a:th(a) for a in ('y5','y5n')}; EX={a:np.array([lv(b,v) for b,v in zip(u.b,u.cv)]) for a,u in TH.items()}
for b,v in sorted(set(zip(TH['y5'].b,TH['y5'].cv))): show('throw to %d, %s covers'%(b,v),lambda a:(lambda m:(EX[a][m.values],TH[a][m],TH[a][m].X))(TH[a].b.eq(b)&TH[a].cv.eq(v)))
g3=[]
for n,A2 in (('y5',['y5']),('y5n',['y5n']),('both',['y5','y5n'])): k=sum(TH[a].X.sum() for a in A2); e=sum(EX[a].sum() for a in A2); g3.append((k-e)/e**.5); print('  missed catches by the new word, %s: %d for %.0f, %+.2f errors'%(n,k,e,g3[-1]))
print('  GUARD inputs past three: %s. GUARD the new word (y5, and both together): %s'%(bad or 'none','holds' if abs(g3[0])<=3 and abs(g3[2])<=3 else 'BROKEN'))
def rows(fair):
    R=[]; cc=c[~c.foul] if fair else c; F=lambda z:z[z.fair.eq(1)] if fair else z
    for n,q,b in [(PN[i],[i],AIR) for i in (3,4,5,6,9,7,8)]+[('outfield '+k,OF,[k]) for k in AIR]: u=cc[cc.pos.isin(q)&cc.ball.isin(b)]; R.append((n,num(u,u.D),{a:(lambda z:num(z,z.D))(F(z)[F(z).pos.isin(q)&F(z).ball.isin(b)]) for a,z in Z.items()}))
    if fair: return R[:5]+R[5:]
    M5=[(n,cnt2(M0,f(M0)),{a:cnt2(O[a],f(O[a])) for a in AA}) for n,f in [('missed, first',lambda d:mc(d)&bb(d).eq(1)),('missed, second',lambda d:mc(d)&bb(d).eq(2))]+[('missed, %d out'%i,(lambda i:lambda d:mc(d)&d.o.eq(i))(i)) for i in (0,1,2)]+[('outs lost to drops',lambda d:d.what.eq('drop')&R0(d))]]; return R[:5]+M5+R[5:]
def pr(R,J):
    print('  row | MLB | '+' | '.join(AA)); z={a:[] for a in AA}
    for i,(n,m,v) in enumerate(R):
        for a in AA: z[a].append((v[a][0]-m[0])/np.hypot(v[a][1],m[1]))
        print('  %-18s %.1f (%.1f)'%(n,*m)+''.join(' | %.1f (%.1f) %+.2f'%(*v[a],z[a][i]) for a in AA)+('' if i<J else '   read only'))
    for a in AA: q=np.abs(z[a][:J]); print('  %s, of %d: past two %d, past three %d'%(a,J,(q>2).sum(),(q>3).sum()))
    return z
print('\nII. THE ELEVEN, as 740 read them (the rule\'s own MLB numbers), then the read rows'); z=pr(rows(False),11); q=np.abs(z['y5'][:11]); print('  ROWS (y5): %s'%('PASS' if (q>2).sum()<=1 and (q>3).sum()==0 else 'MISS'))
print('\nIII. Beside it, the five drop rows on fair catches only, both sides'); pr(rows(True),5)
print('\nIV. Both copies with the levers less both without, season by season')
for k,f in (('runs',lambda q:q.runs.mean()/2),('hits',lambda q:q.hits.mean()/2),('earned share',lambda q:q.er.sum()/q.runs.sum())): v={a:np.array([f(q) for _,q in GM[a].groupby('y')]) for a in GM}; d=(v['y5']+v['y5n']-v['joined2']-v['joined2n'])/2; print('  %-12s %+.4f (%.4f) [%s]'%(k,d.mean(),d.std(ddof=1)/2,' '.join('%+.3f'%x for x in d)))
