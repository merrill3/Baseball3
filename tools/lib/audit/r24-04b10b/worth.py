# What Command is worth: by fifths of the rated scatter (pitches weighted), walks, strikeouts, hit batters, homers and linear-weight runs a 38 batters.   python3 -I worth.py NAME=DIR,.. ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from season10b import *
LW={'walk':.31,'hit_by_pitch':.34,'single':.46,'double':.77,'triple':1.05,'home_run':1.40}
for a in sys.argv[1:]:
    n,x=a.split('='); d=read(x); A=pd.concat(pd.read_csv(p+'/arms.tsv',sep='\t').assign(i=str(i)) for i,p in enumerate(x.split(','))); d['i']=d.y.str[4:]; p=d[d.ev!=''].merge(A[['i','pitcher','sd']],on=['i','pitcher']); p['r']=p.ev.map(LW).fillna(-.27); p['q']=pd.qcut(np.log(p.sd)+1e-9*p.index,5,labels=False); g=p.groupby('q'); print(n,'| scatter ft, walks, strikeouts, hit batters, homers %, runs a 38 batters')
    for k,q in g: print('   %.3f %5.1f %5.1f %5.2f %5.2f %+.2f'%(q.sd.mean(),*[100*(q.ev==e).mean() for e in ('walk','strikeout','hit_by_pitch','home_run')],38*q.r.mean()))
    s=np.log(p.sd); print('   runs a 38 batters for one sd of Command: %.2f'%(38*np.polyfit(s,p.r,1)[0]*s.std()))
