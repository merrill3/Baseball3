# 7b2u6: the rows not fitted, ours beside MLB's, one ruler for both (and the fitted ones read back).   python3 -W ignore read668.py DIR ARM feet SEED .. ; prints; saves DIR/ARM.rows.json
import sys; from emu668 import *
def ols(X,y,w):
    s=w**.5; A=X*s[:,None]; b=np.linalg.lstsq(A,y*s,rcond=None)[0]; r=y*s-A@b; return b,np.sqrt((r*r).sum()/(len(y)-X.shape[1])*np.diag(np.linalg.inv(A.T@A)))
one=lambda n:np.ones(n)
def catch(d):       # d: n, cs, pop, dist, sp by catcher-season (15 tries or more)
    d=d[d.n>=15]; w=d.n.values.astype(float); y=100*d.cs.values/w; b,s=ols(np.column_stack([one(len(d)),d['pop'],d.dist,d.sp]),y,w); a,sa=ols(np.column_stack([one(len(d)),d['pop']]),y,w); r={"catcher's tenth, distance and speed held":(-b[1]/10,s[1]/10),'  a tenth alone':(-a[1]/10,sa[1]/10),'a foot farther at the catch':(b[2],s[2])}
    q=d.sort_values('pop'); i=np.minimum((q.n.cumsum()/q.n.sum()*5-1e-9).astype(int),4)
    for k in range(5): m=(i==k).values; p=100*q.cs[m].sum()/q.n[m].sum(); r['caught, catchers fifth %d'%(k+1)]=(p,(p*(100-p)/q.n[m].sum())**.5)
    m=np.average(d.dist,weights=w); r['distance at the catch, mean']=(m,(np.average((d.dist-m)**2,weights=w)/len(d))**.5)
    for z in (10,50,90): r['  distance by catcher %d'%z]=(np.percentile(d.dist,z),.12)
    return r
def runr(d):        # the same season's foot (gain) with speed held, 5 tries or more
    d=d[d.n>=5]; w=d.n.values.astype(float); y=100*d.cs.values/w; b,s=ols(np.column_stack([one(len(d)),d.TG,d.v]),y,w); return {"same season's foot, speed held":(b[1],s[1]),'  a ft/s with it':(b[2],s[2])}
def foot(d): m0=d.cs.sum()/d.n.sum(); X=np.column_stack([one(len(d)),d.v-27.5,d.T2-np.average(d.T2,weights=d.n)]); c,_,_,se=bn(d.cs,d.n,X,.2); return (100*c[2]*m0*(1-m0),100*se[2]*m0*(1-m0))
def slow(d): i=np.digitize(d.v,np.quantile(d.v.repeat(d.n.astype(int)),[1/3,2/3])); return [np.average(d.TG[i==k],weights=d.n[i==k]) for k in range(3)]
def mlb():
    c=tab('cat','2B',''); c=c[c.y<2026]; r=catch(pd.DataFrame(dict(n=c.sb_attempts,cs=c.n_cs,pop=c.pop_time,dist=c.runner_distance_from_second,sp=c.seasonal_runner_speed)).dropna())
    for b,l in (('2B','second'),('3B','third')):
        a=tab('run',b); a['n']=a.n_sb+a.n_cs; a['v']=[speed(i,y) for i,y in zip(a.id,a.y)]; a=a[(a.n>0)&a.TG.notna()&a.v.notna()]; d=pd.DataFrame(dict(n=a.n,cs=a.n_cs,TG=a.TG,T2=a.T1+a.TG,v=a.v))
        if b=='2B': r.update(runr(d))
        r['foot at release, same tries: '+l]=foot(d); r['slow less fast gain: '+l]=(slow(d)[0]-slow(d)[2],.15 if b=='2B' else .4)
        z=d[d.n>=5]
        for q in (10,50,90): r['  gain on tries %d: %s'%(q,l)]=(np.percentile(z.TG,q),.12 if b=='2B' else .4)
    return r
