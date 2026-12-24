# Does a new stance help some hitters and hurt others, so that the average hides it? (Dec 24; the owner's question.) Rules set before any result:
# the pairs of stance.py. If a stance change matters player by player, hitters who changed more must see their results jump about MORE, either way.
# So: size = root mean square of the four stance changes in SDs. Each hitter's change in results, last season, age, year, and the average effect of the
# stance taken out, squared, is regressed on size^2 with 1/swings before and after held (small samples jump more by luck). The slope is the variance that comes
# from a stance change of typical size; its root is how much a typical change helps or hurts one hitter. It counts past 3 standard errors
# (hitters redrawn whole). Shown too: the largest size a true effect could have and still be missed (slope + 2 standard errors).
import sys; sys.argv=[sys.argv[0],sys.argv[1]]
from stance import *
if __name__=='__main__':
    D=sys.argv[1]; Y=[2023,2024,2025,2026]
    with P(4) as e: R=pd.concat(e.map(f,[(y,'cache-v3' if y<2024 else 'cache') for y in Y]))
    T=pd.concat([pd.read_csv(f'{D}/st{y}.csv',encoding='utf-8-sig').assign(y=y) for y in Y]).rename(columns={'id':'batter','bat_side':'bs','side':'stand','avg_foot_sep':'width','avg_stance_angle':'open','avg_batter_y_position':'depth','avg_batter_x_position':'off'})
    T=T[['batter','stand','y','width','open','depth','off']].drop_duplicates(['batter','stand','y']); X=['width','open','depth','off']
    M=T.merge(R[R.n>=150],on=['batter','stand','y']); B=M.copy(); B['y']-=1; J=M.merge(B,on=['batter','stand','y'],suffixes=('','1')).reset_index(drop=True)
    Z=np.column_stack([(J[x+'1']-J[x])/(J[x+'1']-J[x]).std() for x in X]); size2=(Z**2).mean(1); t=pd.qcut(size2,3,labels=False); r=np.random.default_rng(2)
    ids=pd.factorize(J.batter)[0]; G=[np.where(ids==i)[0] for i in range(ids.max()+1)]; print('pairs',len(J),'hitters',len(G),'| size of change, least / middle / most third: '+' '.join('%.2f'%np.sqrt(size2[t==i].mean()) for i in range(3)))
    for o in ['batspeed','attack','whiff','ev','xwoba']:
        ok=(J[o].notna()&J[o+'1'].notna()).values; yy=(J[o+'1']-J[o]).values.astype(float); A=np.column_stack([Z,np.ones(len(J)),J[o],J.age-28,pd.get_dummies(J.y).values[:,1:]]).astype(float); inv=(1/J.n+1/J.n1).values*100
        def slope(ix,keep=False):
            b=np.linalg.lstsq(A[ix],yy[ix],rcond=None)[0]; e=yy[ix]-A[ix]@b; s=np.linalg.lstsq(np.column_stack([size2[ix],np.ones(len(ix)),inv[ix]]),e**2,rcond=None)[0][0]; return (s,e) if keep else s
        full=np.where(ok)[0]; s,e=slope(full,True); bs=np.array([slope((lambda q:q[ok[q]])(np.concatenate([G[i] for i in r.integers(0,len(G),len(G))]))) for _ in range(600)]); se=bs.std(); root=lambda v:np.sign(v)*abs(v)**.5
        print(f'{o:9} spread of the change, least/middle/most changed: '+' '.join('%.2f'%e[t[full]==i].std() for i in range(3)),f'| slope {s:+.2f} se {se:.2f} ({s/se:+.1f}) -> a typical change helps or hurts by {root(s):.2f}, could hide up to {root(max(0,s+2*se)):.2f}; between hitters {M[o].std():.1f}')
