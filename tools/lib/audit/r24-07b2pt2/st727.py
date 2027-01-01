# 7b2pt2 (727), (b): the steal's 30 rows, joined beside e4, with the null pairs.   D=/root/w/r727 python3 -W ignore st727.py      table: out/st-rows.txt
import os,sys; from lib727 import *; os.environ['D']='/root/w/r727'; A4=['e4','e4n','joined','joinedn']; proof('/root/w/r727',ARMS); sys.path.insert(0,M7+'r24-07b2u18'); import lib686
if __name__=='__main__':
    L=json.load(open(M7+'r24-07b2u18/rule684.json')); assert len(L['rows'])==30; N=list(L['rows']); m,em=np.array([L['rows'][k] for k in N]).T; X={}; G={}
    for a in A4: x=lib686.rows30(a,list(S4)); X[a]=tuple(np.array([x[k][:2] for k in N]).T.astype(float))
    with open(H7+'/out/st-rows.txt','w') as f: compare([k.strip() for k in N],X,m,em,PAIRS['st'],f)
