# 7b2g1e part 3: how much of this pitcher's hand the hitter sees (share of all pitches he saw that year, his side), as a cause of the place. Learned INSIDE a side of hitters only (own hand less other hand, hitters who see more of it against hitters who see less), then: does it tell the gap BETWEEN right- and left-handed hitters? And the same hitter from one year to the next.   python3 -W ignore hand.py
from grid import *
L0=pd.read_pickle('/root/w/lead.pkl'); d=L0[(L0.bat_speed>=60)&(L0.c>0)].copy(); d['same']=d.same.astype(bool); a=pd.read_pickle('/root/w/setfor.pkl')[['batter','stand','p_throws','game_year']]; a['yr']=a.game_year.astype(int); a['id']=a.batter.astype('i8')*2+(a.stand=='R'); a['o']=(a.stand==a.p_throws); d['yr']=d.yr.astype(int)
fy=a.groupby(['id','yr']).o.mean(); ny=a.groupby(['id','yr']).size(); d['fs']=fy.reindex(pd.MultiIndex.from_arrays([d.id,d.yr])).values; d['sh']=np.where(d.same,d.fs,1-d.fs); lg=a.groupby('stand').o.mean(); print('own hand, share of pitches seen:',lg.round(3).to_dict(),'| hitters 10 50 90, right',T(np.quantile(fy[fy.index.get_level_values(0)%2==1][ny>=600],[.1,.5,.9]),'%.2f'),'left',T(np.quantile(fy[fy.index.get_level_values(0)%2==0][ny>=600],[.1,.5,.9]),'%.2f'))
def run(d,yr=False,B=60,seed=1):
    d=d[d.groupby('id').v.transform('size')>=60]; V=lambda c:d[c].values.astype(float); sl=np.clip((V('gap')-1.5)/5,0,1); two=lambda x:np.column_stack([x*(1-sl),x*sl]); cnt=np.column_stack([((d.strikes==s)&(d.balls==b))*1. for s in range(3) for b in range(4)][1:]); kd=np.column_stack([(d.k==k)*1. for k in range(1,6)]); sm=d.same.values*1.; R=d.R.values*1.
    X=np.column_stack([S(V('gap'),12),V('v'),two(V('ins')),two(V('z')),two(V('ins')**2),two(V('z')**2),cnt,two(V('rise')),two(V('tow')),two(V('rs')),kd]); g=pd.factorize(d.id.astype(str)+d.yr.astype(str) if yr else d.id)[0]; n=np.bincount(g); dm=lambda M:M-np.column_stack([np.bincount(g,M[:,j])/n for j in range(M.shape[1])])[g]
    y=dm(V('front')[:,None])[:,0]; sh=two(V('sh')); o={}
    def solve(Z):
        M=dm(np.column_stack([X,Z])); G=M.T@M; 
        # clusters: hitter sums, for redrawing hitters
        b=np.linalg.solve(G+1e-6*np.eye(len(G)),M.T@y); e=y-M@b; h=pd.factorize(d.id)[0]; U=np.zeros((h.max()+1,M.shape[1])); np.add.at(U,h,M*e[:,None]); I=np.linalg.inv(G+1e-6*np.eye(len(G))); C=I@(U.T@U)@I; k=X.shape[1]; return b[k:],np.sqrt(np.diag(C))[k:]
    s1=np.column_stack([two(sm),two(sm*R)]); b,s=solve(s1); o['no share: own hand less other: left near, slow; right less left near, slow']=(b,s)
    b,s=solve(np.column_stack([two(sm*R),two(sm),sh])); o['share learned inside a side; right less left; left; share (near, slow)']=(b,s)
    b,s=solve(np.column_stack([two(sm),sh])); o['share alone tells the sides apart: own hand; share (near, slow)']=(b,s)
    return o
for l,Y in (('2024 and 2025',(2024,2025)),('2026',(2026,)),('all three years',(2024,2025,2026))):
    print('##',l); [print('   %-78s %s'%(k,'  '.join('%+.2f (%.2f)'%(x,y) for x,y in zip(b,s)))) for k,(b,s) in run(d[d.yr.isin(Y)],yr=len(Y)==3).items()]
# one hitter from year to year: his own-hand effect against his share that year
t=d[d.groupby(['id','yr']).v.transform('size')>=60].copy(); V=lambda c:t[c].values.astype(float); sl=np.clip((V('gap')-1.5)/5,0,1); two=lambda x:np.column_stack([x*(1-sl),x*sl]); X=np.column_stack([S(V('gap'),12),V('v'),two(V('ins')),two(V('z')),two(V('rise')),two(V('tow')),two(V('rs')),np.column_stack([(t.k==k)*1. for k in range(1,6)]),V('sh')]); u=t.id.astype(str)+t.yr.astype(str); w=t.id.astype(str)+t.same.astype(str)
A,yy=X,V('front')[:,None]
for _ in range(25):
    for key in (u,w): g=pd.factorize(key)[0]; n=np.bincount(g); f=lambda M:M-np.column_stack([np.bincount(g,M[:,j])/n for j in range(M.shape[1])])[g]; A,yy=f(A),f(yy)
b=np.linalg.lstsq(A,yy[:,0],rcond=None)[0]; e=yy[:,0]-A@b; h=pd.factorize(t.id)[0]; I=np.linalg.inv(A.T@A+1e-6*np.eye(A.shape[1])); U=np.zeros((h.max()+1,A.shape[1])); np.add.at(U,h,A*e[:,None]); print('one hitter against himself in another year, a whole share more: %+.2f (%.2f) in; his share moves %.3f (sd) from year to year'%(b[-1],np.sqrt((I@(U.T@U)@I)[-1,-1]),np.std(A[:,-1])))
