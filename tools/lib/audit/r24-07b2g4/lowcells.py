# 7b2g4: r24-07b2g2/lowfix.py again, with the cell each out is in kept (cx, cy): writes /root/w/g4-low.pkl.   python3 -I -W ignore lowcells.py
import os; s=open(os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2a2/low.py').read(); i=s.index("    m=pd.read_pickle('/root/w/m.pkl')"); s=s[:i]+"    b[['game_pk','at_bat_number','stand','pos','hit','how','p','q','cx','cy','launch_speed','hc_x','hc_y']].to_pickle('/root/w/g4-low.pkl'); print(len(b),b.how.value_counts().to_dict())\n    x=b[(b.launch_angle<10)&(b.launch_speed>=85)&(b.how>0)]; print('written less put right, right field plus, middle:',{(S,int(p)):round((g.p-g.q).median(),1) for (S,p),g in x.groupby(['stand','pos'])})\n"
import numpy as np
class cKDTree:   # no scipy here: the same five nearest, counted out
    def __init__(o,A): o.A=np.asarray(A,'f4')
    def query(o,B,k=5):
        B=np.asarray(B,'f4'); R=[]
        for i in range(0,len(B),500): D=((B[i:i+500,None,:]-o.A[None])**2).sum(2); n=np.argpartition(D,k,1)[:,:k]; R.append(np.take_along_axis(n,np.argsort(np.take_along_axis(D,n,1),1),1))
        return None,np.concatenate(R)
s=s.replace('from scipy.spatial import cKDTree','')
exec(compile(s,'low','exec'))
