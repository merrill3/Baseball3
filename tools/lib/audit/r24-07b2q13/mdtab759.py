# 7b2q13: the report's tables, cut from out/read.txt (so no number is copied by hand).   python3 -I -B mdtab759.py free|deliv
import re,sys,os; T=open(os.path.dirname(os.path.abspath(__file__))+'/out/read.txt').read(); k=sys.argv[1]; i=T.index('THE FREE ROWS'); j=T.index('THE DELIVERED ROWS'); S=T[i:j] if k=='free' else T[j:T.index('A SOUND BUILD')]
B={}; a=None
for l in S.split('\n'):
    m=re.match(r' (\w+) \| loaded plays',l)
    if m: a=m[1]; B[a]=[]; continue
    m=re.match(r'  (.+?)\s+MLB\s+([\d.]+) \(\s*([\d.]+)\) \[.*?\](?: of \d+)? \|\s+([\d.]+) \(\s*([\d.]+)\) \[(.*?)\] \| ([+-][\d.]+)',l)
    if m and a: B[a].append(m.groups())
print('| | MLB | `joined4` | Candidate | Gap in errors |\n|---|---|---|---|---|'); last=''
for r,o in zip(B['plan759'],B['joined4']):
    n=r[0]; n=n if not n.startswith(' ') else last.rsplit(', ',1)[0]+', '+n.strip(); last=n; z=abs(float(r[6])); b='**' if z>2 else ''; print('| %s%s%s | %s (%s) | %s | %s (%s) [%s] | %s%s%s |'%(b,n.strip(),b,r[1],r[2],o[3],r[3],r[4],' '.join(r[5].split()),b,r[6],b))
