import numpy as np,pandas as pd,glob
T=['FF','SI','FC','SL','ST','CU','CH','FS']; MP={'KC':'CU','SV':'ST','FO':'FS'}
F=[f for y in(2024,2025) for f in sorted(glob.glob(f'/tmp/claude-0/s/436410762147/scratchpad/cnt/pitches-{y}-*'))]
use=['pitch_type','plate_x','plate_z','strikes','balls','stand','description']
d=pd.concat([pd.read_csv(f,sep='\t',usecols=use,low_memory=False) for f in F]).dropna()
d['pitch_type']=d.pitch_type.replace(MP); d=d[d.pitch_type.isin(T)]
d=d[~d.description.str.contains('bunt')]
wh=d.description.isin(['swinging_strike','swinging_strike_blocked','foul_tip']); sw=wh|d.description.isin(['foul','hit_into_play'])
d=d.assign(w=wh)[sw]
def cell(t,x,z,st):
    x=np.where(st,-x,x)          # mirror lefties: inside is negative for all
    return (t*400+np.clip(((x+1.6)/.2).astype(int),0,15)*20+np.clip(((z-0.4)/.25).astype(int),0,19)).astype(int)
mt=d.pitch_type.map({k:i for i,k in enumerate(T)}).values; mc=cell(mt,d.plate_x.values,d.plate_z.values,(d.stand=='L').values); ms=d.strikes.values.astype(int); mw=d.w.values.astype(float)
key=mc*3+ms; N=np.bincount(key,minlength=9600); W=np.bincount(key,mw,9600)
Na=np.bincount(mc,minlength=3200); Wa=np.bincount(mc,mw,3200)
print('MLB raw by strikes',[round(100*mw[ms==s].mean(),2) for s in range(3)])
DT=np.dtype([('x','<f4'),('z','<f4'),('p','<u4'),('b','<u4'),('t','u1'),('bl','u1'),('s','u1'),('L','u1'),('TL','u1'),('f','u1'),('cs','u1'),('o','u1')])
for a in('jhead','jbuild'):
    e=np.concatenate([np.fromfile(f'rp/p/{a}-{s}.pit',DT) for s in(238,251)]); e=e[(e['f']&1)>0]
    c=cell(e['t'].astype(int),e['x'],e['z'],e['L']==1); s=e['s'].astype(int); w=((e['f']&2)>0).astype(float)
    k=c*3+s; ok=(N[k]>=20); r=W[k]/np.maximum(N[k],1)
    print(a,'kept %.2f'%ok.mean(),[(round(100*w[ok&(s==q)].mean(),2),round(100*r[ok&(s==q)].mean(),2)) for q in range(3)],'raw',[round(100*w[s==q].mean(),2) for q in range(3)])
