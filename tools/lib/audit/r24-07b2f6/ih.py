# 7b2f6f (583), 5: what infield hits are made of, of 1,000 low balls: MLB's and arms of ours; and how many balls through Savant's list lacks.   python3 -W ignore ih.py ARMS.. [YEARS=2026]
import sys; A_=[a for a in sys.argv[1:] if '=' not in a]; sys.argv=[sys.argv[0],A_[0]]+[a for a in sys.argv[1:] if '=' in a]
from lib66 import *
b=pd.read_pickle('/root/w/b.pkl').drop_duplicates('ab').set_index('ab'); M=real(YR); M['df']=M.ab.map(b.defl).fillna(False); print(YR)
C=(('soft, to 70',lambda d:d.ev<70),('70 to 85',lambda d:(d.ev>=70)&(d.ev<85)),('85 to 98',lambda d:(d.ev>=85)&(d.ev<98)),('98 up',lambda d:d.ev>=98))
def row(n,d):
    h=d[(d.hit>0)&~d.thru]; N=len(d)/1000; print('%-7s %5.1f | by speed %s | by launch under -30, -30 to -10, -10 up %s | had by P C, 1B 2B 3B SS %s'%(n,len(h)/N,'  '.join('%s %.1f'%(t,k(h).sum()/N) for t,k in C),s4([(h.la<-30).sum()/N,((h.la>=-30)&(h.la<-10)).sum()/N,(h.la>=-10).sum()/N],'%.1f'),s4([h.pos.isin([1,2]).sum()/N]+[(h.pos==p).sum()/N for p in (3,4,5,6)],'%.1f')))
row('MLB',M); h=M[(M.hit>0)&~M.thru]; print('   MLB, deflected first (by the written play): %.1f of them %s by speed'%(1000*h.df.sum()/len(M),s4([1000*(k(h)&h.df).sum()/len(M) for _,k in C],'%.1f')),'| all deflected balls %.1f, through after a touch %.1f'%(1000*M.df.mean(),1000*(M.df&M.thru).mean()))
for a in A_: row(a,toss(a,YR))
s=pd.read_pickle('/root/w/oaa.pkl'); s=s[s.y.isin(YR)&(s.way!='Back')&(s.ev>=85)]; j=pd.read_pickle('/root/w/j.pkl'); j=j[j.y.isin(YR)&(j.hit==1)&(j.launch_speed>=85)&(j.launch_angle<10)]; g=(j.hit_location>=7).mean(); l=.967; x=M[M.ev>=85]; T=len(M)/(1-.0382)
print('85 up, of 1,000 low balls: hits past the infield, pitch files %.0f; Savant\'s hits %.0f, of them past the infield about %.0f'%(1000*x.thru.sum()/len(M),1000*(s.hit==1).sum()*l/T,1000*(s.hit==1).sum()*l*g/T))
