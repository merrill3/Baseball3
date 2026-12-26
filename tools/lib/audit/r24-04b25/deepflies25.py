# r24arch/deepflies.py with our launch in whole degrees, as Savant gives MLB's (state.md 521)
# Hard flies (95+ mph, 25 to 50 degrees) that stay in the park: hits by park, side and launch, MLB beside ours (state.md 518a).   python3 -I deepflies.py DIR..
import pandas as pd,numpy as np,glob,sys
H={'single','double','triple'}; C='game_pk events launch_speed launch_angle hc_x hc_y inplay bunt stand spray home_team'.split()
def load(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False) for p in ps]); d['launch_angle']=np.floor(d.launch_angle.astype(float)+.5); d=d[(d.inplay==1)&(d.bunt!=1)&d.launch_speed.ge(95)&d.launch_angle.between(25,50)].copy(); d['hr']=d.events=='home_run'; d['hit']=d.events.isin(H)
    d['a']=d.spray.astype(float) if 'spray' in d else np.degrees(np.arctan2(d.hc_x.astype(float)-126,205-d.hc_y.astype(float))); d['pull']=np.where(d.stand=='R',-d.a,d.a); return d.dropna(subset=['a'])
M=load([p for y in (2024,2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)]); O=load([p for x in sys.argv[1:] for p in glob.glob(x+'/pitches-*')])
for n,d in (('MLB',M),('ours',O)):
    s=d[~d.hr]; g=s.groupby('home_team').hit.agg(['mean','size']); h=d.groupby('home_team').hr.mean(); g=g[g['size']>200]; v=g['mean'].var()-(g['mean']*(1-g['mean'])/g['size']).mean(); print(n,'n %d homers %.3f, hits when it stays in %.4f; as a share of all: %.4f; by kind of hit'%(len(d),d.hr.mean(),s.hit.mean(),d.hit.mean()),{k:round((d.events==k).mean(),4) for k in ('single','double','triple')},'errors %.4f'%(d.events=='field_error').mean()); print('   parks: hits when it stays in, low to high:',' '.join('%s %.3f'%(k,x) for k,x in g['mean'].sort_values().items())); print('   true spread between parks %.4f; middle park %.4f'%(np.sqrt(max(v,0)),g['mean'].median()))
print('by side (pull +) and launch: homers MLB, ours | hits when it stays in MLB, ours | share of the hard flies MLB, ours')
for lab,c,b in (('side','pull',(-50,-30,-15,0,15,30,50)),('launch','launch_angle',(25,30,35,40,50)),('speed','launch_speed',(95,98,101,104,125))):
    for a,z in zip(b[:-1],b[1:]): u,v=M[M[c].between(a,z,inclusive='left')],O[O[c].between(a,z,inclusive='left')]; print('   %-6s %4d..%4d  %.3f %.3f | %.3f %.3f | %.1f %.1f'%(lab,a,z,u.hr.mean(),v.hr.mean(),u[~u.hr].hit.mean(),v[~v.hr].hit.mean(),100*len(u)/len(M),100*len(v)/len(O)))
