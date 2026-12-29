# 7b2u3: Retrosheet's player code to Savant's number, without the 1.3 GB of balls in play: by club-season and name, used in memory only. Writes /root/w/ids.pkl (codes to numbers, no names); prints counts.   python3 -I -W ignore ids661.py
import pandas as pd,glob,unicodedata,re
def norm(l,f): s=unicodedata.normalize('NFKD','%s %s'%(f,l)).encode('ascii','ignore').decode().lower(); s=re.sub(r"[^a-z ]",'',s); return re.sub(r'\b(jr|sr|ii|iii|iv)\b','',s).replace(' ','')
S=[]
for f in glob.glob('/root/w/sprint-*.csv')+glob.glob('/root/w/sv/run-*-All.csv')+glob.glob('/root/w/sv/pit-*-All.csv')+glob.glob('/root/w/sv/cat-*.csv'):
    d=pd.read_csv(f,encoding='utf-8-sig'); c='last_name, first_name' if 'last_name, first_name' in d else 'player_name'
    for n,i in zip(d[c],d.player_id):
        if isinstance(n,str): a=n.split(',',1) if ',' in n else n.split(' ',1)[::-1]; S.append((norm(a[0],a[1] if len(a)>1 else ''),int(i)))
S=pd.DataFrame(S,columns=['n','s']).drop_duplicates(); one=S.groupby('n').s.nunique(); S=S[S.n.map(one)==1].set_index('n').s
r=pd.concat([pd.read_csv(f,header=None,names='id l f b t tm pos'.split()) for f in glob.glob('/home/user/chadwickbureau/retrosheet/seasons/202[456]/*.ROS')]).drop_duplicates('id'); r['n']=[norm(l,f) for l,f in zip(r.l,r.f)]; dup=r.n.duplicated(keep=False); m=r[~dup].set_index('id').n.map(S).dropna().astype(int)
m.to_pickle('/root/w/ids.pkl'); print('codes',len(r),'joined',len(m),'left out, two of a name: ours',int(dup.sum()),'theirs',int((one>1).sum()))
