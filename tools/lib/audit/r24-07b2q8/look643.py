# 7b2q8 part 2b, read only: MLB's looks read again with the ask .12 and its spread held at each value (../r24-07b2q7/look642.py's reader). Needs H641.pkl and m641.pkl. Writes /root/w/look643.pkl.   python3 -I -W ignore look643.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2q7'); from look642 import *
if __name__=='__main__':
    H=pd.read_pickle('/root/w/H641.pkl'); X=H[H.occ==2].copy(); X['deg']=deg(X.wx,X.wy); m=pd.read_pickle('/root/w/m641.pkl'); m=m[(m.occ==2)&m.f.notna()].copy(); m['deg']=deg(m.wx,m.wy)
    with Pool(4) as p: Q=dict(p.map(job,[(s,m,X,{'ask':.12,'sd':s},None) for s in (.02,.1,.2,.3,.4,.551)],1))
    pd.to_pickle({s:(q['t'],q['mis'],q['df']) for s,q in Q.items()},'/root/w/look643.pkl')
