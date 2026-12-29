# 7b2x: what cancels inside "the freeze asked under 10 degrees too": by base, who caught it and angle; seconds each cell would need.   python3 -I -W ignore cells.py > out/cells.txt
import importlib.util as iu,os,io,contextlib,json,numpy as np,pandas as pd
s=iu.spec_from_file_location('p',os.path.dirname(os.path.abspath(__file__))+'/paper.py'); p=iu.module_from_spec(s)
with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(p)
o,M=p.o,p.M; tot=[0,0]; off=n=0; chi=0
print('per 1,000: MLB (error), ours by the freeze as it is with the angle asked no more; seconds the man would have to be later back (or the ball sooner) for MLB\'s rate; a season on our chances')
for b in (1,2,3):
    for z in (0,1):
        for ws in (('P',),('1B',),('2B',),('SS',),('3B',)):
            y=M[p.mi&~M.go&M['on%d'%b]&M.who.isin(ws)&(M.zz==z)]; x=o[p.inf&~p.go&(o.b==b)&o.who.isin(ws)&((o.la>=10)*1==z)]
            if len(y)<15 or len(x)<15: continue
            r=y['d%d'%b].mean(); e=max(np.sqrt(r*(1-r)/len(y)),1/len(y)); q=p.freeze(x); u=q.mean(); eu=q.std()/np.sqrt(len(x)); lo,hi=-1.,1.5
            for _ in range(9):
                m=(lo+hi)/2
                if p.freeze(x,m).mean()<r: lo=m
                else: hi=m
            t=abs(u-r)/np.hypot(e,eu); n+=1; off+=t>2; tot[0]+=r*len(x)/4; tot[1]+=u*len(x)/4
            print('off %d %-9s %-2s MLB %4.0f (%3.0f) ours %4.0f %s | %+.2f s | a season MLB %5.1f ours %5.1f'%(b,('under 10','10 to 25')[z],ws[0],1000*r,1000*e,1000*u,'  *' if t>2 else '   ',m,r*len(x)/4,u*len(x)/4))
print('cells over two errors: %d of %d; a season MLB\'s rates %.0f, ours %.0f'%(off,n,*tot))
for lab,m1,o1 in (('second empty',~M.on2,o.on2==0),('second taken',M.on2,o.on2==1)): y=M[p.mi&~M.go&M.on1&m1]; x=o[p.inf&~p.go&(o.b==1)&o1]; print('off 1',lab,'MLB %.0f (%d) ours %.0f (%d)'%(1000*y.d1.mean(),len(y),1000*p.freeze(x).mean(),len(x)))
for lo,hi in ((0,.7),(.7,.85),(.85,1),(1,1.2),(1.2,1.5),(1.5,9)): y=M[p.mi&~M.go&M.on1&(M.air>=lo)&(M.air<hi)]; x=o[p.inf&~p.go&(o.b==1)&(o.tc>=lo)&(o.tc<hi)]; print('off 1, %.2f to %.2f s in the air: MLB %.0f (%d) ours %.0f (%d)'%(lo,hi,1000*y.d1.mean(),len(y),1000*p.freeze(x).mean(),len(x)))
own=lambda q:np.mean(p.own[q.index]<p.th[q.index])
x=o[p.inf&~p.go&(o.b==1)&(o.who=='1B')]; print('first baseman\'s catch, off first: himself quicker than a throw on %.0f of 100 of ours; MLB\'s own foot 175 of 176 outs'%(100*own(x)))
# the going man on a ground ball
R=pd.read_pickle('/root/w/retro.pkl'); R=R[(R.type=='regular')&((R.occ&1)==1)&(R.outs<2)]; e=R.ev.str.replace(r'[!?#]','',regex=True); G=R[e.str.contains(r'/(?:[A-Z]*DP/)?G')&R.pit.astype(str).str.contains(r'[XY]$')&~e.str.contains('/B')]; g=G.assign(go=G.pit.astype(str).str.contains(r'>[*]?[XY]$'),dp=e[G.index].str.contains('DP')); print('\nground balls, man on first, under two out, double plays of 100: MLB',(g.groupby('go').dp.agg(['mean','size'])*[100,1]).round(1).to_dict('index'))
c={0:[0,0],1:[0,0]}
for s in (631,632,633,634):
    for l in open('/root/w/r644/hbfw-%d.ev'%s):
        d=json.loads(l)
        if d.get('k')=='g' or d['foul'] or d['c'] or d['o']>1 or not d['on'][0] or d['la']>=10 or d['fd'] in('LF','CF','RF') : continue
        k=int(1 in d['stole']); c[k][0]+=d['code']=='DP'; c[k][1]+=1
print('   ours (reached by an infielder, under 10 degrees)',{k:(round(100*v[0]/v[1],1),v[1]) for k,v in c.items()})
