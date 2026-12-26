# Our doubles and triples less those of MLB hitters on the same balls, launch by speed by side (state.md 521).   SCR=.. python3 cross25.py DIR,DIR
import sys; sys.path.insert(0,'tools/lib/audit/r24-04b25'); from read25 import *; from scipy.spatial import cKDTree
b=balls('balls'); G=2*b.game_pk.nunique(); L=sys.argv[1]; o=seasons(L); g=2*sum(pd.concat([pd.read_csv(p,sep='\t',usecols=['game_pk','home_team']) for p in glob.glob(x+'/pitches-*')]).query("home_team not in ('MTL','NM')").game_pk.nunique() for x in L.split(','))
o=o[(o.pull.abs()<=55)&o.la.notna()].copy(); o['pull']=o.pull.clip(-44.6,44.6); X=lambda d:np.c_[d.ev,d.la*1.2,d.pull*.5]; r=cKDTree(X(b)).query(X(o),k=15,workers=4)[1]; k=b.k.values
for j in(1,2,3,4): o['m%d'%j]=(k[r]==j).mean(1)
o['e']=pd.cut(o.ev,[0,80,90,95,100,105,130],right=False); o['l']=pd.cut(o.la,[-90,0,10,15,20,25,30,40,91],right=False); o['s']=pd.cut(o.pull,[-45,-40,-30,-15,0,15,30,40,45.1],right=False)
pd.set_option('display.width',200)
for a,c in(('l','e'),('s','l'),('s','e')):
  for j in(2,3):
    print(a,c,{2:'doubles',3:'triples'}[j],'field gap ours - MLB on our balls, 1000ths a team-game'); print((o.assign(d=(o.k==j)*1.-o['m%d'%j]).pivot_table(index=a,columns=c,values='d',aggfunc='sum',observed=False)/g*1000).round(0).astype(int).to_string())
