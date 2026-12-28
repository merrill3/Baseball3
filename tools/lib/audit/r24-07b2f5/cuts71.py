# 571, part 3: where the missing seconds sit on low balls at the lines (launch under 20, 38 degrees out by MLB's mark), one cut at a time; missing = what would bring ours to MLB's share. Ours' own readings (where, when, how he runs) are the middle of a ball's tosses.   python3 -W ignore cuts71.py [TOSS]
from lib71 import *
q=get((sys.argv[1:] or ['g4x'])[0]); q=q[q.kind=='b2']; q=q.assign(R=np.hypot(q.x,q.yy),run=q.ranft,wl=(q.wall>0)*1.,pa=np.degrees(np.arctan2(q.x,q.yy)))
u=np.degrees(np.arccos(np.clip(((q.x-q.sx)*q.x+(q.yy-q.sy)*q.yy)/np.maximum(1,q.run*q.R),-1,1))); q['away']=u   # his run against the ball's path: 0 with it (away from home), 180 to meet it
for c in ('R','run','wl','away','t','vball'): q['_']=q[c]*q.w; q['a_'+c]=q.groupby('id')._.transform('sum')
# feet inside the line where it passes the bag (90 ft up the line)
q['ft']=127.28*np.sin(np.radians(45-q.p.abs()))/np.sin(np.radians(90+q.p.abs()-45))*1.
q['side']=np.where(q.p<0,'left','right'); q['pull']=np.where((q.p<0)!=(q.L==1),'pulled','other way')
if __name__=='__main__':
    def cut(n,ks):
        print('\n'+n)
        for t,k in ks:
            s='  %-24s'%t
            for y,ys in Y:
                x=X[y]; 
                for l,a,b in (('under 10',-90,10),('10 to 20',10,20)):
                    z=x[k(x)&x.la.between(a,b,inclusive='left')]; s+=' | %s %s '%(y,l)+(show(z) if z.id.nunique()>=40 else '%5d: too few'%z.id.nunique())
            print(s,flush=True)
    X={}
    for y,ys in Y: x=b2(q,ys); X[y]=x[x.ln]
    bt=lambda c,E: [('%g to %g'%(a,b),lambda x,a=a,b=b:x[c].between(a,b,inclusive='left')) for a,b in zip(E[:-1],E[1:])]
    cut('all',[('all',lambda x:x.w>0)]); cut('launch',bt('la',[-90,0,5,10,14,20])); cut('exit speed',bt('ev',[0,80,90,100,105,125])); cut('degrees out by the mark',bt('p',[-60,-45,-43,-41,-38])+bt('p',[38,41,43,45,60]))
    cut('side, and pulled or not',[('left, pulled',lambda x:(x.side=='left')&(x.pull=='pulled')),('left, other way',lambda x:(x.side=='left')&(x.pull!='pulled')),('right, pulled',lambda x:(x.side=='right')&(x.pull=='pulled')),('right, other way',lambda x:(x.side=='right')&(x.pull!='pulled'))])
    cut('feet our man runs',bt('a_run',[0,40,60,80,100,200])); cut('degrees between his run and the ball\'s path (0: chasing it, 180: meeting it)',bt('a_away',[0,45,70,90,110,135,181])); cut('seconds till ours has it',bt('a_t',[0,3.5,4,4.5,5,9])); cut('the wall first, in ours (share of its tosses)',bt('a_wl',[0,.1,.5,1.01])); cut('feet from home, ours',bt('a_R',[0,240,270,300,330,420])); cut('feet from home, MLB\'s mark',bt('far',[0,215,245,275,305,420])); cut('batter\'s speed',bt('v',[0,26,27,28,29,32]))
