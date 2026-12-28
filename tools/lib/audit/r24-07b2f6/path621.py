# 7b2f6k (621): starts for the tosses: bare rule (B), the rule and MLB's own left-over as it is shaped (E), our rule at several scatters (S0 S4 S5 S6 S75); MLB's balls and g8's.   python3 -W ignore path621.py
import re; exec(re.sub(r"\nif __name__==.*",'',open('gap615.py').read(),flags=re.S))
res=pd.read_pickle('/root/w/res621.pkl'); CV=15/12**.5; NO={'1B':3,'2B':4,'3B':5,'SS':6}
def make2(R,st,e0,kind,seed):
    r=np.random.default_rng(seed); o=starts(R,st,e0,'O' if kind[0]=='S' else 'F')
    if kind[0]=='S': o[:,[2,3,6,7,10,11,14,15]]=float(kind[1:])/(10 if kind=='S75' else 1); return o
    for m,p in enumerate(IN):
        if kind=='E':
            for s in (True,False):
                k=np.where(R==s)[0]; z=res[(res.pos==NO[p])&(res.R==s)]; w=[max(np.var(z[c])-CV**2,1)**.5/np.std(z[c]) for c in ('ra','rd')]; i=r.integers(0,len(z),len(k)); o[k,4*m]+=np.degrees(z.ra.values[i]*w[0]/o[k,4*m+1]); o[k,4*m+1]+=z.rd.values[i]*w[1]
        o[:,4*m+2]=o[:,4*m+3]=0
    return o
d=pd.read_pickle('/root/w/s6/g8.pkl'); r_=(d.L==0).values; b=d.bases.values.astype(int); t=np.where(b>=2,2,np.where(b==1,1,0))
for kd in ('B','E','S0','S4','S5','S6','S75'):
    make2(R,st,tp,kd,11).astype('f4').tofile('/root/w/st-%s.f32'%kd); make2(r_,t,d.tp.values,kd,12).astype('f4').tofile('/root/w/stg8%s.f32'%kd); np.fromfile('/root/w/g8F.f32','f4').tofile('/root/w/g8%s.f32'%kd)
