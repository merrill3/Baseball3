# 7b2h3 (563): the reach gate (third, short, second; 66 cells, 6 may be past 8) read draw by draw: each of the three draws alone (the gate as 557 wrote it), and the three together with the floor of 50 plays a cell kept at 50 and raised to 150 to match; the same by draw for the other gates.   python3 -W ignore reach3.py NAME-3 .. [YEARS=2026]
from judge import *
def cnt(O,lo=50):
    n=0
    for p in (5,6,4):
        for e in MPH: a,k=RA[(p,e[0])]; c,j=reach(O,p,e); n+=int(((c-a)[(k>=50)&(j>=lo)].abs()>8).sum())
    return n
def one(n):
    d=ours(n); k=pd.Series(np.fromfile('/root/w/t/%s.f32'%n,'f4').reshape(-1,28)[:,0]); d['dr']=k.groupby(k).cumcount().values[d.index]; d['outs']=np.where(d.b>0,(d.i+d.dr)%3,0); O=asked(d); r=[]
    m=[meas(d[d.dr==t]) for t in range(3)]; g=lambda f:' '.join('%+.1f'%f(x) for x in m)
    return '%-7s each draw %s | together, floor 50: %d, floor 150: %d || by draw: through of 1,000 %s; steep %s; hits at -25 %s, at -10 %s; worst step of who has it %s; of hits he has, 60 up %s; of double plays %s'%(n,' '.join(str(cnt(O[O.dr==t])) for t in range(3)),cnt(O),cnt(O,150),g(lambda x:x['tot']-M['tot']),g(lambda x:x['steep']-M['steep']),g(lambda x:x['la'][0]-M['la'][0]),g(lambda x:x['la'][1]-M['la'][1]),g(lambda x:abs(D(x,'who')).max()),g(lambda x:abs(D(x,'hi'))[1:].max()),g(lambda x:abs(D(x,'dp')).max()))
M=meas(mm); D=lambda o,k:np.array(o[k])-np.array(M[k])
if __name__=='__main__':
    with mp.Pool(4) as p: print(Y); print('\n'.join(p.imap(one,N)))
