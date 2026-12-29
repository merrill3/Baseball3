# 7b2o part 1: 30 plays of each group, drawn blind, for reading by eye; like ones counted together. python3 -I -W ignore eye.py [n] > /root/w/eye.txt
import pandas as pd,sys,re,importlib.util as iu,os
s=iu.spec_from_file_location('k',os.path.dirname(os.path.abspath(__file__))+'/kinds.py'); k=iu.module_from_spec(s); s.loader.exec_module(k)
x=pd.read_pickle('/root/w/x.pkl'); K=k.kinds(x)
for g in K:
    m=x[K[g]]; q=m.t.sample(min(30,len(m)),random_state=637).map(lambda t:re.sub(r'^\S+ (?:challenged|reviewed)[^:]*: ','(rev) ',t)); print('##',g,len(m)); print('\n'.join('  %d %s'%(c,t[:210]) for t,c in q.value_counts().items()))
