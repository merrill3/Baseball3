# 7b2r7 part 3: the runner behind on the built clock: his seconds at his base on a throw straight there, and what he asks.   python3 -W ignore behclock.py > out/clock.txt
import sys; sys.path[:0]=['../r24-07b2r6']; import joint
from joint import *
import importlib.util as iu; sp=iu.spec_from_file_location('beh','behind.py'); beh=iu.module_from_spec(sp); sp.loader.exec_module(beh)
ONE=.17   # 632: a man on second asks this much more with one out (the mend; MLB only)
Phi=np.vectorize(NormalDist().cdf); HBF=[('hbf',[591,592,593,594,595,596,597,598],'/root/w/r632'),('hbf',[603,604,605,606],'/root/w/r632'),('hbf',[619,620,621,622],'/root/w/r619')]
def geo(d,to):   # seconds to spare at base `to` for a man one base back
    if to==2: keep=joint.BS[3]; joint.BS[3]=joint.BS[2] if 2 in joint.BS else (0,127.28)
    g=flygeo(d.assign(to=3 if to<4 else 4)); 
    if to==2: joint.BS[3]=keep
    return (g.m0+.45*g.ramp+(.53 if to==4 else 0)).values
def askof(outs,to=3): return DC*np.where(outs==0,ZH_[to][0],ZH_[to][1])+(.15 if to==3 else .23)
def fit(m,t,X=None,w0=.3,it=40):   # t ~ Phi((m - a - X b)/w): a, b.., w
    n=0 if X is None else X.shape[1]; p=np.r_[0.,np.zeros(n),np.log(w0)]
    def ll(p):
        z=(m-p[0]-(X@p[1:1+n] if n else 0))/np.exp(p[-1]); q=np.clip(cdf(z),1e-6,1-1e-6); return np.where(t>0,np.log(q),np.log(1-q))
    l=ll(p)
    for _ in range(it):
        G=np.column_stack([(ll(p+e)-ll(p-e))/2e-3 for e in np.eye(len(p))*1e-3]); A=G.T@G+1e-6*np.eye(len(p)); st=np.linalg.solve(A,G.sum(0)); f=1.
        while f>.01:
            l2=ll(p+f*st)
            if l2.sum()>l.sum(): break
            f/=2
        else: break
        d=l2.sum()-l.sum(); p,l=p+f*st,l2
        if d<1e-4: break
    e=np.sqrt(np.diag(np.linalg.inv(A))); return np.r_[p[:-1],np.exp(p[-1])],np.r_[e[:-1],e[-1]*np.exp(p[-1])],l.sum()
def cdf(z): z=np.clip(z,-8,8); t=1/(1+.2316419*np.abs(z)); q=np.exp(-z*z/2)*.3989423*t*(.31938153+t*(-.356563782+t*(1.781477937+t*(-1.821255978+t*1.330274429)))); return np.where(z>0,1-q,q)
def ourrows():
    d=pd.concat([both.runs(a,S,D) for a,S,D in HBF],ignore_index=True); d=d[(d.kind==1)&(d.outs<2)&(d.pos>=7)&(d.spare==d.pos)&(d.err==0)&~d.park.isin(both.OUT)].copy(); d['x']=d.px; d['y_']=d.py; d['pos']=d.pos.astype(int); d['occ']=d.occ.astype(int); d['v']=d.speed; d['outs']=d.outs.astype(int); return d.reset_index(drop=True)
def mlbrows():
    q=pd.read_pickle('/root/w9/q-g4x.pkl'); q=q[q.kind.isin(['f3h','f2t'])].drop_duplicates(['ab','frm']).copy(); q['y_']=q.yy; q['inn']=q.inning; q['occ']=q.occ.astype(int); return atglove(q[FC+['frm']]).reset_index(drop=True)
