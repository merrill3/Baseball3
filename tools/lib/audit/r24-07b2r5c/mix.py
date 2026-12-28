# 7b2r5c parts 1, 2, 5, 6: the mix, and the choice and the outs at the same seconds.   python3 -W ignore mix.py > out/mix.txt
from lean import *
import glob
if __name__=='__main__':
    M=mlb(); U=ours(); M6=M[M.year==2026]; T=[('MLB',M),('2026',M6),('ours',U)]
    print('checks: ours, own clock as the game had it against this ruler with his own spot: mean, sd of the difference'); r,_,_=ruler(U,spot=False); e=U.own-r; print('  %.3f %.3f; late back to the bag %.2f of plays; less those: %.3f %.3f'%(e.mean(),e.std(),(U.late>.35).mean(),e[U.late<=.35].mean(),e[U.late<=.35].std())); e=r-U.m; print('  his own spot less the usual spot: %.3f (sd %.3f)'%(e.mean(),e.std()))
    mp=pd.read_pickle('/root/w9/m.pkl'); gm=2*mp[(mp.home_team!='COL')].game_pk.nunique(); g6=2*mp[(mp.home_team!='COL')&(mp.y==2026)].game_pk.nunique(); del mp
    gu=0
    for s in S6:
        a=runs('a5',(s,),DIR); x=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk'],low_memory=False) for f in glob.glob(DIR+'/a5-%d/*.tsv.gz'%s)]); gu+=2*x.game_pk.nunique()*29/30
    N={'MLB':gm,'2026':g6,'ours':gu}; print('\nPART 1, 6: a team-game (games with a runner in play in MLB; ours less Montreal at 29 of 30)')
    for n,d in T: print('  %-5s flies %.4f, tries %.4f, scored %.4f | by field %s | none out %.4f one out %.4f | tries of 100 %.1f, outs of tries %.1f'%(n,len(d)/N[n],d.went.sum()/N[n],(d.went&~d.o).sum()/N[n],' '.join('%.4f'%((d.pos==p).sum()/N[n]) for p in (7,8,9)),(d.outs==0).sum()/N[n],(d.outs==1).sum()/N[n],100*d.went.mean(),100*d.o.sum()/d.went.sum()))
    for c,f in (('m','%5.2f'),('far','%4.0f'),('dir','%4.0f'),('h','%4.1f'),('ang','%4.0f'),('ran','%4.0f'),('la','%4.0f'),('v','%5.1f'),('arm','%5.1f')):
        print('\n%s: 10 25 50 75 90'%dict(m='seconds to spare',far='feet from home',dir='direction, + right',h='seconds in the air, about',ang='degrees from his run to the throw',ran='feet he ran (usual spot)',la='launch',v="the runner's speed",arm='arm')[c])
        for w,k in (('all',lambda d:d.m>-99),('left',lambda d:d.pos==7),('center',lambda d:d.pos==8),('right',lambda d:d.pos==9),('none out',lambda d:d.outs==0),('one out',lambda d:d.outs==1)): print('  %-8s '%w+' | '.join('%s %s'%(n,pct(d[k(d)][c],f)) for n,d in T)+(' | sd '+' '.join('%.2f'%d[k(d)][c].std() for _,d in T) if c=='m' else ''))
    print('\nPART 2, 5: tries of 100 (error) and outs of 100 tries by seconds to spare LESS WHAT HE ASKS (none out +.16, one out -.05)'); E=np.r_[-9,np.arange(-1.2,1.61,.2),9]
    for w,k in (('all',lambda d:d.m>-99),('left',lambda d:d.pos==7),('center',lambda d:d.pos==8),('right',lambda d:d.pos==9),('none out',lambda d:d.outs==0),('one out',lambda d:d.outs==1),('all but liners (launch over 20)',lambda d:d.la>20),('liners',lambda d:d.la<=20)):
        print('\n %s'%w); 
        for a,b in zip(E[:-1],E[1:]):
            print('  %5.1f to %4.1f '%(a,b)+' | '.join((lambda x:'%s %5d (%4.1f of 100) went %5.1f (%.1f) out %4.1f [%d]'%(n,len(x),100*len(x)/k(d).sum(),100*x.went.mean(),100*(x.went.mean()*(1-x.went.mean())/len(x))**.5,100*x.o.sum()/max(1,x.went.sum()),x.o.sum()) if len(x) else '%s none'%n)(d[k(d)&(d.s>=a)&(d.s<b)]) for n,d in T if n!='2026' or w=='all'))
