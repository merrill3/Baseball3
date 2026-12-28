# 7b2g1e part 3: the PLACE by kind and hand pair, touched swings, inside one hitter (so the same hitters against both hands): what a lead learned only inside the 24 cells takes out between them. Inches in front; + farther out. Slow and near-fastball pitches may differ, so every lead has a slope by gap.   python3 -W ignore where.py [2026]
from grid import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); L0=pd.read_pickle('/root/w/lead.pkl'); d=L0[(L0.c>0)&L0.yr.isin(Y)&(L0.bat_speed>=60)].copy(); r=pd.read_pickle('/root/w/rel.pkl')[['game_pk','at_bat_number','pitch_number','release_pos_z']]
J=['game_pk','at_bat_number','pitch_number']; r[J]=r[J].astype('i4'); d=d.merge(r.rename(columns={'release_pos_z':'rz'}),on=J,how='left') if 'rz' not in d else d; d=d[d.rz.notna()]; d['same']=d.same.astype(bool); d=d[d.groupby('id').v.transform('size')>=60]; d['cell']=(d.k*4+(~d.R)*2+(~d.same)*1).astype(int)
g=pd.factorize(d.id)[0]; n=np.bincount(g); dm=lambda X:X-np.column_stack([np.bincount(g,X[:,j])/n for j in range(X.shape[1])])[g]; V=lambda c:d[c].values.astype(float); sl=np.clip((V('gap')-1.5)/5,0,1); two=lambda x:np.column_stack([x*(1-sl),x*sl]); C=np.column_stack([(d.cell==j)*1. for j in range(24)]); w=np.bincount(d.cell,minlength=24)/len(d); PR=['RvR','RvL','LvL','LvR']
cnt=np.column_stack([((d.strikes==s)&(d.balls==b))*1. for s in range(3) for b in range(4)][1:]); base=np.column_stack([S(V('gap'),12),V('v'),two(V('ins')),two(V('z')),two(V('ins')**2),two(V('z')**2),cnt]); y=dm(V('front')[:,None])[:,0]
def test(n0,X,show=False):
    M=np.column_stack([dm(base),dm(C)]+([dm(X)] if X is not None else [])); b=np.linalg.lstsq(M,y,rcond=None)[0]; c=b[base.shape[1]:base.shape[1]+24]
    for h in (0,1): m=HL==h; c[m]-=(c[m]*w[m]).sum()/w[m].sum()
    own=[(c[np.arange(24)%4==p]*w[np.arange(24)%4==p]).sum()/w[np.arange(24)%4==p].sum() for p in range(4)]; print('%-58s cells apart %.2f | by pair %s | slopes %s'%(n0,np.sqrt((w*c*c).sum()),' '.join('%s %+.2f'%(PR[p],own[p]) for p in range(4)),T(b[base.shape[1]+24:][:6],'%+.2f') if X is not None and X.shape[1]<=6 else ''),flush=True)
    if show: [print('      %-10s %s'%(KD[k],'  '.join('%s %+.2f'%(PR[p],c[k*4+p]) for p in range(4)))) for k in range(6)]
print('##',Y,len(d)); lf=(~d.R).values*1.; arm=np.degrees(np.arctan2(V('rz')-5.2,np.abs(V('release_pos_x')))); R,W_,U=V('rise'),V('tow'),V('rs')
test('nothing',None,True); E=[two(R),two(W_),two(U)]; test('rise',two(R)); test('break toward him',two(W_)); test('release side',two(U)); test('the point\'s three: rise, break, release side',np.column_stack(E),True); test('... each its own for left-handed hitters',np.column_stack(E+[x*lf[:,None] for x in E]),True)
X3=np.column_stack(E)
for l,x in (('arm angle',arm),('arm angle, steps',S(arm,8)),('release height',V('rz')),('release side, steps',S(U,10)),('break, steps',S(W_,10)),('rise, steps',S(R,10)),('angle across at the plate',V('hin')),('angle across, steps',S(V('hin'),10)),('angle down',V('vaa')),('break x inside',W_*V('ins')),('rise x height',R*V('z')),('angle across x inside',V('hin')*V('ins')),('release side x inside',U*V('ins')),('break x rise',W_*R/10),('surprise',V('sur')),('kind just seen',V('same1')),('times seen it',V('seen')),('how far it has to come round: |release side| own side',np.clip(U,0,None))): test('... and '+l,np.column_stack([X3,x if x.ndim>1 else two(x)]))
test('... and all of them',np.column_stack([X3,S(arm,8),S(U,10),S(W_,10),S(R,10),S(V('hin'),10),two(V('vaa')),two(W_*V('ins')),two(R*V('z')),two(U*V('ins')),two(W_*R/10)]),True)
# which left-handed hitters: the split by how often he faces left-handers
f=d.groupby('id').same.mean(); d['fs']=d.id.map(f)
for s0,n0 in ((False,'left'),(True,'right')):
    q=d[(d.R==s0)]; M=np.column_stack([base,X3])[(d.R==s0).values]; 
    for lo,hi in ((0,.18),(.18,.28),(.28,.6),(.6,1.)):
        m=((q.fs>=lo)&(q.fs<hi)).values
        if m.sum()<8000: continue
        x=q[m]; gg=pd.factorize(x.id)[0]; nn=np.bincount(gg); dd=lambda X:X-np.column_stack([np.bincount(gg,X[:,j])/nn for j in range(X.shape[1])])[gg]; o=[]
        for sv,lab in (((x.gap<=3).values,'near'),((x.gap>3).values,'slow')): z=np.column_stack([M[m],x.same.values*sv*1.,x.same.values*~sv*1.]); b=np.linalg.lstsq(dd(z),dd(x.front.values.astype(float)[:,None])[:,0],rcond=None)[0]; o.append('%s %+.2f'%(lab,b[-2]))
        print('  %s hitters who face their own hand %.0f to %.0f%%: %d hitters, own hand less other, held as the point has it: %s in'%(n0,100*lo,100*hi,x.id.nunique(),', '.join(o)))
