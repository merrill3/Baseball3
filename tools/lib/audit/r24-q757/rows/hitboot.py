# noise of 3(c): resample hitter-seasons (80 draws); the move of each row when every hitter's share is made the same at every step (full cells, plain hold)
import sys,numpy as np; sys.path.insert(0,__file__.rsplit('/',1)[0]); from lib2 import *
m=load(); S=Rows(m); t=S.t; st=t['st']; c=t['cell']; rd=np.isfinite(t['la'])&np.isfinite(t['ev']); h=np.unique(t['hu'],return_inverse=True)[1]; nh=h.max()+1; nb=np.bincount(h,minlength=nh); tab=np.bincount(h*9+st,minlength=nh*9).reshape(nh,9)
Hs=(nb>=300)&(tab>=3).all(1); idx=Hs[h]; ci=c[idx]; hi=h[idx]; si=st[idx]; fair=(t['res'][idx]==2); f25=((t['res']==1)&rd&(t['la']>=25))[idx]; u=t['u'][idx]; key=ci*9+si; wt=np.bincount(st,minlength=9)/len(st); mix=S.mix
def rows(w,mm):
    R=[100*np.bincount(si,w*fair,9),100*np.bincount(si,w*f25,9)]; i=np.isfinite(u)&(mm>0); g=key[i]; n=np.bincount(g,mm[i],NC*9); mu=np.bincount(g,mm[i]*u[i],NC*9)/np.maximum(n,1e-9); e=(u[i]-mu[g])*np.sqrt(n/np.maximum(n-1,1))[g]; x=np.where(n[g]>1.5,w[i],0.)
    R.append(np.sqrt(np.bincount(si[i],x*e*e,9)/np.bincount(si[i],x,9))); return np.concatenate(R)
def both(mm,equal=False):
    n=np.bincount(key,mm,NC*9); w0=np.where(mm>0,mm*mix[ci]/np.maximum(n[key],1e-12),0.); w0/=np.bincount(si,w0,9)[si]; w1=np.zeros(len(mm))
    for j in range(9):
        k=(si==j)&(mm>0); cj=np.unique(ci[k],return_inverse=True); hj=np.unique(hi[k],return_inverse=True); Tc=mix[cj[0]]/mix[cj[0]].sum(); kh=np.bincount(hi[mm>0],mm[mm>0],nh)/np.maximum(np.bincount(hi[mm>0],minlength=nh),1); Th=(np.ones(nh) if equal else nb)[hj[0]]*kh[hj[0]]; Th=Th/Th.sum(); x=mm[k].copy()
        for _ in range(120): x*=(Tc/np.bincount(cj[1],x))[cj[1]]; x*=(Th/np.bincount(hj[1],x))[hj[1]]
        w1[k]=x/x.sum()
    return rows(w0,mm),rows(w1,mm)
def summ(v): return np.array([line(v[:9],wt)[0],(v[6]-v[2])/8,line(v[9:18],wt)[0],v[24]/v[20]])
a,b=both(np.ones(len(ci))); base=b-a; bs=summ(b)-summ(a); r=np.random.default_rng(3); ids=np.flatnonzero(Hs); D=[]; Ds=[]
for i in range(80):
    k=np.bincount(r.choice(ids,len(ids)),minlength=nh).astype(float); a,b=both(k[hi]); D.append(b-a); Ds.append(summ(b)-summ(a))
D=np.array(D); Ds=np.array(Ds); f=lambda a,fm='%+5.2f':' '.join(fm%v for v in a)
for j,nm in enumerate(('fair','foul25','turnSD')): print(nm,': move when the hitters\' shares are made the same at every step',f(base[j*9:j*9+9]),'| its error (hitters resampled, 80)',f(D.std(0,ddof=1)[j*9:j*9+9],'%5.2f'))
print('fair slope nine steps %+.3f (error %.3f); -4 to +4 %+.3f (%.3f); fouls 25 up slope %+.3f (%.3f); SD at +4 over -4 %+.4f (%.4f)'%tuple(x for p in zip(bs,Ds.std(0,ddof=1)) for x in p))
