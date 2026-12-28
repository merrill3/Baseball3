# 7b2h6 (602), 3: the homers at the same ball split in three: the flight, our parks' air, our fences. MLB's fence as MLB shows it: the chance of a homer by the distance flown, each 7.5 degrees of the field, on Savant's distance; ours the same on our landing.   python3 -W ignore parts.py
from lib6 import *
FB=np.arange(-45,46,7.5); g0=np.arange(280,470.)
def curve(dist,f,h):   # chance by foot, smoothed over 4 ft, each slice of the field
    C=np.zeros((12,len(g0)))
    for i in range(12):
        m=(f>=FB[i])&(f<=FB[i+1]); x,y=dist[m],h[m]; b=np.clip(np.round(x-280),0,189).astype(int); n=np.bincount(b,minlength=190).astype(float); s=np.bincount(b,y,minlength=190); k=np.exp(-.5*(np.arange(-12,13)/3.)**2); C[i]=np.maximum.accumulate(np.nan_to_num(np.convolve(s,k,'same')/np.maximum(np.convolve(n,k,'same'),1e-9)))
    return C
def use(C,dist,f): return C[np.clip(((f+45)//7.5).astype(int),0,11),np.clip(np.round(dist-280),0,189).astype(int)]*(dist>=280)
half=lambda C:[np.interp(.5,c+np.arange(190)*1e-9,g0) for c in C]
d=pd.read_pickle(TMP+'/pair.pkl'); d=d[d.la0>=14].reset_index(drop=True); tot={2024:123045,2025:123657,2026:123022}; w=draws(d,41); o=fly(w,'pa',seed=41); own=fly(w,'pb',seed=41,air='own'); f=(d.f.clip(-45,45)).values
# control: a world of our balls in our parks, written down as Savant does, must read nothing
c=fly(draws(d,42),'pc',parks=1,seed=9,air='own'); C=curve(c.r.values,f,c.hr1.values); print('control, homers of 100 of these balls: made %.2f, by its own curve on the same balls flown again %.2f'%(100*c.hr1.mean(),100*use(C,own.r.values,f).mean()))
for y in ((2024,2025),(2026,),(2024,),(2025,)):
    m=d.y.isin(y).values; N=sum(tot[i] for i in y)/100; C=curve(d.dist.values[m],f[m],d.hr.values[m]*1.); mlb=d.hr.values[m].sum()/N; a=use(C,own.r.values[m],f[m]).sum()/N; b=own.hrs.values[m].sum()/N; e=o.hrs.values[m].sum()/N; chk=use(C,d.dist.values[m],f[m]).sum()/N
    print('\n%s homers of 100 fair: MLB %.2f (by its own curve %.2f) | our flight, their fences and air %.2f: the flight %+.2f | our fences %.2f: %+.2f | our parks\' air %.2f: %+.2f'%(y,mlb,chk,a,a-chk,b,b-a,e,e-b))
    Co=curve(np.r_[own.r.values[m]],f[m],own.hr1.values[m]); print('   distance at which half go out, left line to right line (7.5 degrees each): MLB',T(half(C),'%3.0f'),'\n   ours',' '*66,T(half(Co),'%3.0f'))
# with the flight's level put right on 2024-25, what is left
