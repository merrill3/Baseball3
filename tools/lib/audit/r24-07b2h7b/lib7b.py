# 7b2h7b's shared parts: 732's bench with each ball's own tilt, height of pitch, side, bat direction and batter.   from lib7b import *
import sys,os; MB=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,MB+'/../r24-07b2h7a'); import lib7a; from lib7a import *; OUTB=MB+'/out/'; lib7.O7=OUTB; lib7a.OUT7=OUTB; O7=OUT7=OUTB; import glob
K=['game_pk','at_bat_number']; C=K+['type','plate_x','plate_z','swing_path_tilt','attack_direction','batter','attack_angle']
if not os.path.exists(TMP+'/place.pkl'): _=pd.concat([pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=C) for f in sorted(glob.glob('/root/w/bip/bip-*.csv'))]); _=_[_.type=='X'].drop_duplicates(K).drop(columns='type'); _.to_pickle(TMP+'/place.pkl')
PL=pd.read_pickle(TMP+'/place.pkl').rename(columns=dict(plate_z='pz',plate_x='px',swing_path_tilt='ti',attack_direction='ad',batter='bat',attack_angle='aa_')); PL['game_pk']=PL.game_pk.astype(int); PL['at_bat_number']=PL.at_bat_number.astype(int)
def add(d): n=len(d); x=d[K].astype(int).merge(PL,how='left',on=K); assert len(x)==n; d=d.copy(); [d.__setitem__(c,x[c].values.astype(float)) for c in ('pz','px','ti','ad','bat')]; d['ins']=d.px*np.where(d.L==1,1.,-1.); d['bk']=d.bat*2+d.L; d['ad']=-d.ad; return d   # the public column runs against the landing direction (-.7, both hands): turned, plus = toward the pull side
D=add(D); S['at_bat_number']=lib7.m.at_bat_number.astype(int).values; S=add(S); TIM=D.ti.mean()
FL={'i today':dict(), 'ii own height':dict(h=1), 'iii m 1':dict(m=1.), 'iv axis turned':dict(m=1.,e=1,form='arrow'), 'v undercut turned':dict(m=1.,e=1,form='under')}
def fb(w,d,h=0,e=0,**q):
    N_[0]+=1; f='%s/b%d-%d.in'%(TMP,os.getpid(),N_[0]); x=np.column_stack([w[IN].values,np.ones((len(w),2)),d.pz.fillna(3.).values if h else np.full(len(w),3.),(d.ti-TIM).fillna(0.).values if e else np.zeros(len(w))]); x.astype('f4').tofile(f); en=dict(os.environ,Q=json.dumps(q)); P=[subprocess.Popen(['node',MB+'/fly7b.js',f,f+'.o',str(i),'4'],env=en) for i in range(4)]
    assert all(p.wait()==0 for p in P); o=np.concatenate([np.fromfile('%s.o.%d'%(f,i),'f4') for i in range(4)]).reshape(-1,4).astype(float); [os.remove('%s.o.%d'%(f,i)) for i in range(4)]; os.remove(f); return pd.DataFrame(o,columns='r t s0 dir'.split(),index=w.index)
# the fits
def X0(x,yr=True):
    v=(x.ev0-97)/10; l=(x.la0-35)/10; X=[np.ones(len(x)),v,v*v,l,l*l,v*l,(x.p-x.p.mean())/10]; return np.column_stack(X+([(x.y==2025)*1.,(x.y==2026)*1.] if yr else []))
U=dict(ti=10.,pz=1.,aa=10.,ad=10.)
def fit(d,ys,v,how,yr=True):   # ys: columns of outcomes on the same balls. Gives slope(s), and each batter's pull on it
    x=d; X=X0(x,yr); cl=[(x.aa-x.aa.mean())/10]
    if v!='aa': cl.insert(0,(x[v]-x[v].mean())/U[v])
    if how!='plain':
        z=x.pz-x.pz.mean(); s=x.ins-x.ins.mean(); cl+=[z*z,s,s*s,z*s]
        if v=='pz': cl.append((x.ti-x.ti.mean())/10)
        else: cl.insert(1,z)
    X=np.column_stack([np.column_stack(cl),X]); Y=np.asarray(ys,float).reshape(len(x),-1); g=pd.factorize(x.bk)[0]; G=g.max()+1
    if how=='within': n=np.bincount(g); dm=lambda A:A-np.column_stack([np.bincount(g,A[:,j],G) for j in range(A.shape[1])])[g]/n[g][:,None]; X,Y=dm(X),dm(Y); X=X[:,np.abs(X).max(0)>1e-9]
    iv=np.linalg.pinv(X.T@X); b=iv@X.T@Y; w=(X@iv[0])[:,None]*(Y-X@b); bb=x.bat.values.astype(int); return b[0],pd.DataFrame(w).groupby(bb).sum()
def six(d,ys,v,how,yr=True):   # six sides, then opposite less middle, pull less middle: slopes and errors by batter
    B,E=[],[]
    for j in range(6): q=(d.d==j).values; b,e=fit(d[q],np.asarray(ys,float).reshape(len(d),-1)[q],v,how,yr); B.append(b); E.append(e)
    ix=sorted(set().union(*[e.index for e in E])); E=np.array([e.reindex(ix).fillna(0).values for e in E]); B=np.array(B); m=lambda a:np.concatenate([a,[a[0]-(a[2]+a[3])/2],[a[5]-(a[2]+a[3])/2]]); n=len(ix); return m(B),np.sqrt((m(E)**2).sum(1)*n/(n-1))
ok=lambda d,la,hi: d.has&d.ti.notna()&d.pz.notna()&d.px.notna()&d.ad.notna()&d.bat.notna()&(d.ev0>=88)&(d.la0>=la)&(d.la0<hi)
VN=dict(ti='tilt, 10 deg',pz='height, 1 ft',aa='climb, 10 deg',ad='bat dir, 10 deg')
