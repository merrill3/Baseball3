# checker's holds: plain (drop empty cells) and my own writing of the packet's borrowing rule; rows from ball weights
import numpy as np; from lib import *
cc=np.arange(NC); CL=[cc, cc//3, (cc//18)*3+(cc//3%6)//2, cc//18, (cc//504)*14+cc//36%14, (cc//504)*7+(cc//36%14)//2, cc//504]
class Holder:
    def __init__(s,S):
        s.S=S; t=S.t; s.t=t; s.st=t['st']; s.c=t['cell']; s.rd=np.isfinite(t['la'])&np.isfinite(t['ev']); s.mixc=S.mix
        subs=[t['y']==y for y in YS]+[(t['y']<2026)&(S.go[t['gm']]==0)]; lev=np.full((9,NC),-1)
        for l in range(7):
            ok=np.ones((9,NC),bool); G=CL[l].max()+1
            for sb in subs: n=np.bincount(CL[l][s.c[sb]]*9+s.st[sb],minlength=G*9).reshape(G,9); ok&=(n[CL[l],:]>=5).T
            lev=np.where((lev<0)&ok,l,lev)
        s.lev=np.where(lev<0,6,lev); s.need=[]
        for l in range(7):
            G=CL[l].max()+1; need=np.zeros((G,9))
            for j in range(9): need[:,j]=np.bincount(CL[l][s.lev[j]==l],s.mixc[s.lev[j]==l],G)
            s.need.append(need.ravel())
        lb=s.lev[s.st,s.c]; s.bgrp=np.unique((lb.astype(np.int64)*3000+np.choose(lb,[CL[l][s.c] for l in range(7)]))*9+s.st,return_inverse=True)[1]; s.pgrp=s.c.astype(np.int64)*9+s.st
    def borrow(s,mm):
        w=np.zeros(len(s.c))
        for l in range(7): key=CL[l][s.c]*9+s.st; n=np.bincount(key,mm,(CL[l].max()+1)*9); w+=s.need[l][key]/np.maximum(n[key],1e-9)
        w*=mm; return w/np.bincount(s.st,w,9)[s.st]
    def plain(s,mm):
        key=s.pgrp; n=np.bincount(key,mm,NC*9); w=np.where(n[key]>0,mm*s.mixc[s.c]/np.maximum(n[key],1e-12),0.); return w/np.maximum(np.bincount(s.st,w,9),1e-300)[s.st]
    def rows(s,w,mm,grp,quant=True):
        t=s.t; st=s.st; R={}; R['fair']=100*np.bincount(st,w*(t['res']==2),9); R['foul25']=100*np.bincount(st,w*((t['res']==1)&s.rd&(t['la']>=25)),9)
        i=np.isfinite(t['u'])&(mm>0); g=grp[i]; u=t['u'][i]; mi=mm[i]; n=np.bincount(g,mi); mu=np.bincount(g,mi*u)/np.maximum(n,1e-9); e=(u-mu[g])*np.sqrt(n/np.maximum(n-1,1))[g]; x=np.where(n[g]>1.5,w[i],0.)
        R['turnSD']=np.sqrt(np.bincount(st[i],x*e*e,9)/np.maximum(np.bincount(st[i],x,9),1e-300))
        if quant:
            D=[]; o=s.S.oev
            for j in range(9): k=o[(s.rd&(st==j)&(w>0))[o]]; D.append(wquant(t['ev'][k],w[k],(50,90)))
            D=np.array(D); R['ev50']=D[:,0]; R['ev90']=D[:,1]
        return R
    def both(s,mg,quant=True):
        mm=mg[s.t['gm']].astype(float); pg=np.unique(s.pgrp,return_inverse=True)[1] if not hasattr(s,'_pg') else s._pg; s._pg=pg
        return s.rows(s.plain(mm),mm,pg,quant),s.rows(s.borrow(mm),mm,s.bgrp,quant)
def line(v,wt):   # weighted straight line over the nine steps: slope a mph, level at d = 0
    x=ST; mx=(wt*x).sum(); b=(v*wt*(x-mx)).sum()/(wt*(x-mx)**2).sum(); return b,(v*wt).sum()-b*mx
