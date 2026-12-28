# 7b2g1f part 1: which hold makes right- and left-handed hitters' own-hand gap differ in every kind. Same swings (touched, 60 mph up), hitter held; one hold added at a time. Gap = right-handed hitters' own less other, minus left-handed hitters', inches out in front, error by hitters. "Alone": each kind its own fit; "pooled": one fit for all kinds, slopes shared (558's way), near and slow apart.   python3 -W ignore holds.py [2026]
import os,sys; os.chdir('../r24-07b2g1e'); sys.path.insert(0,'.'); import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from grid import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); d=pd.read_pickle('/root/w/lead.pkl'); d=d[d.yr.isin(Y)&(d.bat_speed>=60)&(d.c>0)].copy(); d['same']=d.same.astype(bool); d=d.reset_index(drop=True)
fy=pd.read_pickle('/root/w/setfor.pkl')[['batter','stand','p_throws','game_year']]; fy['id']=fy.batter.astype('i8')*2+(fy.stand=='R'); fy['o']=fy.stand==fy.p_throws; fs=fy.groupby(['id','game_year']).o.mean(); fs.index=fs.index.set_levels(fs.index.levels[1].astype(int),level=1); x=fs.reindex(pd.MultiIndex.from_arrays([d.id,d.yr.astype(int)])).values; d['sh']=np.where(d.same,x,1-x)
KN=['FF','SI','FC','SL','CU','CH']
def fit(d,cols,pooled):
    V=lambda c:d[c].values.astype(float); sl=np.clip((V('gap')-1.5)/5,0,1); two=(lambda x:np.column_stack([x*(1-sl),x*sl])) if pooled else (lambda x:x[:,None]); P=[two(V('ins')),two(V('ins')**2),two(V('z')),two(V('z')**2)] if 'place' in cols else []
    if 'gap' in cols: P.append(S(V('gap'),12 if pooled else 6))
    if 'v' in cols: P.append(V('v')[:,None])
    for c in ('rise','tow','rs','sh','hin'):
        if c in cols: P.append(two(V(c)))
    if 'side' in cols: P+= [two(V('ins')*d.R),two(V('ins')**2*d.R)]
    if 'cnt' in cols: P.append(np.column_stack([((d.strikes==s)&(d.balls==b))*1. for s in range(3) for b in range(4)][1:]))
    ks=range(6) if pooled else [int(d.k.iloc[0])]; O=[]
    for k in ks:
        for R in (True,False): O.append(((d.k==k)&(d.R==R)&d.same).values*1.)
        if pooled and k: P+=[(((d.k==k)&(d.R==R)).values*1.)[:,None] for R in (True,False)]
    X=np.column_stack(P+[np.column_stack(O)]); g=pd.factorize(d.id)[0]; n=np.bincount(g); dm=lambda M:M-np.column_stack([np.bincount(g,M[:,j])/n for j in range(M.shape[1])])[g]
    M=dm(X); y=dm(V('front')[:,None])[:,0]; I=np.linalg.pinv(M.T@M); b=I@(M.T@y); e=y-M@b; U=np.zeros((g.max()+1,M.shape[1])); np.add.at(U,g,M*e[:,None]); C=I@(U.T@U)@I; m=len(O); return b[-m:],C[-m:,-m:],b[:-m]
H=[('nothing but the hitter',()),('place',('place',)),('place, speed as thrown',('place','v')),('place, speed against his fastball',('place','gap')),('  and count',('place','gap','cnt')),('  and rise',('place','gap','rise')),('  and break toward the hitter',('place','gap','tow')),('  and release side',('place','gap','rs')),('  and rise, break, release side',('place','gap','rise','tow','rs')),('  and speed as thrown',('place','gap','v')),('558 A: gap, speed, rise, break, release side',('place','gap','v','rise','tow','rs','cnt')),('  and the share of a hand seen',('place','gap','sh')),('  558 A and the share',('place','gap','v','rise','tow','rs','cnt','sh'))]
if __name__=='__main__':
    print('##',Y,len(d),'touched. Release side, ft toward his own side, own hand and other: right',*['%.2f'%d[(d.R==True)&(d.same==s)].rs.mean() for s in (True,False)],'left',*['%.2f'%d[(d.R==False)&(d.same==s)].rs.mean() for s in (True,False)],'| overlap: share of own-hand balls within the other hand\'s 1st to 99th: %.3f'%d[d.same].rs.between(*d[~d.same].rs.quantile([.01,.99])).mean())
    for pooled in (False,True):
        print('-- %s | gap by kind (error); then own less other, right and left hitters'%('POOLED slopes' if pooled else 'EACH KIND ALONE'))
        for l,c in H:
            r=[]
            if pooled: b,C,rest=fit(d,c,True); r=[(b[2*k],b[2*k+1],np.sqrt(C[2*k,2*k]+C[2*k+1,2*k+1]-2*C[2*k,2*k+1])) for k in range(6)]
            else:
                for k in range(6): b,C,rest=fit(d[d.k==k],c,False); r.append((b[0],b[1],np.sqrt(C[0,0]+C[1,1]-2*C[0,1])))
            print('  %-46s %s | R %s | L %s'%(l,'  '.join('%s %+.2f (%.2f)'%(KN[k],r[k][0]-r[k][1],r[k][2]) for k in range(6)),' '.join('%+.1f'%x[0] for x in r),' '.join('%+.1f'%x[1] for x in r)),flush=True)
            if pooled and 'sh' in c:
                P=[4*2,11 if 'gap' in c else 0,1 if 'v' in c else 0]+[2 if q in c else 0 for q in ('rise','tow','rs')]; j=sum(P); print('      a whole share: near %+.2f, slow %+.2f'%tuple(rest[j:j+2]))