say=lambda n,p,e,l=('ask',):'  %-44s '%n+' '.join('%s %+.3f (%.3f)'%(k,a,b) for k,a,b in zip(list(l)+['width'],p,e))
if __name__=='__main__':
    o=ourrows(); lone=o[(o.frm==2)&(o.occ&4==0)].reset_index(drop=True); s=geo(lone,3); ask=askof(lone.outs.values); t=(lone.end!=2)*1.
    print('CONTROL 1, our lone men on second [%d, %d go]: the reader\'s seconds less the game\'s own %+.3f sd %.3f; ask, the game\'s taken off'%(len(lone),t.sum(),(s-lone.true).mean(),(s-lone.true).std())); p,e,_=fit(s-ask,t.values); print(say('ask over the game\'s (told 0 within .03)',p,e))
    rg=np.random.default_rng(1); t2=(lone.true+rg.normal(0,.23,len(lone))>=ask); t3=(lone.true+.10+rg.normal(0,.23,len(lone))>=ask); a2=fit(s-ask,t2.values*1.)[0][0]; a3=fit(s-ask,t3.values*1.)[0][0]; print('CONTROL 2, .10 s planted: comes back %+.3f'%(a2-a3))
    m=mlbrows(); ml=m[(m.frm==2)&(m.occ&4==0)&m.v.notna()&m.arm.notna()].reset_index(drop=True); sm=geo(ml,3); am=askof(ml.outs.values)+ONE*(ml.outs.values==1); p0,e0,_=fit(sm-am,ml.tried.values); print('CONTROL 3, MLB\'s lone men on second [%d, %d go]'%(len(ml),ml.tried.sum())); print(say('ask over the built (told 0 within .06)',p0,e0)); 
    for y in (2024,2025,2026): k=(ml.y==y).values; q=fit((sm-am)[k],ml.tried.values[k]); print(say(str(y),q[0],q[1]))
    ok=abs(p[0])<.03 and abs(a2-a3-.1)<.03 and abs(p0[0])<.06; print('CONTROLS '+('PASS' if ok else 'FAIL'))
    if not ok: sys.exit()
    R=beh.R[~beh.R.off]; q=m[m.frm==2]; b=R[R.st.isin(['2nd & 3rd','full, from 2nd'])].merge(q.drop(columns=['y','outs','pos','la','v','kind']),on='ab'); b=b[b.v.notna()&b.arm.notna()].reset_index(drop=True); b['to']=3; b['s3']=geo(b,3); L=b.assign(v=b.vl.fillna(27.5)); b['s4']=geo(L,4); b['ask']=askof(b.outs.values)+ONE*(b.outs.values==1); A=b[b.lead=='made'].reset_index(drop=True); print('\nTHE ONE ON SECOND, a man on third who went and made it [%d]: his seconds at third on a throw straight there; goes of 100, beside MLB\'s lone man at the same seconds'%len(A))
    for o_ in (0,1):
        for n,d,s_,g in (('lone',ml,sm,ml.tried),('behind',A,A.s3.values,A.go)):
            k=(d.outs==o_).values; print('  outs %d %-7s '%(o_,n)+' | '.join('%s %3.0f [%d]'%(l,100*g.values[k&(s_>=a)&(s_<z)].mean(),(k&(s_>=a)&(s_<z)).sum()) for l,a,z in (('<-1',-9,-1),('-1',-1,-.5),('-.5',-.5,-.2),('-.2',-.2,0),('0',0,.2),('.2',.2,.4),('.4',.4,.7),('.7',.7,1),('1 up',1,9)) if (k&(s_>=a)&(s_<z)).sum()>4))
    p1,e1,l1=fit((A.s3-A.ask).values,A.go.values); print(say('his ask over a lone man\'s built',p1,e1)); 
    for n,k in [('none out',A.outs==0),('one out',A.outs==1),('2nd & 3rd',A.st=='2nd & 3rd'),('full',A.st!='2nd & 3rd')]+[(str(y),A.y==y) for y in (2024,2025,2026)]+[(l,A.pos==i) for i,l in ((7,'left'),(8,'center'),(9,'right'))]: q=fit((A.s3-A.ask).values[k],A.go.values[k]); print(say('  '+n,q[0],q[1]))
    X=np.column_stack([A.s4-A.s4.median(),A.outs==1,A.st!='2nd & 3rd']).astype(float); p2,e2,l2=fit((A.s3-A.ask).values,A.go.values,X); print(say('with the lead\'s seconds at home, one out, full',p2,e2,('ask','per s at home','one out','full'))+' | better by %.1f'%(l2-l1)); print('  the lead\'s seconds at home, 10 50 90: '+' '.join('%.2f'%v for v in A.s4.quantile([.1,.5,.9]))+'; the two seconds go together %.2f'%np.corrcoef(A.s3,A.s4)[0,1])
    for y in (2024,2025,2026): k=(A.y==y).values; q=fit((A.s3-A.ask).values[k],A.go.values[k],X[k]); print(say('  '+str(y),q[0],q[1],('ask','per s at home','one out','full')))
    pr=cdf(((A.s3-A.ask).values-p2[0]-X@p2[1:4])/p2[4]); print('  got and told by it, of 100: '+' | '.join('%s %.0f %.0f'%(n,100*A.go[k].mean(),100*pr[k].mean()) for n,k in [(l,A.pos==i) for i,l in ((7,'left'),(8,'center'),(9,'right'))]+[('%d-%d ft'%(a,z),A.far.between(a,z,inclusive='left')) for a,z in ((0,260),(260,290),(290,320),(320,350),(350,999))]+[('slow',A.v<26.6),('fast',A.v>28.2),('7th on',A.inning>=7)]))
    f=A[A.bout>0]; print('  his outs: seconds at third '+' '.join('%.2f'%v for v in sorted(f.s3)))
    print('  the built rule for a lone man would send him on %.1f of 100; he goes on %.1f'%(100*cdf((A.s3-A.ask).values/.24).mean(),100*A.go.mean()))
    b.to_pickle('/root/w9/behind2.pkl')
