# 7b2y: which words and which codes an error is written with (stripped phrases, counts of three years).   python3 -I -W ignore phrases645.py > out/phrases.txt
import pandas as pd,re
b=pd.read_pickle('/root/w/m645.pkl'); b=b[~b.bunt]; q=b.t.str.findall(r'(?:reaches on an? )?(?:[a-z]+ )?(?:[a-z]+ )?error(?: by <\w+>)?').explode().dropna().str.replace(r'<\w+>','<pos>',regex=True); print(q.value_counts().head(25).to_string())
r=b[b.ev.fillna('').str.contains(r'E\d')]; print('\nplays with an error in the codes',len(r),' in the words',b.t.str.contains('error').sum(),' in both',(r.t.str.contains('error')).sum())
f=lambda e:re.sub(r'\d','#',re.sub(r'/(?:[A-Z]{1,2}\d*[A-Z]*[+\-]?|\d+\w*)','',e.split('.')[0].replace('/TH','~TH')))
print(r.ev.map(f).value_counts().head(30).to_string()); a=r.ev.str.findall(r'\(([^()]*E\d[^()]*)\)').explode().dropna().str.replace(r'\d','#',regex=True).str.replace('#+E','nE',regex=True); print('\ninside an advance'); print(a.value_counts().head(20).to_string())
