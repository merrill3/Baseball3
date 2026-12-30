# 7b2f14 (675): shared: MLB's table as printed in ../r24arch/out/test27.txt, and ours from rec675.js's rows. Counts only.
import re,sys,numpy as np,pandas as pd
NLOW=154172; SEEDS=(631,632,633,634); COL='ev la code who bases outs v L past k st stt str dive stran g T0 up ran xfer hurry thft tht cov tb t1 carry b margin arm feet'.split()
M={}   # name -> balls, hits, errors of 100 ; names as printed, 'all' first; the two blocks of launch bands named hard/soft
for l in open('../r24arch/out/test27.txt'):
    m=re.match(r'\s+(.+?)\s+(\d+) balls \| hits\s+([\d.]+) \| errors\s+([\d.]+) \|',l)
    if m: M.setdefault(m[1],(int(m[2]),float(m[3]),float(m[4])))
def ours(arm):
    L=[]
    for s in SEEDS: a=np.fromfile('/root/w/s675/%s-%d.f32'%(arm,s),'f4').reshape(-1,31).astype(float); d=pd.DataFrame(a,columns=COL); d['s']=s; L.append(d)
    o=pd.concat(L,ignore_index=True); o['hit']=o.code>=8; o['err']=o.code==7
    o['man']=np.where(o.who<6,o.who,-1).astype(int)+1             # (a) who had it: 1 P 2 C 3 1B 4 2B 5 3B 6 SS; 0 an outfielder
    o['manb']=np.where(o.past>=0,o.past+1,o.man).astype(int)      # (b) the man it got by counts as having touched it
    o['door']=(o.k==4)&(o.who<6); o['knock']=o.k==1
    o['ls']=np.where(o.la<-15.5,'chop',np.where(o.la<-5.5,'down',np.where(o.la<4.5,'flat','liner'))); o['e']=np.where(o.ev<75,'u75',np.where(o.ev<85,'75',np.where(o.ev<95,'85',np.where(o.ev<105,'95','105'))))
    o['sp']=np.where(o.v<26.05,'slow',np.where(o.v>=28.45,'fast','mid')); o['hard']=np.where(o.ev>=85,'hard','soft'); return o
def sel(o,name,man='man'):   # MLB's row name -> our rows
    t=o[man]>0; n=name; nc=o.ls!='chop'
    if n=='all': return t
    if n in ('u75','75','85','95','105'): return t&(o.e==n)
    m=re.match(r'(hard|soft) (\w+)(?:, (\w+))?$',n)
    if m: r=t&(o.hard==m[1])&(o.ls==m[2]); return r&(o.sp==m[3]) if m[3] else r
    m=re.match(r'(u75|75|85|95|105), (\w+)$',n)
    if m: return t&nc&(o.e==m[1])&(o.sp==m[2])
    m=re.match(r'man (\d)(?:, (.*)| (hard|soft) (\w+))$',n); r=o[man]==int(m[1])
    if m[3]: return r&(o.hard==m[3])&(o.ls==m[4])
    return {'all':r,'under 85':r&(o.hard=='soft'),'85 up, not a chop':r&(o.hard=='hard')&nc,'85 up, not a chop, slow runner':r&(o.hard=='hard')&nc&(o.sp=='slow')}[m[2]]
se=lambda p,n:100*np.sqrt(max(p/100*(1-p/100),1e-5)/max(n,1))
def pct(x,q=(10,50,90)): return ' '.join('%.2f'%v for v in np.percentile(x,q)) if len(x) else '-'
