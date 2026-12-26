# Misses by height: is it where slow pitches go, how often they're swung at, or how often a swing misses? Each part of ours swapped for MLB's in turn (state.md 520e).   python3 -I missheight.py DIR..
import pandas as pd,numpy as np,glob,sys
E=[-9,.5,1,1.5,2,2.5,3,3.5,9]
def load(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=['pitch_type','plate_z','swing','whiff','bunt'],low_memory=False) for p in ps])
    for c in ('plate_z','swing','whiff','bunt'): d[c]=pd.to_numeric(d[c],errors='coerce')
    d=d[d.bunt!=1]; d['t']=d.pitch_type.replace({'KC':'CU','CS':'CU'}); return d
M=load([p for y in (2024,2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)]); O=load([p for x in sys.argv[1:] for p in glob.glob(x+'/pitches-*')])
def parts(d,t): q=d[d.t==t]; k=pd.cut(q.plate_z,E); g=q.groupby(k,observed=False); s=q[q.swing==1]; return (g.size()/len(q)).values,g.swing.mean().values,s.groupby(pd.cut(s.plate_z,E),observed=False).whiff.mean().values
mis=lambda p,s,w:(lambda v:v/v.sum())(p*s*w); gap=lambda a,b:50*np.abs(a-b).sum()
print('height: to .5 1 1.5 2 2.5 3 3.5 up; points in the wrong place')
for t in ('SL','ST','CU','CH','FF'):
    m,o=parts(M,t),parts(O,t); a=mis(*m)
    print(t,'now %.1f | with MLB\'s places %.1f, swings %.1f, misses a swing %.1f'%(gap(mis(*o),a),gap(mis(m[0],o[1],o[2]),a),gap(mis(o[0],m[1],o[2]),a),gap(mis(o[0],o[1],m[2]),a)))
    for n,i in (('places',0),('swings',1),('misses a swing',2)): print('    %-15s MLB '%n,' '.join('%.2f'%x for x in m[i]),'| ours',' '.join('%.2f'%x for x in o[i]))
