# 7b2x: what each count is made of. Reads /root/w/m644.pkl, writes /root/w/c644.pkl (a row a caught ball: kind, zone, who doubled off).   python3 -I -W ignore base644.py > out/base.txt
import pandas as pd,numpy as np,re
a=pd.read_pickle('/root/w/m644.pkl'); e=a.ev.fillna('').str.replace(r'[!?#]','',regex=True)
bunt=e.str.contains(r'/B[GPLF]?(?:\d|/|\.|$|-|S|\+)')|e.str.contains('/SH')|a.t.str.contains(r'\bbunt')
V=a.t.str.extract(r'\b(lines|flies|pops|sacrifice fly)\b')[0]; out=a.t.str.contains(r'\b(?:lines|flies|pops) (?:out|into)|out on a sacrifice fly',regex=True)
print('rows',len(a),'bunts out',int((out&bunt).sum())); print('not caught (a force out in the words; the batter reached)',int((out&~bunt&((a.bend!=0)&a.bend.notna()|a.t.str.contains('force out'))).sum())); out=out&~((a.bend!=0)&a.bend.notna()|a.t.str.contains('force out')); a=a[out&~bunt].copy(); V=V[a.index]; e=e[a.index]
a['kind']=V.map({'lines':'liner','flies':'fly','pops':'pop','sacrifice fly':'fly'})
# who caught it: the first position the words name after "to" (or, in a double play, the first named)
a['who']=a.t.str.extract(r'<(\w+)>')[0]; a['rk']=e.str.extract(r'/(?:FL/|SF/|FDP/|[LFP]?[GBU]?DP/|TP/)*([LFP])')[0]
a['first']=e.str.extract(r'^(\d)')[0].map(dict(zip('123456789','P C 1B 2B 3B SS LF CF RF'.split())))
print('who by words and code agree',(a.who==a['first'])[a['first'].notna()].mean().round(4)); a['of']=a.who.isin(['LF','CF','RF'])
for b in (1,2,3):
    on=a['on_%db'%b].notna(); d=a.t.str.contains(r'\{%d\} (?:doubled off|out at b%d)'%(b,b)); a['on%d'%b]=on; a['d%d'%b]=d
    # the codes: put out on the play at the base he stood on
    def rc(r):
        ev=r.ev if isinstance(r.ev,str) else ''; ends=r.ends if isinstance(r.ends,dict) else {}
        if ends.get(b)!=0: return 0
        if re.search(r'%dX([123H])'%b,ev): return 1 if re.search(r'%dX%d'%(b,b),ev) else 2
        return 1 if re.search(r'\(%d\)'%b,ev.split('/')[0]) else 3
    a['c%d'%b]=a.apply(rc,axis=1); a['x%d'%b]=a['e%d'%b]==0
print('caught balls, on, under two out',len(a),a.groupby('y').size().to_dict())
for b in (1,2,3):
    print('off',b,'| words doubled off',a[a['d%d'%b]].groupby('y').size().to_dict(),'| codes at his own base',a[a['c%d'%b]==1].groupby('y').size().to_dict(),'| both',int((a['d%d'%b]&(a['c%d'%b]==1)).sum()),'words only',int((a['d%d'%b]&(a['c%d'%b]!=1)).sum()),'codes only',int((~a['d%d'%b]&(a['c%d'%b]==1)).sum()),'| out going on (codes)',int((a['c%d'%b]==2).sum()))
    q=a[a['d%d'%b]!=(a['c%d'%b]==1)]; print('   differ, words stripped:',(q.t.str.replace(r'<\w+>','<>',regex=True).str.slice(0,110)+' | '+q.ev.fillna('-')).head(9).tolist())
a['go']=a.pit.fillna('').astype(str).str.contains(r'>[*]?[XY]$')
a['D']=a.d1|a.d2|a.d3
K=pd.crosstab(a[a.D].kind+np.where(a[a.D].of,' OF',' INF'),a[a.D].y); print(K)
z=np.where(a.launch_angle.isna(),'none',np.where(a.launch_angle<10,'<10',np.where(a.launch_angle<25,'10-25',np.where(a.launch_angle<=50,'25-50','>50')))); a['z']=z
print('\nthe three names, doubled-off plays, then all: words by angle'); g=a.kind+np.where(a.of,' OF',' INF')
print(pd.crosstab(g[a.D],a.z[a.D])); print(pd.crosstab(g,a.z)); print(pd.crosstab(g,a.bb_type)); print('code letter',pd.crosstab(g,a.rk.fillna('-')))
a.to_pickle('/root/w/c644.pkl')
