# Where the homers are short: the arithmetic's balls reweighted to MLB's, one thing at a time (launch; then exit speed at that launch; then direction too).   SCR=../fo RULE=.. python3 short15d.py FIT.json ..
from sim15d import *; from dir15d import con
d=con(); d=d[d.fair]; N,r=table(); H=np.where(N>0,r[0]/np.maximum(N,1),0); D=np.where(N>0,r[1]/np.maximum(N,1),0); me,ml,mp=d.launch_speed.values,d.launch_angle.values,d.pull.values; one=np.ones(len(d)); c=C.rows(); R=json.load(open(os.environ['RULE'])); v=prep(c)
lb=lambda l:np.clip((l+90)//4,0,45).astype(int); eb=lambda e:np.clip((e-50)//3,0,21).astype(int); pb=lambda p:np.clip((p+50)//10,0,9).astype(int)
def hd(e,l,p,w): k=ix(e,l,p); return 100*(w*H[k]).sum()/w.sum(),100*(w*D[k]).sum()/w.sum()
def rew(k,w,km): n=max(k.max(),km.max())+1; a=np.bincount(k,w,n)/w.sum(); b=np.bincount(km,minlength=n)/len(km); return w*(b/np.maximum(a,1e-9))[k]
print('MLB homers %.2f, doubles %.2f'%hd(me,ml,mp,one))
for f in sys.argv[1:]:
    p=d0p(dict(P0)); p.update(json.load(open(f))); o=play(v,p,R); e,l,q,w=o['ev'],o['la'],o['pull'],o['fair']; a=hd(e,l,q,w); w1=rew(lb(l),w,lb(ml)); w2=rew(lb(l)*30+eb(e),w,lb(ml)*30+eb(me)); w3=rew(eb(e),w,eb(me)); w4=rew(lb(l)*10+pb(q),w,lb(ml)*10+pb(mp)); print(os.path.basename(f),'as it is %.2f %.2f | launch on MLB\'s %.2f %.2f | exit speed whole %.2f %.2f | launch and exit %.2f %.2f | launch and direction %.2f %.2f'%(*a,*hd(e,l,q,w1),*hd(e,l,q,w3),*hd(e,l,q,w2),*hd(e,l,q,w4)))
    for a_,b_ in((10,20),(20,25),(25,30),(30,35),(35,40),(40,50)):
        s=(l>=a_)&(l<b_); t=(ml>=a_)&(ml<b_); print('  %d-%d share %.1f (%.1f) exit 50 75 90 97: %s (%s) pulled 15+ of 95+ %.0f (%.0f)'%(a_,b_,100*w[s].sum()/w.sum(),100*t.mean(),wq(e[s],w[s],[50,75,90,97]).round(1),np.percentile(me[t],[50,75,90,97]).round(1),100*np.average((q>=15)[s&(e>=95)],weights=w[s&(e>=95)]),100*(mp>=15)[t&(me>=95)].mean()))
