# 7b2q part 2: MLB's first out on a low ball with a man on first, under two out.   python3 -W ignore mlbq.py > out/mlb.txt   -> /root/w9/q623.pkl
import pandas as pd,numpy as np,re
R=pd.read_pickle('/root/w9/m.pkl'); R=R[(R.y>=2024)&(R.la<10)&(R.outs<2)&R.on_1b.notna()&~R.bunt&(R.home_team!='COL')]
g=R.groupby('ab'); d=g.first(); k=R[R.end==0].pivot_table(index='ab',columns='frm',values='ob',aggfunc='first'); 
for f in (1,2,3): d['o%d'%f]=k[f] if f in k else np.nan
s1=R[R.frm==1].drop_duplicates('ab').set_index('ab'); d['v1']=s1.v
d=d[d.pos<=6].copy(); w=d.des
d['bat']=w.str.contains(r'out at 1st')&d.events.isin(['grounded_into_double_play','double_play','triple_play'])|(d.events=='field_out'); 
runs=[(4,3),(3,2),(2,1)]; first=np.zeros(len(d)); nr=np.zeros(len(d))
for b,f in runs: x=(d['o%d'%f]==b).values; first=np.where((first==0)&x,b,first); nr+=x
nr+=sum(((d['o%d'%f]>0)&(d['o%d'%f]!=b)).values for b,f in runs)
d['first']=np.where(first>0,first,np.where(d.bat,1,0)).astype(int); d['nout']=(nr+d.bat).astype(int)
d['made']=d.events.isin(['grounded_into_double_play','double_play','triple_play','force_out','fielders_choice_out','fielders_choice','field_out']); d['who']=d.occ.map({1:'1',3:'12',5:'13',7:'123'})
# a line drive caught isn't a grounder: under 10 degrees some are
d['air']=w.str.contains('lines |lined|flies|pops'); q=d[d.made&~d.air].copy(); q.to_pickle('/root/w9/q623.pkl')
def show(n,x): c=len(x); return '%-22s %5d | first out at home %4.1f third %4.1f second %4.1f first %4.1f none %4.1f | two outs %4.1f; of those started at second %4.1f, third %s, home %s'%(n,c,*(100*(x['first']==b).mean() for b in (4,3,2,1,0)),100*(x.nout>1).mean(),*(('%.0f'%(100*(x[x['first']==b].nout>1).mean()) if (x['first']==b).sum()>9 else '-') if b!=2 else 100*(x[x['first']==b].nout>1).mean() for b in (2,3,4)))
if __name__=='__main__':
    print('unread (no out in the words though made):',(q['first']==0).sum(),q[q['first']==0].events.value_counts().to_dict())
    for y in (0,2024,2025,2026): 
        print('all years' if y==0 else y)
        for s in ('1','12','13','123'): x=q[(q.who==s)&((q.y==y)|(y==0))]; print('  ',show('on '+s,x))
    for s in ('12','123','13','1'):
        x=q[q.who==s]; print('ON '+s)
        for o in (0,1): print('  ',show('%d out'%o,x[x.outs==o]))
        for p in (1,2,3,4,5,6): print('  ',show('fielded by %d'%p,x[x.pos==p]))
        for a,b in ((0,70),(70,85),(85,95),(95,125)): print('  ',show('%d to %d mph'%(a,b),x[x.ev.between(a,b,inclusive='left')]))
        if '3' in s:
            for n,f in (('to inning 6',x.inning<7),('7 on, within 1',(x.inning>=7)&(x['diff'].abs()<=1)),('7 on, else',(x.inning>=7)&(x['diff'].abs()>1))): print('  ',show(n,x[f]))
