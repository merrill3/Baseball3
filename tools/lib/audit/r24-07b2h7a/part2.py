# part 2: drag x a and lift x b (the turn stays) that give MLB's feet (all balls) and seconds (kept balls, less the made world's) at once, cell by cell.   python -W ignore part2.py
from lib7a import *
P1,W=pd.read_pickle(TMP+'/p1.pkl'); HA,HB=.02,.04
# the feet's balls and the seconds' balls flown at today, drag +2 %, lift +4 %
uD=[f7(wD,a,b) for a,b in ((1,1),(1+HA,1),(1,1+HB))]; uS=[f7(wS,a,b) for a,b in ((1,1),(1+HA,1),(1,1+HB))]; gD=[(u.r-D.dist).clip(-90,90) for u in uD]; zS=[like(u.t,u.r).clip(-1,1) for u in uS]; c0=(gD[0],zS[0]); mD0,mS0=deals(D),deals(S); dF,dZ=(mD0.r-D.dist).clip(-90,90)-gD[0],like(mS0.t,mS0.r).clip(-1,1)-zS[0]; gD=[g+dF for g in gD]; zS=[z+dZ for z in zS]; NM=('25-29','30-34','35-39','40-49')
def solve(mD,mS,ctl):   # one cell
    if mS.sum()<60 or mD.sum()<100: return None
    F=gD[0][mD]; Z=zS[0][mS]; J=np.array([[(gD[1]-gD[0])[mD].mean()/HA,(gD[2]-gD[0])[mD].mean()/HB],[(zS[1]-zS[0])[mS].mean()/HA,(zS[2]-zS[0])[mS].mean()/HB]]); I=np.linalg.inv(J); x=-I@np.array([F.mean(),Z.mean()-ctl]); C=I@np.diag([F.var()/len(F),Z.var()/len(Z)])@I.T; return x[0],x[1],C[0,0]**.5,C[1,1]**.5,J,len(Z)
def table(nm,sel,speeds=((88,95),(95,114)),err=True):
    R={}
    for a,b in speeds:
        for i in range(4):
            r=[]
            for j in range(6):
                q=(D.ev0>=a)&(D.ev0<b)&(D.l==i)&(D.d==j); k=S.has&(S.ev0>=a)&(S.ev0<b)&(S.l==i)&(S.d==j); ctl=np.mean([np.average(w.z[q].fillna(0),weights=w.pk[q]+1e-9) for w in W]); r.append(solve(q&sel(D),k&sel(S),ctl))
            R[a,i]=r; p=lambda z,f:T([100*x[z] if x else np.nan for x in r],f); print('%-10s %d up %s drag %s | lift %s'%(nm,a,NM[i],p(0,'%+5.1f'),p(1,'%+6.1f'))+(' || err %s | %s | timed %s'%(p(2,'%4.1f'),p(3,'%4.1f'),T([x[5] if x else np.nan for x in r],'%4.0f')) if err else ''),flush=True)
    return R
print('percent to add to today\'s drag and lift, other line to pull line'); R=table('all years',lambda d:d.y>0); print('sensitivities, 88 to 95, launch 30-34, by side: ft a 1 % drag, ft a 5 % lift, s a 1 % drag, s a 5 % lift'); print([[round(float(v),3) for v in (x[4]*np.array([.01,.05])).ravel()] for x in R[88,1] if x])
def pool(nm,sel):   # launch 30 to 49 and both speeds together: each cell's answer weighed by its error; by side
    o=[]
    for j in range(6):
        q=(D.ev0>=88)&(D.l>0)&(D.d==j); k=S.has&(S.ev0>=88)&(S.l>0)&(S.d==j); ctl=np.mean([np.average(w.z[q].fillna(0),weights=w.pk[q]+1e-9) for w in W]); o.append(solve(q&sel(D),k&sel(S),ctl))
    f=lambda z,s='%+5.1f':T([100*x[z] if x else np.nan for x in o],s); print('%-12s launch 30-49, 88 up: drag %s | lift %s || err %s | %s'%(nm,f(0),f(1),f(2,'%4.1f'),f(3,'%4.1f')),flush=True); return o
pd.to_pickle(R,TMP+'/p2.pkl'); print(); A=pool('all',lambda d:d.y>0)
for y in (2024,2025,2026): pool(str(y),lambda d:d.y==y)
pool('right',lambda d:d.L==0); pool('left',lambda d:d.L==1)
# flown again at the answer: the cells' own a and b
ab={}; 
for w,d in ((wD,D),(wS,S)):
    a,b=np.ones(len(d)),np.ones(len(d)); 
    for j in range(6):
        if A[j]: k=((d.ev0>=88)&(d.l>0)&(d.d==j)).values; a[k]+=A[j][0]; b[k]+=A[j][1]
    ab[len(d)]=f7(w,a,b)
print('flown at the pooled answer: feet',T([(ab[len(D)].r-D.dist)[(D.ev0>=88)&(D.l>0)&(D.d==j)].clip(-90,90).mean() for j in range(6)],'%+5.1f'),'seconds (made world still in)',T([like(ab[len(S)].t,ab[len(S)].r)[S.has&(S.ev0>=88)&(S.l>0)&(S.d==j)].mean() for j in range(6)],'%+6.3f'))
# what the formula gives in the same cells today: its drag over the center's, and its lift, by side; spin number back and cut
b0=f7(draws(D,301).assign(spinZ=0.,cutZ=0.,dragZ=0.,airZ=0.)).s0; back=D.la0-10.89-.5169*(D.aa-9); cu=.6417*(b0-10.51); g=np.sqrt(back**2+cu**2+27.68**2); dr=1+.571*np.sqrt(back**2+(1.472*cu)**2)/g; lf=np.where(back>0,1/np.sqrt(1+.6807**2*back**2/900),1)*back/g
for i in (None,0,1,2,3): q=(D.ev0>=88)&((D.l>0) if i is None else (D.l==i)); v=lambda x:np.array([np.mean(x[q&(D.d==j)]) for j in range(6)]); print('formula, launch',NM[i] if i is not None else '30-49','start',T(v(b0),'%+4.0f'),'back',T(v(back),'%4.1f'),'cut',T(v(cu),'%+4.0f'),'drag x',T(v(dr),'%5.3f'),'lift x',T(v(pd.Series(lf,index=D.index)),'%5.3f'),'climb',T(v(D.aa),'%4.1f'))
q=[x for x in A]; i=(D.ev0>=88)&(D.l>0); print('asked, launch 30-49: drag x',T([dr[i&(D.d==j)].mean()*(1+A[j][0]) if A[j] else np.nan for j in range(6)],'%5.3f'),'lift x',T([pd.Series(lf,index=D.index)[i&(D.d==j)].mean()*(1+A[j][1]) if A[j] else np.nan for j in range(6)],'%5.3f'))
