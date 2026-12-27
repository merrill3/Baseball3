# How far a ball must go to leave, by where on the field: the distance with an even chance, park by park, then the parks' mean. MLB's recorded distances; ours for the same balls, recorded as Savant would (a ball off the wall at the wall).   python3 need.py [NAME=FILE]
from lib7d import *
a=(sys.argv[1:] or ['today='])[0].split('='); q=dict(Q0,**(json.load(open(a[1]))[a[0]] if a[1] else {}))
d,N=mlb((2024,2025,2026),la=(18,42),ev=92); d=d[~d.home_team.eq('COL')&d.dist.notna()&(d.dist>260)].reset_index(drop=True); d=aim(d,q); n=len(d); d['a']=np.where(d.L>0,d.p,-d.p); pk=parks(n,7); d['pk']=pk; o=fly(d,q,park=pk,Z=draws(n,8)); G=np.linspace(-45,45,361); f=FE[pk,np.clip(((d.a+45)*4).round().astype(int),0,360)]
d['oh']=(o.clear>=0)*1.; d['od']=np.where(o.clear>=0,o.r,np.where(o.clear==-1,o.r if os.environ.get('PROJ') else np.minimum(f,o.r),np.where(d.out>0,o.r5,o.r)))
def cut(r,h):   # the even point: fewest balls on the wrong side, ties averaged
    c=np.arange(300,450.); e=np.array([(h[r<k]>0).sum()+(h[r>=k]<1).sum() for k in c]); return c[e==e.min()].mean()
B=[-45,-40,-35,-30,-25,-20,-15,-10,-5,0,5,10,15,20,25,30,35,40,45]; T=lambda v:' '.join('%5.0f'%x for x in v); R={'MLB':[],'ours':[]}; S={'MLB':[],'ours':[]}; mn={'MLB':[],'ours':[]}
for u,v in zip(B,B[1:]):
    g=d[(d.a>=u)&(d.a<v)]
    for n_,key,r,h in (('MLB',[g.home_team+g.y.astype(str)] if 0 else [g.home_team],'dist','hr'),('ours',[g.pk],'od','oh')):
        w=[cut(z[r].values,z[h].values) for _,z in g.groupby(key) if z[h].sum()>=8 and (z[h]<1).sum()>=8]; R[n_].append(np.mean(w)); S[n_].append(np.std(w)/np.sqrt(len(w))); mn[n_].append(np.std(w))
print('from -45, by 5  ',T(B[:-1])); [print(k,'even at      ',T(R[k]),'\n    (error',' '.join('%.1f'%x for x in S[k]),'; parks differ by',' '.join('%.0f'%x for x in mn[k]),')') for k in R]; print('ours less MLB    ',T(np.array(R['ours'])-np.array(R['MLB']))); s=np.array(R['ours'])-np.array(R['MLB']); print('both sides of the field together, 0-5 to 40-45',' '.join('%+.1f'%x for x in (s[9:]+s[:9][::-1])/2)); print('our mean fence   ',T([FE[PARKS][:,(G>=u)&(G<=v)].mean() for u,v in zip(B,B[1:])]))
