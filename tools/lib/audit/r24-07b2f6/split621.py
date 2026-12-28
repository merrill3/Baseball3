# 7b2f6k (621): why 615's MLB starts (F) read 5 above MLB's left-over as shaped (E): G = F with E's first base; H = E's sizes as a bell; and the sizes of both.   python3 -W ignore split621.py
import re; exec(open('path621.py').read().split("d=pd.read_pickle('/root/w/s6/g8.pkl')")[0])
F=np.fromfile('/root/w/st-F.f32','f4').reshape(-1,16); E=np.fromfile('/root/w/st-E.f32','f4').reshape(-1,16); G=F.copy(); G[:,:4]=E[:,:4]; G.tofile('/root/w/st-G.f32'); H=make2(R,st,tp,'B',11)
for m,p in enumerate(IN):
    for s in (True,False):
        z=res[(res.pos==NO[p])&(res.R==s)]; k=R==s; a,dp=[max(np.var(z[c])-CV**2,1)**.5 for c in ('ra','rd')]; H[k,4*m+2],H[k,4*m+3]=dp,a; print(p,'v','LR'[s],'F deep %.1f across %.1f | measured deep %.1f across %.1f'%(F[k,4*m+2].mean(),F[k,4*m+3].mean(),dp,a))
H.astype('f4').tofile('/root/w/st-H.f32')
