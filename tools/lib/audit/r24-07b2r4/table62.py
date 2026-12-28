# 7b2r4 (561), part 1, whole: table61.py's table on 12 tosses with the hit's own weight (same_event), our clocks as they stand (P0). Also the ball in front of him or behind, at the same seconds.   python3 -W ignore table62.py
s=open('table61.py').read().split('\n'); s=[l for l in s if not l.startswith('#')]
s='\n'.join(s).replace("q=plays(); q['m']=spare(q); q=q.dropna(subset=['m']); q.to_pickle('/root/w9/q.pkl');","q=pd.read_pickle('/root/w9/q.pkl');").replace("[('slow, under 26'","([('in front, second to home',(x.la<10)&(x.dirr<5)&((x.occ.fillna(0).astype(int)&1)==0)),('behind him',(x.la<10)&(x.dirr>=5))] if k=='s2h' else [])+[('slow, under 26'")
exec(s)
