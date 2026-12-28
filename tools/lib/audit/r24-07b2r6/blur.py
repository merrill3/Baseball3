# 7b2r6: how far the reader's seconds are from the game's own, first to third under two out, air and ground (hbf 603-606, 619-622: not the control's seasons).   python3 -W ignore blur.py > out/blur.txt
from airlib import *
def tab(Q):
    o=[]
    for i,q in enumerate(Q):
        x=ourss(*q); T=tossed(*q)[0].drop_duplicates('id').set_index('id'); w=1-x.pc; z=x.assign(w_=w,wm=w*x.m,ww=w*x.m*x.m,wh=w*x.half).groupby('id')[['w_','wm','ww','wh']].sum(); r_=pd.DataFrame(dict(m=z.wm/z.w_,v=z.ww/z.w_-(z.wm/z.w_)**2,half=z.wh/z.w_)); f=x.groupby('id')[['la','outs','tried','out','v']].first(); 
        T=T.reindex(r_.index); r_=r_.join(f.rename(columns={'v':'sp'})); r_['tru']=T.tru; r_['e']=r_.tru-r_.m; r_['s0']=T.s0; r_['t0']=T.t0; r_['airm']=T.airm; o.append(r_)
    return pd.concat(o,ignore_index=True)
if __name__=='__main__':
    d=tab([('hbf',[603,604,605,606],'/root/w/r632'),('hbf',[619,620,621,622],'/root/w/r619')]); d['air']=(d.la>=10)&(d.outs<2); d['gr']=(d.la<10)&(d.outs<2)
    g=lambda n,x:print('  %-34s [%5d] game less reader %+.3f, sd %.3f; middle %+.3f, 10-90 %.2f %.2f; tosses\' own sd %.3f'%(n,len(x),x.e.mean(),x.e.std(),x.e.median(),*x.e.quantile([.1,.9]),np.sqrt(x.v.mean())))
    for n,k in (('air under two',d.air),('ground under two',d.gr),('two out',d.outs==2)):
        g(n,d[k]); near=k&d.m.between(-.8,1.2); g('   reader within -.8 to 1.2',d[near])
        for a,b in ((-9,-.4),(-.4,0),(0,.4),(.4,.8),(.8,1.6),(1.6,9)): g('   reader %.1f to %.1f'%(a,b),d[k&(d.m>=a)&(d.m<b)])
    k=d.air
    for n,q in (('air, clearly drops',d.half<.2),('air, mixed',d.half.between(.2,.8)),('air, may be caught',d.half>.8),('air, game: from halfway',d.s0>=40),('air, game: not',d.s0<40)): g(n,d[k&q])
    print('  did the reader have his start right? reader\'s chance of halfway where the game started him there %.2f, elsewhere %.2f; share started there %.2f, reader %.2f'%(d[k&(d.s0>=40)].half.mean(),d[k&(d.s0<40)].half.mean(),(d[k].s0>=40).mean(),d[k].half.mean()))