def ours(t):        # t: the tries (file.tr) with gain, T2, d
    k=t[(t.base==1)]; g=k.groupby(['y','c']); r=catch(g.agg(n=('out','size'),cs=('out','sum'),pop=('pop','mean'),dist=('d','mean'),sp=('v','mean')).reset_index())
    for b,l in ((1,'second'),(2,'third')):
        d=t[(t.base==b)].groupby(['y','r']).agg(n=('out','size'),cs=('out','sum'),TG=('gain','mean'),T2=('T2','mean'),v=('v','mean')).reset_index()
        if b==1: r.update(runr(d))
        r['foot at release, same tries: '+l]=foot(d); s=slow(d); r['slow less fast gain: '+l]=(s[0]-s[2],.1 if b==1 else .3); z=d[d.n>=5]
        for q in (10,50,90): r['  gain on tries %d: %s'%(q,l)]=(np.percentile(z.TG,q),.12 if b==1 else .3)
    return r
def tries(D,arm,S,new):
    t=load(D,arm,S)[1]; fr=90-t.lead; o=1.05-t.start-(.8*(crun(fr,27.5)-crun(fr,t.v)) if new else 0); f=dist if new else (lambda x,v:run(np.maximum(x,0),v)); sec=0 if new else t.base.map(SEC); t['gain']=f(o,t.v)+sec; t['T2']=t.lead+(0 if new else 0)+t.gain-sec; t['d']=90-t.lead-f(o+t.fl,t.v); t['pop']=t.xfer+t.thr; return t
def line(k,m,o): e=np.hypot(m[1],o[1]); z=(o[0]-m[0])/max(e,1e-9); return '  %-44s MLB %6.2f (%.2f) | ours %6.2f (%.2f) | %+5.1f %s'%(k,m[0],m[1],o[0],o[1],z,'***' if abs(z)>3 else '**' if abs(z)>2 else '')
if __name__=='__main__':
    D,arm=sys.argv[1:3]; ft=float(sys.argv[3]); S=[int(x) for x in sys.argv[4:]]; l=json.load(open('%s/%s-lev.json'%(D,arm))) if os.path.exists('%s/%s-lev.json'%(D,arm)) else WHO; new='after' in l
    t=tries(D,arm,S,new); M=mlb(); O=ours(t); n=t.groupby('base').out.agg(['size','sum','mean']); print('==== %s, seeds %s: tries thrown on: second %d, caught %.1f; third %d, caught %.1f; gain sd on tries of second %.2f ft (MLB 3.77), runners\' speed %.2f'%(arm,' '.join(map(str,S)),n['size'][1],100*n['mean'][1],n['size'][2],100*n['mean'][2],t.gain[t.base==1].std(),t.v[t.base==1].mean()))
    for k in O: print(line(k,M[k],O[k]))
    o=globals()['prep'] and __import__('lib662').ours(D,arm,S); c=__import__('lib662').cells(o); MC=mlbcells(); MW=mlbrows(); W=reader(o,ft); print('-- 659\'s cells and 661\'s rows'); K=CELLS+[('second','all'),('third','all'),('second','outs of 100 tries')]
    for k in K: print(line(' '.join(k),MC[k][:2],c[k][:2]))
    for k in MW:
        if k in W and k not in ('release','foot','gap','vgap') and 'gain third' not in k and 'spread' not in k: print(line(k,MW[k],W[k][:2]))
    x=t[t.base==1].groupby(['y','r']).agg(t=('out','size'),n_cs=('out','sum'),TG=('gain','mean'),T1=('lead','mean'),v=('v','mean')).reset_index().assign(n_init=200); q=caught(x)
    for k in ('gain third 1','gain third 2','gain third 3','spread'): print(line(k+' (the tries\' own gain)',P4[k],(q[k],q[k+' e'])))
    T=o['Tall']; print('-- third by outs, caught of 100 (tries): '+' | '.join('%d out %.1f (%d)'%(i,100*T.out[(T.base==2)&(T.outs==i)].mean(),((T.base==2)&(T.outs==i)).sum()) for i in range(3))+' | first and third, second: %.1f (%d) | all third %.1f (%d)'%(100*T.out[(T.base==1)&(T.occ==5)].mean(),((T.base==1)&(T.occ==5)).sum(),100*T.out[T.base==2].mean(),(T.base==2).sum()))
    json.dump(dict(cells={'|'.join(k):[float(v) for v in (MC[k][0],c[k][0])] for k in K},W={k:[float(MW[k][0]),float(W[k][0])] for k in MW if k in W},out={str(b):[float(100*T.out[T.base==b].mean()),float(100*n['mean'][b])] for b in (1,2)}),open('%s/%s.rows.json'%(D,arm),'w'))
