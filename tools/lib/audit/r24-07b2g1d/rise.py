# 7b2g1d: the rise's worth of direction at one place, side and height: by kind and hand pair (degrees an inch, error), touched, missed and all; his usual rise for the kind against this throw's own; in steps; what else could carry it.   python3 -W ignore rise.py [2026]
import sys; sys.path.insert(0,'../r24-07b2g1b'); from lib import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); D=pd.read_pickle('/root/w/lead.pkl'); D=D[D.yr.isin(Y)].reset_index(drop=True); PR=['RvR','RvL','LvL','LvR']; D['pr']=(~D.R)*2+(~D.same)*1; g=D.groupby(['yr','pitcher','k8']); D['ru']=g.rise.transform('mean'); D['rt']=D.rise-D.ru; D['np']=g.rise.transform('size'); D['tu']=g.tow.transform('mean'); D['tt']=D.tow-D.tu
q=lambda x,n:np.quantile(x,np.linspace(0,1,n+1))+np.r_[np.zeros(n),1e-6]; S=lambda x,n=8:np.column_stack(steps(x,q(x,n)))
def base(d): return np.column_stack([S(d.front.values,12),S(d.ins.values,8),S(d.z.values,8),(d.front.values-30)*(d.v.values-88)])
def fitw(d,cols,y='ad',least=20,extra=None):
    d=d[d.groupby('id').v.transform('size')>=least]; g=pd.factorize(d.id)[0]; n=np.bincount(g); dm=lambda X:X-np.column_stack([np.bincount(g,X[:,j])/n for j in range(X.shape[1])])[g]
    X=dm(np.column_stack([np.column_stack([d[c].values.astype(float) for c in cols]),base(d)]+([extra(d)] if extra else []))); Y1=dm(d[y].values.astype(float)[:,None])[:,0]; G=np.linalg.inv(X.T@X+1e-6*np.eye(X.shape[1])); b=G@(X.T@Y1); e=Y1-X@b; s=np.sqrt(np.diag(G)*e.var()); return b[:len(cols)],s[:len(cols)],len(d)
T0,M0=D[D.c>0],D[D.c==0]; cols=['rise','tow','v']
for nm,E in (('touched',T0),('missed',M0),('all swings',D)):
    print('## %s %s: degrees an inch of rise | an inch of break toward him | a mph (each beside the others)'%(Y,nm))
    for k in range(6):
        o=[]
        for p in range(4):
            x=E[(E.k==k)&(E.pr==p)]
            if len(x)<3000: o.append('%s      .               '%PR[p]); continue
            b,s,n=fitw(x,cols,least=8); o.append('%s %+.2f(%.2f) %+.2f %+.2f'%(PR[p],b[0],s[0],b[1],b[2]))
        print('   %-10s %s'%(KD[k],' | '.join(o)))
kd=lambda d:np.column_stack([(d.k*4+d.pr==j)*1. for j in range(1,24)])
x=T0[T0.np>=60]; b,s,n=fitw(x,['ru','rt','tu','tt','v'],extra=kd); print('his usual rise for the kind %+.3f (%.3f), this throw against it %+.3f (%.3f) | break toward: usual %+.3f, this throw %+.3f'%(b[0],s[0],b[1],s[1],b[2],b[3]))
for l,c in (('nothing more',[]),('angle down',['vaa']),('climb of the bat',['aa']),('swing tilt',['swing_path_tilt']),('bat speed',['bat_speed']),('swing length',['swing_length']),('side where met',['off']),('surprise',['sur']),('two strikes',['strikes'])):
    b,s,n=fitw(T0[T0.off.notna()&T0.aa.notna()],['rise','tow','v']+c,extra=kd); print('  held as well: %-18s rise %+.3f (%.3f) | break %+.3f | speed %+.3f%s'%(l,b[0],s[0],b[1],b[2],' | itself %+.3f'%b[3] if c else ''))
b,s,n=fitw(T0,['rise','tow'],y='front',extra=lambda d:kd(d)); print('steps of rise (cells held), direction, middle taken off:'); RB=[-30,-12,-8,-4,0,4,8,11,14,17,30]
for nm,E in (('touched',T0),('all swings',D)):
    d=E; ex=lambda d:np.column_stack([kd(d),d.tow.values,d.v.values]); A=pd.DataFrame({('s%d'%i):c for i,c in enumerate(steps(d.rise.values,RB))},index=d.index); d=pd.concat([d,A],axis=1); b,s,n=fitw(d,list(A.columns),extra=ex); v=np.r_[0,b]; m=np.bincount(np.clip(np.digitize(d.rise,RB)-1,0,9),minlength=10); v-=(v*m).sum()/m.sum(); print('   %-11s'%nm,' '.join('%d: %+.2f'%(RB[i],v[i]) for i in range(10)))
