# 7b2g1b part 1.3: is one curve of "missed, by how far off the place was" enough for every kind? MLB's swings (tips count as misses).   python3 -I -W ignore curve.py [2026]
import sys; sys.path.insert(0,'/home/user/Baseball3/tools/lib/audit/r24-07b2g1b'); from lib import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); D=mlb(Y); D=D[D.ins.notna()&D.z.notna()&D.pfx_x.notna()].reset_index(drop=True); D['m']=(D.c==0)*1.
# the place with height, inside and hand taken out (their slopes read on all swings, by gap group), so a low or inside pitch isn't "off"
D['u']=D.front.astype(float)
for gs in ([0,1,2],[3,4,5],[6,7,8]): i=D.g.isin(gs); b,r=fit(D.front[i].values.astype(float),steps(D.gap[i].values,GB)+[D.ins[i].values,D.z[i].values-2.4]); D.loc[i,'u']=D.front[i]-b[-2]*D.ins[i]-b[-1]*(D.z[i]-2.4); print('place, gap steps',gs,'inches a foot inside %+.2f, a foot up %+.2f'%(b[-2],b[-1]))
E=np.arange(3,69,6.)
print('\n## misses of 100 swings by the place (height and side taken out), kinds in one step of the gap'); print('  %-22s'%'',' '.join('%5d'%(a+3) for a in E))
for g,ks in ((1,(0,1,2)),(2,(0,1,2,3,5)),(3,(2,3,5)),(4,(2,3,4,5)),(5,(3,4,5)),(6,(3,4,5)),(7,(3,4,5))):
    for k in ks: e=D[(D.g==g)&(D.k==k)]; h=[e[(e.u>=a)&(e.u<a+6)].m for a in E]; print('  %-9s %-11s'%(GL[g],KD[k]),' '.join('%5.0f'%(100*x.mean()) if len(x)>=120 else '    .' for x in h),'| all %.1f'%(100*e.m.mean()))
def boot(x): return x
F=np.r_[-20,np.arange(3,69,3.),120]; D['b']=np.digitize(D.u,F); cells=D.groupby(['g','b']).m.transform('mean')
def tell(p): return T([100*(D.m[D.k==k].mean()-p[(D.k==k).values].mean()) for k in range(6)],'%+5.1f')
def dev(p): p=np.clip(p,1e-4,1-1e-4); q=D.m.values; return -2*(q*np.log(p)+(1-q)*np.log(1-p)).mean()
d0=dev(np.full(len(D),D.m.mean())); V=np.digitize(D.v,[0,76,79,82,85,88,91,94,97]); print('\n## what each telling leaves of the misses by kind (seen less told, points: FF SI FC SL CU CH), and the share of the doubt it takes')
def cell(keys): g=D.groupby(keys); n=g.m.transform('size'); return ((g.m.transform('sum')+20*D.m.mean())/(n+20)).values
zb=np.digitize(D.z,[1.2,1.6,2,2.4,2.8,3.2,3.6]); xb=np.digitize(D.ins,[-.9,-.6,-.3,0,.3,.6,.9]); D['zb'],D['xb'],D['vb']=zb,xb,V
for l,k in (('nothing',[]),('the gap alone',['g']),('the place alone, one curve in inches',['b']),('the place, a curve for each step of the gap',['g','b']),('... and height and side',['g','b','zb','xb']),('height and side and gap, no place',['g','zb','xb']),('the place, by gap, and kind',['g','b','k'])):
    p=cell(k) if k else np.full(len(D),D.m.mean()); print('  %-44s %s | %.3f'%(l,tell(p),1-dev(p)/d0))
