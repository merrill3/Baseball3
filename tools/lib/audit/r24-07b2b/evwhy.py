# 7b2b: why the exit speed of fair balls reads worse: by launch, and with one part at a time put right.   python3 evwhy.py NAME=DIR,DIR ..
from read7b import *; EV4=np.arange(40,120,4.); B=[-91,-25,-10,10,25,50,91]
def fair(ps):
    with Pool(4) as P: d=pd.concat(P.map(one,ps),ignore_index=True)
    d=d[(d.inplay==1)&(d.bunt!=1)&d.launch_speed.notna()&d.launch_angle.notna()]; return np.array([H(d.launch_speed[(d.launch_angle>=a)&(d.launch_angle<b)],EV4) for a,b in zip(B,B[1:])])/len(d)
tv=lambda a,b:50*np.abs(a-b).sum()
if __name__=='__main__':
    M=fair(sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*'))); m=M.sum(0); w=M.sum(1); print('launch from          '+' '.join('%6d'%b for b in B[:-1])); print('MLB   share %        '+' '.join('%6.1f'%x for x in w*100)); mid=EV4[:-1]+2; print('      mean mph       '+' '.join('%6.1f'%x for x in (M*mid).sum(1)/w))
    for a in sys.argv[1:]:
        n,x=a.split('='); h=fair([p for v in x.split(',') for p in sorted(glob.glob(v+'/pitches-*'))]); u=h.sum(1); print('%-5s share %%        '%n+' '.join('%6.1f'%x for x in u*100)); print('      mean mph       '+' '.join('%6.1f'%x for x in (h*mid).sum(1)/u)); print('      speed wrong    '+' '.join('%6.1f'%tv(h[i]/u[i],M[i]/w[i]) for i in range(6)))
        s=h.sum(0); MIX=(h/u[:,None]*w[:,None]).sum(0); E_=(M/w[:,None]*u[:,None]).sum(0); st=h.copy(); st[[0,5]]=M[[0,5]]/w[[0,5],None]*u[[0,5],None]; pu=h.copy(); pu[5]=M[5]/w[5]*u[5]
        print('      all speeds wrong %.1f | with MLB\'s share of each launch %.1f | with MLB\'s speeds at each launch %.1f | at the two ends only %.1f | pop-ups only %.1f'%(tv(s,m),tv(MIX,m),tv(E_,m),tv(st.sum(0),m),tv(pu.sum(0),m)))
