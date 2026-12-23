# Solves the follow-through (contact to 0.8 s) so that every joint stays inside what a body can do: python finish.py  (writes swing_finish.json; run after fit.py)
# It holds to the measured hands and bat just after contact, then heads for the finishes in the owner's stills: 'two' keeps both hands on, 'one' lets the top hand go.
import json,math,os,numpy as np,motion as M
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix
unit=M.unit; T=np.arange(0,.801,.02); N=len(T); S0=M.fitted_raw(); hinge=lambda v:max(0.,v)
def ang(a,b): return math.degrees(math.acos(np.clip(unit(a)@unit(b),-1,1)))
def seg(p,a,b): t=np.clip((p-a)@(b-a)/((b-a)@(b-a)),0,1); return np.linalg.norm(p-a-t*(b-a))
def bdir(v): th,el=v*M.D; return np.array([math.cos(th)*math.cos(el),math.sin(th)*math.cos(el),math.sin(el)])
BB=[[M.body(S0['pelvis'](t),S0['py'](t),S0['ty'](t)-k*M.TWO(t),*S0['lean'](t),S0['roll'](t),S0['obl'](t),1) for t in T] for k in(0,1)]; B0=BB[0]; HD=[]
for J,t in zip(B0,T): HD.append(J['sc']+M.nape(J)*M.NECK)
_r=json.load(open('measured_swing.json')); TS=np.array(_r['t'])/1000; C=dict(F=_r['elbF'],B=_r['elbB']); CE=dict(F=_r['shFel'],B=_r['shBel']); ARM=float(os.environ.get('ARM',3)); GRIP=float(os.environ.get('GRIP',4)); APART=float(os.environ.get('APART',.15)); REACH=float(os.environ.get('REACH',8)); SMOOTH=float(os.environ.get('SMOOTH',30)); WBAT=float(os.environ.get('WBAT',.04)); BHOLD=float(os.environ.get('BHOLD',.1))      # the study's own elbow bends, held to until about 0.2 s
P0=[np.concatenate([unit(S0['elbF'](t)),unit(S0['elbB'](t))]) for t in T]; H0=np.array([S0['hand'](t) for t in T]); D0=np.array([bdir(S0['bat'](t)) for t in T]); K=lambda t,a,b,x,y:x+(y-x)*M.step(t,a,b)
def solve(two,base=None):
    def res(x):
        X=x.reshape(N,12); out=[]; el={'F':[],'B':[]}
        for i,t in enumerate(T):
            J=dict(BB[int(two)][i]); J['miss']=[]; h,b=X[i,:3],unit(X[i,3:6]); r=[]; sh=J['shF'].copy(); l,f,u=J['sl'],J['sf'],J['up']
            wh=K(t,.0,.04,.25,1.2)+K(t,.1,.26,0,13); wb=K(t,.0,.04,.025,WBAT)+K(t,BHOLD,.3,0,.85)
            if base is not None: hb,bb=base[i,:3],unit(base[i,3:6]); wh=K(t,.12,.3,.2,14); wb=K(t,.12,.3,.02,.9)
            else: hb,bb=H0[i],D0[i]
            wp=K(t,.0,.03,.08,9); r+=[(X[i,6+j]-P0[i][j])/wp for j in range(6)]
            r+=list((h-hb)/wh)+list((b-bb)/wb)+[(np.linalg.norm(X[i,3:6])-1)*3]
            for s,sg,p,g in(('F',1,X[i,6:9],h-b*1.75),('B',-1,X[i,9:12],h+b*1.75)):
                r.append((np.linalg.norm(p)-1)*1.)
                if s=='B' and not two and t>.2: el[s].append(J['shB']*0); r+=[0]*19; continue
                M.armik(J,s,g,unit(p),b); e,w,a=J['elb'+s],J['wr'+s],J['sh'+s]; ua=unit(e-a); sh_=a; el[s].append(e)
                ot=K(t,.04,.2,-.35,.1); r.append(hinge(14-M.ELB(J,s))/3); lim=(K(t,.0,.1,128,125),60,ot,.0) if s=='F' else (118,60,-.72,.42)
                r+=[hinge(M.ELB(J,s)-lim[0])/5,hinge(ang(w-e,g-w)-lim[1])/7,hinge(lim[2]-sg*ua@l)/.06,hinge(lim[3]-ua@f)/.06+hinge(ua@u-(.3 if s=='B' and t>.24 else 1))/.12,J['miss'][-1]*REACH]
                tw,dv,fl=M.anatomy(J,s,b); q=K(t,.025,.09,0,1.); r.append((M.ELB(J,s)-np.interp(t,TS,C[s]))/K(t,.14,.27,4.5,300) if t>.02 else 0); wide=1+.35*max(0,(45-M.ELB(J,s))/45)       # a nearly straight arm can also roll at the shoulder
                l2=unit(J['shF']-J['shB']); r.append((math.degrees(math.acos(np.clip(-ua@np.cross(f,l2),-1,1)))-np.interp(t,TS,CE[s]))/K(t,.15,.3,ARM if s=='F' else ARM*2,300) if t>.02 else 0)     # the study's upper arms, up from the ribs: the front elbow comes down slowly
                r+=[K(t,0,.03,.3,1)*M.strain(J,s,b)/GRIP,q*hinge(dv-70)/5,q*hinge(-dv-22)/5,q*hinge(abs(fl)-40)/6]
                r+=[hinge(8-seg(e,J['pc'],J['sc'])),hinge(7.5-seg(w,J['pc'],J['sc'])),hinge(7.8-np.linalg.norm(w-HD[i])),hinge(8-np.linalg.norm(g-HD[i])),hinge(6.6-seg(HD[i],e,w)),hinge(6.6-seg(HD[i],.6*sh_+.4*e,e)),hinge(5.5-seg(.5*(e+w),J['shF'] if s=='B' else J['shB'],J['sc']))]
            r+=[hinge(K(t,.14,.3,-20,7.5)-(J['elbF']-J['elbB'])@l)/1.5,hinge(K(t,.14,.3,-20,-.5)-(J['handF']-J['handB'])@l)/1.] if two else [0,0]       # side by side, not crossed
            g4=lambda s:[J['elb'+s]*(1-v)+J['wr'+s]*v for v in(.4,.6,.8,1.)]; r.append(hinge(3.4-min(np.linalg.norm(p-q) for p in g4('F') for q in g4('B')))/APART if two or t<=.2 else 0)
            r.append(hinge(5.5-np.linalg.norm(.5*(J['elbF']+J['wrF'])-.5*(J['elbB']+J['wrB']))) if two or t<=.2 else 0)
            k=h-b*5
            for q in(10,18,26,33): p=k+b*q; r+=[hinge(7.5-np.linalg.norm(p-HD[i]))/1.5,hinge(8.5-seg(p,J['pc'],J['sc']))/1.5,hinge(5-np.linalg.norm(p-sh))/1.5]
            w=M.step(t,.25,.46)                                            # where the stills finish: hands beside and above the front shoulder, the bat lying back, near level
            dr=M.step(t,.42,.8)*3.5; goal=sh+(l*2.5+f*4+u*(6-dr*.6) if two else l*17+f*3+u*(1.5-dr)); r+=list(w*(h-goal)/(4 if two else 3)); r+=list(w*(.6 if two else 1)*(b-unit(-f*.85+l*.25+u*(.2 if t<.4 else -.1) if two else np.array([.15,-1,-.12 if t<.45 else -.5])))/.45)
            r.append(0 if two else w*(M.ELB(J,'F')-28)/15); out.append(r)
        out=np.array(out); P=np.hstack([X[:,:3],X[:,3:6]*SMOOTH,np.array(el['F'])]+([np.array(el['B'])] if two else [])); q=np.maximum(.04,0)
        a=(P[2:]-2*P[1:-1]+P[:-2])*np.array([.8 if t<.12 else 1.3 for t in T[1:-1]])[:,None]; pp=(X[1:,6:]-X[:-1,6:])*np.where((T[1:]>.02)&(T[1:]<.13),.6,2.)[:,None]
        return np.concatenate([out.ravel(),a.ravel(),pp.ravel()])
    if base is None: dn=lambda k,i,t:unit(unit(S0[k](min(t,.04)))*(1-M.step(t,.02,.1))+(-B0[i]['up']+B0[i]['sf']*.25+B0[i]['sl']*(.3 if k=='elbF' else -.1))*M.step(t,.06,.22)); x0=np.hstack([H0,D0,np.array([dn('elbF',i,t) for i,t in enumerate(T)]),np.array([dn('elbB',i,t) for i,t in enumerate(T)])]).ravel()      # both elbows fold down after contact
    else: x0=base.ravel().copy()
    n0=len(res(x0)); m=(n0-(N-2)*(12 if two else 9)-(N-1)*6)//N; sp=lil_matrix((n0,N*12),dtype=int); c=12 if two else 9
    for i in range(N): sp[i*m:(i+1)*m,i*12:(i+1)*12]=1
    for i in range(N-2): sp[N*m+i*c:N*m+(i+1)*c,i*12:(i+3)*12]=1
    for i in range(N-1): sp[N*m+(N-2)*c+i*6:N*m+(N-2)*c+(i+1)*6,i*12:(i+2)*12]=1
    s=least_squares(res,x0,jac_sparsity=sp,max_nfev=45,ftol=1e-4); print('two' if two else 'one','cost',round(s.cost,1),'steps',s.nfev); return s.x.reshape(N,12)
def pack(X):
    b=np.array([unit(v) for v in X[:,3:6]]); th=np.degrees(np.unwrap(np.arctan2(b[:,1],b[:,0]))); th+=360*round((S0['bat'](0)[0]-th[0])/360); el=np.degrees(np.arcsin(b[:,2]))
    return dict(hand=X[:,:3].round(2).tolist(),bat=np.stack([th,el],1).round(2).tolist(),elbF=[unit(v).round(3).tolist() for v in X[:,6:9]],elbB=[unit(v).round(3).tolist() for v in X[:,9:12]])
if __name__=='__main__':
    two=solve(True); one=two if os.environ.get('ONLYTWO') else solve(False,two); json.dump(dict(t=T.round(2).tolist(),two=pack(two),one=pack(one)),open(os.environ.get('OUT','swing_finish.json'),'w'))
