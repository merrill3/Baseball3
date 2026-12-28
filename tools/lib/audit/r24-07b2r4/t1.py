from clock import *
<<<<<<< HEAD
q=plays('fin0x'); q,r=same_event(q,say=True); q['m']=spare(q)
=======
q=plays(__import__('os').environ.get('TOSS','fin0x')); q,r=same_event(q,say=True); q['m']=spare(q)
>>>>>>> origin/claude/r24-07b2r4
for k in KIND:
    x=q[q.kind==k]; print('%-28s spare %s | tried %s | held %s | n eff %.1f'%(NAME[k],pc(x.m,x.w),pc(x.m[x.tried==1],x.w[x.tried==1]),pc(x.m[x.tried==0],x.w[x.tried==0]),(1/(x.w**2).groupby(x.id).sum()).mean()))
q.to_pickle('/root/w9/q.pkl')
