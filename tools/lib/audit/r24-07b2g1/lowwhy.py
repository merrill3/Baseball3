# 7b2g1 part 1.6: why our mended bats still put low balls elsewhere than MLB's bats do through the same rule: the bat on low balls, touched and in front, beside MLB's.   python3 -W ignore lowwhy.py Q.json
from sim46 import *
m=pd.read_pickle('/root/w/m.pkl'); m=m[m.y<2026]; m=m.assign(front=m.intercept_ball_minus_batter_pos_y_inches,k=m.pitch_type.map(KM)); m=m[m.ad.notna()&m.aa.notna()&m.la.notna()&m.front.notna()&m.k.notna()&m.bat_speed.notna()&m.ev.notna()&(m.ad.abs()<60)&(m.bat_speed>45)].reset_index(drop=True)
m['p_']=land(m.ad.values,m.ins.values,m.la.values,m.aa.values,m.ev.values,m.bat_speed.values,m.release_speed.values,m.R.values)
x=replay(prep(ours('r2','104 105')),json.load(open(sys.argv[1]))); x=x[x.kept].copy(); x['p_']=x.p
for n,d in (('MLB',m),('told',x)): d['lost']=np.clip(1-d.ev/(1.23*d.bat_speed+.2116*d.release_speed),0,.7); d['u']=d.la-d.aa
CUT=[('launch',lambda d,a,b:d[(d.la>=a)&(d.la<b)],[(-91,-30),(-30,-15),(-15,0),(0,10)])]
for R in (True,False):
    print('\n','right' if R else 'left','| low balls in front, through the rule | share; ad 10 25 50 75 90; aa 10 50 90; ev 10 50 90; lost 50; slope ad on aa; landed 10 25 50 75 90, share fair')
    for a,b in [(-91,10),(-91,-30),(-30,-15),(-15,0),(0,10)]:
        for n,d in (('MLB',m),('told',x)):
            e=S(d,R); z=e[(e.la>=a)&(e.la<b)]; f=z[z.p_.abs()<=45]; print('  %4d to %3d %-5s %.3f | %s | %s | %s | %.3f | %.2f | %s | %.2f'%(a,b,n,len(z)/len(e),T(q5(z.ad)),T(np.quantile(z.aa,[.1,.5,.9])),T(np.quantile(z.ev,[.1,.5,.9])),z.lost.median(),np.polyfit(z.aa,z.ad,1)[0],T(q5(f.p_)),len(f)/len(z)))
# swaps: our balls with MLB's piece at the same launch band, kind and side
r=np.random.default_rng(3); D6=np.arange(-48,49,6.); lo=pd.read_pickle('/root/w/lowc.pkl'); lo=lo[lo.y.isin((2024,2025))&(lo.la<10)]; H=lambda v:np.histogram(np.clip(v,-47.99,47.99),D6)[0].astype(float); tv=lambda a,b:50*np.abs(a/a.sum()-b/b.sum()).sum()
def wrong(d,n,**s):
    c={k:d[k].values for k in 'ad ins la aa ev bat_speed release_speed R lean'.split()}; c.update(s); p=land(c['ad'],c['ins'],c['la'],c['aa'],c['ev'],c['bat_speed'],c['release_speed'],c['R'],lean=c['lean']); g=(np.abs(p)<=45)&(c['la']<10); print('  %-44s R %.1f L %.1f'%(n,*[tv(H(p[g&(c['R']==R)]),H(lo[lo.R==R].Q)) for R in (True,False)]))
x=x[x.la<12]; m=m[m.la<12]; m['lean']=0.; wrong(m,'MLB'); wrong(x,'told'); wrong(x,'told, no lean',lean=0.*x.lean.values)
key=lambda d:(d.R*100+d.k*10+np.digitize(d.la,[-30,-15,-5,0,5])).astype(int).values; kx,km=key(x),key(m); J=np.zeros(len(x),int)
for k in np.unique(kx): J[kx==k]=r.choice(np.where(km==k)[0],(kx==k).sum())
M=m.iloc[J]
for c in (['ad'],['aa'],['ev','bat_speed','release_speed'],['ins'],['ad','aa'],['ad','aa','ins'],['ad','aa','ins','ev','bat_speed','release_speed']): wrong(x,'told with MLB\'s '+' '.join(c),**{k:M[k].values for k in c})
wrong(x,'told, all MLB\'s, no lean',lean=0.*x.lean.values,**{k:M[k].values for k in 'ad aa ins ev bat_speed release_speed'.split()})
