# 7b2a2: is the air's direction moved? Fair balls above 10 degrees in joint.py's six steps of direction and whole.py's twelve, each season against MLB 2024-25 (as written: an air ball is read the same way in every arm), with the error over seasons.   python3 air.py "SEEDS" ARM ..
import sys; SE,ar=sys.argv[1].split(),sys.argv[2:]; sys.argv=['x']
src=open('../r24-07b2d/joint.py').read(); exec(src.split('m=H(M[2025])')[0]); E8=np.arange(-48,49,8.); MM=pd.concat(M.values(),ignore_index=True); W=lambda d,e:np.histogram(d.p,e)[0]/len(d)*100
for n,lo,hi in (('above 10',10,91),('10 to 14',10,14),('above 14',14,91)):
    c=lambda d:d[(d.la>lo)&(d.la<=hi)]; m=c(MM); print('\n%s | MLB of 100, six steps: %s | 2024 against 2025: %.1f, %.1f'%(n,' '.join('%.1f'%x for x in W(m,D)),*(50*abs(W(c(M[2024]),e)/100-W(c(M[2025]),e)/100).sum() for e in (D,E8)))); keep={}
    for a in ar:
        o=[c(O.setdefault((a,s),rd(sorted(glob.glob('/root/w/r2/%s-%s/pitches-*'%(a,s)))))) for s in SE]; w=np.array([W(d,D) for d in o]); t=[[.5*abs(W(d,e)-W(m,e)).sum() for d in o] for e in (D,E8)]; keep[a]=w
        print('%-4s wrong place, six steps %.2f (%.2f), twelve %.2f (%.2f) | %s | pull side %.1f (%.1f), MLB %.1f'%(a,np.mean(t[0]),np.std(t[0],ddof=1)/len(t[0])**.5,np.mean(t[1]),np.std(t[1],ddof=1)/len(t[1])**.5,' '.join('%.1f'%x for x in w.mean(0)),w[:,3:].sum(1).mean(),w[:,3:].sum(1).std(ddof=1)/len(o)**.5,W(m,D)[3:].sum()))
    if 'g' in keep and 'i' in keep: d=keep['i']-keep['g']; print('i less g: %s (error %s)'%(' '.join('%+.2f'%x for x in d.mean(0)),' '.join('%.2f'%x for x in d.std(0,ddof=1)/len(d)**.5)))
