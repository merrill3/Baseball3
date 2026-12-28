# 7b2g1f part 3 d and e: (d) sinkers of pitchers who throw them to both sides, each side weighted alike; the same pitcher's sinker less that pitcher's four-seamer (everything about the pitcher held); by pitcher: arm slot, starters; (e) late movement: how far the ball moves from where its spin points.   python3 -W ignore same.py [2026]
from cand import *
import glob
K3=['game_pk','at_bat_number','pitch_number']; R0=pd.read_pickle('/root/w/rel.pkl')[K3+['arm_angle']]; ys=[str(y) for y in Y]
sp=pd.concat([pd.read_csv(f,sep='\t',usecols=K3+['spin_axis','release_spin_rate'],low_memory=False) for y in ys for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-%s-*.tsv.gz'%y))])
for z in (sp,R0,q,d): z[K3]=z[K3].astype('i4')
sp=sp.drop_duplicates(K3)
def twoway(M,ids,it=40):
    fs=[(pd.factorize(i)[0]) for i in ids]; ns=[np.bincount(f) for f in fs]
    for _ in range(it):
        for f,n in zip(fs,ns): M=M-np.column_stack([np.bincount(f,M[:,j])/n for j in range(M.shape[1])])[f]
    return M
q=q.merge(R0,on=K3,how='left').merge(sp,on=K3,how='left')
def lr(z,l,w=None):
    V=lambda c:z[c].values.astype(float); X=np.column_stack([S(V('ins'),8),S(V('z'),8),S(V('gap'),6),V('same'),V('lhp'),V('front')]); w=np.ones(len(z)) if w is None else w; f=pd.factorize(z.id)[0]; n=np.bincount(f,w); X=X-np.column_stack([np.bincount(f,w*X[:,j])/n for j in range(X.shape[1])])[f]; M,y=X[:,:-1],X[:,-1]; I=np.linalg.pinv((M*w[:,None]).T@M); b=I@(M.T@(w*y)); e=y-M@b; h=pd.factorize(z.pitcher)[0]; U=np.zeros((h.max()+1,M.shape[1])); np.add.at(U,h,M*(w*e)[:,None]); s=np.sqrt((I@(U.T@U)@I)[-1,-1]); print('  %-64s LHP less RHP %+.2f (%.2f, pitchers) = gap %+.2f | n %d, left-handers %d'%(l,b[-1],s,2*b[-1],len(z),z[z.lhp==1].pitcher.nunique()),flush=True)
print('##',Y); lr(q,'all')
c=q.groupby(['pitcher','R']).size().unstack().fillna(0); both=c[(c[True]>=40)&(c[False]>=40)].index; z=q[q.pitcher.isin(both)]; lr(z,'pitchers with 40 touched to each side'); w=1/z.groupby(['pitcher','R']).v.transform('size').values; lr(z,'  each pitcher and side alike',w); lr(q[~q.pitcher.isin(both)],'the others (one side mostly)')
for l,m in (('low slot, arm under 32 degrees',q.arm_angle<32),('32 to 42',q.arm_angle.between(32,42)),('42 up',q.arm_angle>=42),('third or less of his pitches to that side sinkers',q.m_si<.33),('more',q.m_si>=.33),('away, side under -.2',q.ins<-.2),('middle',q.ins.between(-.2,.4)),('in, over .4',q.ins>.4),('0 strikes',q.strikes==0),('1',q.strikes==1),('2',q.strikes==2)): lr(q[m],l)
h=[]; ps=q[q.lhp==1].groupby('pitcher').size(); top=ps.sort_values(ascending=False).index[:15]; lr(q[~q.pitcher.isin(top)],'without the 15 left-handers with most')
# e: angle the spin asks for against the angle it moves, hitter's or pitcher's own sign folded by hand
s=q[q.spin_axis.notna()].copy(); L=np.where(s.lhp==1,-1.,1.); mv=np.degrees(np.arctan2(s.pfx_x*L*-1,s.pfx_z))%360; ax=np.where(s.lhp==1,360-s.spin_axis,s.spin_axis)-180; s['late']=((mv-ax+180)%360)-180
print('  late movement, degrees past the spin: RHP %s | LHP %s'%(q5(s[s.lhp==0].late),q5(s[s.lhp==1].late))); q=s; import cand; cand.q=s.reset_index(drop=True); V=lambda c:cand.q[c].values.astype(float); cand.go('sinkers with a spin axis, nothing more',[]); cand.go('(e) late movement',[V('late')/10]); cand.go('    and spin rate, arm slot',[V('late')/10,V('release_spin_rate')/100,np.nan_to_num(V('arm_angle'),nan=38)/10])
# d2: same pitcher's sinker less his four-seamer
t=d[d.k.isin([0,1])].copy(); t['lhp']=(t.R!=t.same)*1.; pc=t.groupby(['pitcher','k']).size().unstack().fillna(0); t=t[t.pitcher.isin(pc[(pc[0]>=40)&(pc[1]>=40)].index)]; s1=(t.k==1).values*1.; V=lambda c:t[c].values.astype(float); B=np.column_stack([S(V('ins'),8),S(V('z'),8),S(V('gap'),6)]); own=V('same')
M=np.column_stack([B,B*s1[:,None],own,own*s1,s1,s1*V('R'),s1*V('lhp'),V('front')])
for l,ids in (('hitter held',(t.id,)),('hitter and pitcher held',(t.id,t.pitcher))):
    A=twoway(M,ids); y=A[:,-1]; A_=A[:,:-1] if len(ids)>1 else np.column_stack([A[:,:-2],twoway(V('lhp')[:,None],ids),A[:,-2]]); I=np.linalg.pinv(A_.T@A_); b=I@(A_.T@y); e=y-A_@b; h=pd.factorize(t.pitcher)[0]; U=np.zeros((h.max()+1,A_.shape[1])); np.add.at(U,h,A_*e[:,None]); print('  (d) sinker less four-seamer, LHP less RHP, %-24s %+.2f (%.2f, pitchers) | n %d, left-handers %d'%(l,b[-1],np.sqrt((I@(U.T@U)@I)[-1,-1]),len(t),t[t.lhp==1].pitcher.nunique()))
