# 7b2g1e part 3: a hitter's place against his own hand less the other, slow pitches (over 3 mph under the fastball) and near ones, by how often he faces his own hand (share of all pitches he saw, not of touched balls); hitters redrawn for the errors; both sides; misses too; and the same by kind, the tables for the outside question.   python3 -W ignore seldom.py [2026]
from grid import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); L0=pd.read_pickle('/root/w/lead.pkl'); d=L0[L0.yr.isin(Y)&(L0.bat_speed>=60)].copy(); d['same']=d.same.astype(bool); a=pd.read_pickle('/root/w/setfor.pkl')[['batter','stand','p_throws','game_year']]; a=a[a.game_year.astype(int).isin(Y)]; a['id']=a.batter.astype('i8')*2+(a.stand=='R'); fs=(a.stand==a.p_throws).groupby(a.id).mean(); d['fs']=d.id.map(fs); t=d[d.c>0].copy(); t=t[t.groupby('id').v.transform('size')>=60]; V=lambda c:t[c].values.astype(float); sl=np.clip((V('gap')-1.5)/5,0,1); two=lambda x:np.column_stack([x*(1-sl),x*sl]); cnt=np.column_stack([((t.strikes==s)&(t.balls==b))*1. for s in range(3) for b in range(4)][1:])
kd=np.column_stack([(t.k==k)*1. for k in range(1,6)]); X=np.column_stack([S(V('gap'),12),V('v'),two(V('ins')),two(V('z')),two(V('ins')**2),two(V('z')**2),cnt,two(V('rise')),two(V('tow')),two(V('rs')),kd]); g=pd.factorize(t.id)[0]; n=np.bincount(g); dm=lambda M,g,n:M-np.column_stack([np.bincount(g,M[:,j])/n for j in range(M.shape[1])])[g]
b=np.linalg.lstsq(np.column_stack([dm(np.column_stack([X,(t.same&(sl>.5)).values*1.,(t.same&(sl<=.5)).values*1.]),g,n)]),dm(V('front')[:,None],g,n)[:,0],rcond=None)[0]; t['e']=V('front')-X@b[:X.shape[1]]; t['slow']=t.gap>3; print('##',Y,len(t),'| own hand less other, inches out in front; hitter, gap, speed, side, height, count, kind, rise, break and release side held | error: hitters redrawn')
rng=np.random.default_rng(2); h=t.groupby(['id','R','fs','slow','same']).e.agg(['mean','size']).unstack('same'); h=h[(h['size']>=8).all(axis=1)]; h=pd.DataFrame(dict(df=h['mean'][True]-h['mean'][False],w=1/(1/h['size'][True]+1/h['size'][False]))).reset_index()
for R,l in ((True,'right'),(False,'left')):
    for s in (True,False):
        o=[]
        for lo,hi in ((0,.12),(.12,.18),(.18,.24),(.24,.32),(.32,.6),(.6,1)):
            x=h[(h.R==R)&(h.slow==s)&(h.fs>=lo)&(h.fs<hi)]
            if len(x)<12: o.append('        .        '); continue
            m=np.average(x.df,weights=x.w); bs=[np.average(x.df.values[i],weights=x.w.values[i]) for i in (rng.integers(0,len(x),len(x)) for _ in range(200))]; o.append('%+.2f (%.2f) n %d'%(m,np.std(bs),len(x)))
        x=h[(h.R==R)&(h.slow==s)]; f=lambda x:np.polyfit(x.fs*10,x.df,1,w=np.sqrt(x.w))[0]; bs=[f(x.iloc[rng.integers(0,len(x),len(x))]) for _ in range(200)]; print('  hitters bat %-5s %s | faces own hand 0 12 18 24 32 60%% of pitches: %s | ten points more: %+.2f (%.2f)'%(l,'slow' if s else 'near',' | '.join(o),f(x),np.std(bs)))
print('-- by kind: place against own hand less other, inside a hitter, 10 25 50 75 90 of his leftovers (n own hand)')
t['e2']=t.e-t.groupby('id').e.transform('mean')
for k in range(6): print('  %-10s %s'%(KD[k],' | '.join('%s %s n %d'%(l,T(q5(t[(t.R==R)&(t.k==k)&t.same].e2)-q5(t[(t.R==R)&(t.k==k)&~t.same].e2),'%+.1f'),((t.R==R)&(t.k==k)&t.same).sum()) for R,l in ((True,'right'),(False,'left')))))
print('-- the same swings: direction at the place, climb, swing length, bat speed, misses; own hand less other, inside a hitter, slow pitches')
D3=d[d.gap>3].copy()
for R,l in ((True,'right'),(False,'left')):
    o=[]
    for c in ('bat_speed','swing_length','swing_path_tilt'): x=D3[(D3.R==R)&(D3.c>0)]; z=x[c]-x.groupby('id')[c].transform('mean'); o.append('%s %+.2f'%(c,z[x.same].mean()-z[~x.same].mean()))
    x=D3[D3.R==R]; m=(x.c==0)*100.; z=m-m.groupby(x.id).transform('mean'); o.append('misses of 100 %+.1f'%(z[x.same].mean()-z[~x.same].mean())); print('  %-5s %s'%(l,' | '.join(o)))
