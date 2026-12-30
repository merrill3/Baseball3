import sys; sys.path.insert(0,'.'); exec(open('read15.py').read())
def line(d,what):
    w=d.w.values if 'w' in d else np.ones(len(d)); X=d.h2f.values; Y=100*d[what].values.astype(float); mx=(w*X).sum()/w.sum(); my=(w*Y).sum()/w.sum(); s=(w*(X-mx)**2).sum(); z=(w*(X-mx)*(Y-my)).sum()/s; return z,np.sqrt((w*w*(X-mx)**2*(Y-my-z*(X-mx))**2).sum())/s,my
M=mlb(); M=prep(M[M.man.between(1,6)&M.h2f.notna()]); a,b=ours('t1b'),ours('t1c'); T=prep(pd.concat([touch(a),touch(b)],ignore_index=True))
print('t1b and t1c together (eight seasons\' games) beside MLB: a second slower, hits of 100 (error); level')
S=[('hard, all',lambda d:d.hard&~d.chop),('hard, the four',lambda d:d.hard&~d.chop&(d.man>2)),('soft, the four',lambda d:~d.hard&~d.chop&(d.man>2))]+[('hard, '+n,lambda d,p=p:d.hard&~d.chop&(d.man==p)) for p,n in MEN]+[('soft, '+n,lambda d,p=p:~d.hard&~d.chop&(d.man==p)) for p,n in MEN]+[('hard chop',lambda d:d.hard&d.chop),('soft chop',lambda d:~d.hard&d.chop)]+[('soft chop, '+n,lambda d,p=p:~d.hard&d.chop&(d.man==p)) for p,n in MEN]
for wh in ('hit','err'):
    print(' '+{'hit':'hits','err':'errors'}[wh])
    for n,q in S:
        m,o=line(M[q(M)],wh),line(T[q(T)],wh); print('  %-22s MLB %+6.1f (%.1f) %5.1f | ours %+6.1f (%.1f) %5.1f | %+.1f, %.1f errors'%(n,*m,*o,o[0]-m[0],(o[0]-m[0])/np.hypot(m[1],o[1])))
        if wh=='err' and n=='soft, the four': break
