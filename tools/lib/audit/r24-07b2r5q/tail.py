# 7b2r5q part 1: MLB's outs first to third by the reader's seconds to spare, beside ours (hb13).   python3 -W ignore tail.py > out/tail.txt
import sys; sys.path[:0]=['../r24-07b2r5p']; from reader import *
if __name__=='__main__':
    X=frames(); X={'MLB':pd.concat([X['MLB 24-25'],X['MLB 2026']]),'ours':played('hb13','/root/w/r620','120,121,122,123,124,125,126,127')}
    one={}
    for k,d in X.items(): d=d.assign(w=1-d.pc); d['w']/=d.groupby('id').w.transform('sum'); one[k]=d.groupby('id')[['tried','out','outs','la','ab']].first().assign(s=(d.w*d.m).groupby(d.id).sum())
    E=(-9,-.4,0,.4,.8,1.2,2,9); rows={}
    for n,c in (('air, under two out',lambda d:(d.la>=10)&(d.outs<2)),('ground, under two out',lambda d:(d.la<10)&(d.outs<2)),('two out',lambda d:d.outs==2)):
        print(n)
        for k,o in one.items():
            q=o[c(o)]; t=q[q.tried==1]; u=t[t.out==1]; h,g=np.histogram(u.s,E)[0],np.histogram(t.s,E)[0]; rows[n,k]=(h,g)
            print('  %-5s %5d tries, %3d outs, %.2f of 100 | outs at 5 10 25 50 75 90 95: %s | tries: %s'%(k,len(t),len(u),100*len(u)/len(t),pc(u.s,p=(5,10,25,50,75,90,95)),pc(t.s,p=(5,10,25,50,75,90,95))))
        for i in range(len(E)-1): (h,g),(H,Gg)=rows[n,'MLB'],rows[n,'ours']; f=lambda a,b:'%3d of %4d = %5.1f (%.1f)'%(a,b,100*a/max(1,b),100*np.sqrt(max(a,1))/max(1,b)); print('     %+.1f to %+.1f: MLB %s | ours %s'%(E[i],E[i+1],f(h[i],g[i]),f(H[i],Gg[i])))
        for z in (.4,.8):
            a=np.array(E[:-1])>=z-1e-9; (h,g),(H,Gg)=rows[n,'MLB'],rows[n,'ours']; ex=h[a].sum()-(H[a]/np.maximum(1,Gg[a])*g[a]).sum(); m,o_=h.sum()/g.sum()*100,H.sum()/Gg.sum()*100; r_=(h.sum()-ex)/g.sum()*100; e=np.hypot(100*h.sum()**.5/g.sum(),100*H.sum()**.5/Gg.sum()); print('   read at %.1f s or more: outs MLB %d (%.0f of 100 of them), ours %d (%.0f); MLB\'s over our rate there: %.1f (%.1f). Set aside: MLB %.2f, ours %.2f, %.1f errors'%(z,h[a].sum(),100*h[a].sum()/h.sum(),H[a].sum(),100*H[a].sum()/H.sum(),ex,h[a].sum()**.5,r_,o_,abs(r_-o_)/e))
    one['MLB'].to_pickle('/root/w9/outs-mlb.pkl'); M=pd.read_pickle('/root/w9/m.pkl').drop_duplicates('ab').set_index('ab').des; u=one['MLB']; u=u[(u.out==1)]
    print('\nMLB\'s outs in their own words')
    for _,x in u.sort_values(['outs','la']).iterrows(): print('%d out la %3.0f s %+.2f | %s'%(x.outs,x.la,x.s,str(M.get(x.ab,''))[:260]))
