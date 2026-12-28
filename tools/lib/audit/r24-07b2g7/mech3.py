# 7b2g7 part 2, the fair control: mech2 kept balls by what the swing's OWN hang gave, so wild answers stayed in only for the other forms. Here a ball is kept only if every form gives its launch and a turn sideways under 60.   python -W ignore mech3.py
from mech2 import *
def fair3(l,q):
    z=np.zeros(len(q)); H=dict(level=z+3,all32=z+32.,average=q.groupby([np.digitize(q.ad,AB),np.digitize(q.z,ZB6)]).h.transform('mean').values,scrambled=scr(q),own=q.h.values); own=q.groupby(['yr','batter']).h.transform('mean'); H['hitter']=np.clip(own.values+(H['average']-q.h.mean()),3,75); D={}; k=q.laj.between(-30,50).values.copy()
    for n,h in H.items(): D[n]=given(q,h); k&=(q._e<1).values&(abs(D[n]-q.ad)<60).values
    v=q[k].reset_index(drop=True); ad=v.ad.values; b0=like(v,[z[k]])[0]; f,p=like(v,[z[k],ad]); print('%-22s n %d (of %d) | gain per 1,000, r: points, sized %.0f %.3f'%(l,k.sum(),len(q),1000*(b0-f),np.corrcoef(tmean(v,[z[k],ad],p),v.off0)[0,1]),end='')
    for n in ('level','all32','average','scrambled','hitter','own'): f,p=like(v,[D[n][k]]); g,s=like(v,[ad,D[n][k]-ad]); print(' | %s %.0f %.3f (size %.2f, %.0f)'%(n,1000*(b0-f),np.corrcoef(tmean(v,[D[n][k]],p),v.off0)[0,1],s[3],1000*(b0-g)),end='')
    print()
if __name__=='__main__':
    for y in (2024,2025,2026): fair3('MLB %d'%y,mlbf((y,),n=40000))
    q=mlbf((2024,2025,2026),n=60000,s=2); fair3('world, truth 1',world(q)); fair3('world, hang error 3',world(q,eh=3.)); w=world(q); w['h']=scr(w,9); fair3('world, hang says nothing',w)
