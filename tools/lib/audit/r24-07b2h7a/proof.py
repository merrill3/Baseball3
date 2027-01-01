# part 0.   python -W ignore proof.py
from lib7a import *
exec(open(ME+'/../r24-07b2h7/pulled.py').read().replace('from lib7 import *',''),globals())
x,y=pd.read_csv(OUT7+'pulled.csv'),pd.read_csv(ME+'/../r24-07b2h7/out/pulled.csv'); print('rows',len(x),len(y)); k=['year','hand','direction_pull_plus','launch','exit_mph']; x['year'],y['year']=x.year.astype(str),y.year.astype(str); z=x.merge(y,on=k,suffixes=('','_0')); print('joined',len(z),'largest difference',{c:round(float((z[c]-z[c+'_0']).abs().max()),3) for c in ('balls','mlb_ft','gap_ft_median','gap_ft_mean','balls_s','gap_s_like_distance')})
q=x[(x.year=='all')&(x.hand=='both')&(x.launch=='30 to 34')]; print('feet 95-101',q[q.exit_mph=='95 to 101'].gap_ft_median.round(1).tolist()); print('like-distance hang 88-95',q[q.exit_mph=='88 to 95'].gap_s_like_distance.round(2).tolist(),q[q.exit_mph=='88 to 95'].balls_s.tolist())
import time; t0=time.time(); u,v=f7(wD),f7(wS); print('my bench against fly.js: feet, seconds, largest',[round(float(np.nanmax(abs(m))),4) for m in (u.r-a.r,u.t-a.t,v.r-b.r,v.t-b.t)],'lost alike',(u.r.isna()==a.r.isna()).all(),'| %.0f s'%(time.time()-t0),len(D),len(S))
