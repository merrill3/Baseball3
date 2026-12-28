# 7b2r6 part 1: do the three words of the runner on first (jump .16, quick .15, tight .18) still hold on the clock sized again? His start d and his ask a beyond the built words, MLB less ours, on the old clock and on the new (turn, pick, unseen from size632.pkl, catches at the glove).   python3 -W ignore words.py > out/words.txt
from airlib import *
Z=pickle.load(open('/root/w9/size632.pkl','rb')); Y={'2024':(2024,),'2025':(2025,),'24-25':(2024,2025),'2026':(2026,),'all':(2024,2025,2026)}; YK={'24-25':'2024-25','all':'all three'}
Q=[('hbf',[591,592,593,594,595,596,597,598],'/root/w/r632'),('hbf',[603,604,605,606],'/root/w/r632'),('hbf',[619,620,621,622],'/root/w/r619')]
new=Z['2024-25',True][0]; CKN=dict(turn=new['turn'],pick=new['pick'])
def one(a):
    w,i,c=a; hold={} if c=='old' else dict(U=max(.02,new['U'])); d=(pd.concat([ourss(*q).assign(q=j) for j,q in enumerate(Q)],ignore_index=True) if w=='ours' else mlbs(None if c=='old' else CKN))
    if w=='ours': d['id']+=d.q*10**7
    else: d=d[d.y.isin(Y[w])]
    x=make(d[KIND2[i][1](d)],(.14,.35) if w=='ours' else (.125,.399) if w=='2026' else (.144,.4375)); return a,solve2(x,('d',),hold),solve2(x,('a',),hold),solve2(x,('d','a'),hold),x.n
if __name__=='__main__':
    print('the new clock: '+' '.join('%s %.3f'%z for z in new.items()))
    with Pool(4) as p: R={x[0]:x for x in p.map(one,[(w,i,c) for i in (0,1,2) for w in list(Y)+['ours'] for c in ('old','new') if not (w=='ours' and c=='new')],1)}
    for i in (0,1,2):
        print(KIND2[i][0]+': more start or ask than the built words, s: MLB less ours (error) errors')
        o=R['ours',i,'old']
        for w in Y:
            for c in ('old','new'):
                m=R[w,i,c]; f=lambda j,k:(m[j][0][k]-o[j][0][k],np.hypot(m[j][2][k],o[j][2][k])); s=[f(1,'d'),f(2,'a'),f(3,'d'),f(3,'a')]; print('  %-6s %s [%d] start alone %+.3f (%.3f) %.1f | ask alone %+.3f (%.3f) %.1f | both: start %+.3f (%.3f), ask %+.3f (%.3f)'%(w,c,m[4],*s[0],abs(s[0][0]/s[0][1]),*s[1],abs(s[1][0]/s[1][1]),*s[2],*s[3]))
