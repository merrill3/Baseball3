# 7b2t: MLB's plays for the bench. Flies: every pair (lead, man behind) as r24-07b2r7/behind.py counts them. Singles: first and second taken, an outfielder has it, from r24-07b2r4/prep61.py's rows.
#   Writes /root/w9/t657/: cov.pkl (what was there before anybody ran, all three years), out2425.pkl (what happened, 2024 and 2025), out2026.pkl (what happened in 2026: opened once, by judge.py). Prints counts of rows and the hashes only.   python3 -I -W ignore prep657.py
import sys,os,io,glob,contextlib,re,hashlib,unicodedata; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-07b2r7']
import pandas as pd,numpy as np,behind
D='/root/w9/t657/'; os.makedirs(D,exist_ok=True); K=pd.read_pickle('/root/w9/k.pkl'); m=pd.read_pickle('/root/w9/m.pkl')
# flies
R=behind.R[~behind.R.off.astype(bool)].reset_index(drop=True); b=m.drop_duplicates('ab').set_index('ab'); a=K[K.kind.isin(['f3h','f2t','f12'])].drop_duplicates('ab').set_index('ab')
R['L']=(R.ab.map(b.stand)=='L')*1.; R['hd']=R.ab.map(b.hit_distance_sc); R['arm']=R.ab.map(a.arm); R['occ']=R.ab.map(b.occ).astype(int); R['pos']=R.pos.astype(int); R['outs']=R.outs.astype(int); R['frm']=R.st.map({'2nd & 3rd':2,'full, from 2nd':2,'full, from 1st':1,'1st & 3rd':1,'1st & 2nd':1}); R['id']=R.ab*10+R.frm
print('flies, pairs',len(R),'no arm',R.arm.isna().sum(),'no place',R.p.isna().sum(),'no speed',R.v.isna().sum(),R.vl.isna().sum()); R=R[R.p.notna()&R.la.notna()].copy(); R['v']=R.v.fillna(27.); R['vl']=R.vl.fillna(27.); R['arm']=R.arm.fillna(R.pos.map({7:86.6,8:87.,9:89.}))
CF='id ab y st frm occ outs inning diff pos p far hd la L arm v vl'.split()
# singles
S=K[(K.kind=='s2h')&(K.occ&1==1)].copy(); E=m[m.frm==1].set_index('ab'); S['e1']=S.ab.map(E.end); S['ob1']=S.ab.map(E.ob); S['v1']=S.ab.map(E.v).fillna(27.); S['e2']=S['end']; S['ob2']=S.ob
bare=lambda t:''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c)); nn=pd.concat([pd.read_csv(f,usecols=['batter','player_name']) for f in glob.glob('/root/w/bip/bip-*.csv')]).drop_duplicates('batter').set_index('batter').player_name; nm=E.batter.map(nn).map(lambda s:bare(' '.join(reversed([q.strip() for q in s.split(',',1)])))).to_dict(); ds=E.des.to_dict()
def bat(ab):   # the batter's end, from the words: 1, 2, 3; 0 out on the bases
    t=ds.get(ab); n=nm.get(ab)
    if t is None: return np.nan
    x=re.findall(re.escape(n)+r' (to (?:2nd|3rd)|scores|out at (?:1st|2nd|3rd|home))',t); 
    if not x: return 1
    return 0 if x[-1].startswith('out') else 4 if x[-1]=='scores' else int(x[-1][3])
S['eb']=S.ab.map(bat); S=S[(S.e1>=0)&(S.e2>=0)].copy(); S['id']=S.ab; print('singles, first and second taken',len(S),'full count, two out',int(S.full.sum()))
CS='id ab y occ outs inning diff pos p far ev la L arm v v1 vb full'.split()
F1,F2=R[CF],S[CS]; O1,O2=R[['id','y','lead','go','bout','lo']],S[['id','y','e1','ob1','e2','ob2','eb']]
pd.to_pickle((F1,F2),D+'cov.pkl')
for n,k in (('out2425',lambda d:d.y<2026),('out2026',lambda d:d.y==2026)):
    o=(O1[k(O1)].reset_index(drop=True),O2[k(O2)].reset_index(drop=True)); pd.to_pickle(o,D+n+'.pkl'); s=''.join(q.to_csv(index=False,float_format='%.6g') for q in o); print('%s: %d pairs, %d singles, sha256 of the rows as text %s; of the file %s'%(n,len(o[0]),len(o[1]),hashlib.sha256(s.encode()).hexdigest()[:16],hashlib.sha256(open(D+n+'.pkl','rb').read()).hexdigest()[:16]))
