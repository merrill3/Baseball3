# 7b2f6j (615): from our seasons' low balls (g8, cA; rec6.js) to the bench of MLB's balls, today's legs: starts and balls swapped one at a time, all tossed (tossp.js).   python3 -W ignore gap615.py MAKE   then lowp/same tosses, then gap615b.py
import sys; sys.argv=['x','YEARS=2024,2025,2026']; src=open('place.py').read().split("for z in 'SF'")[0]; exec(src[src.index('import sys;'):].split(';',2)[2].lstrip())
C='ev la L code had foul park air bases outs aa sp g far x3 y3 x4 y4 x5 y5 x6 y6 tp'.split(); S=(545,546,547,548); IN=('1B','2B','3B','SS')
def rec(a,s): d=pd.DataFrame(np.fromfile('/root/w/s6/%s-%s.f32'%(a,s),'f4').reshape(-1,23).astype('f8'),columns=C); d=d[(d.foul==0)&(d.park>=0)&(d.la<9.5)]; return d.assign(seed=s)
def starts(R,st,e0,kind):   # kind F: MLB's rule with the batter; O: ours as the game draws them; e0 the batter's lean, degrees toward right
    o=np.zeros((len(R),16),'f4')
    for m,p in enumerate(IN):
        for r in (1,0):
            for s in range(3):
                k=(R==bool(r))&(st==s); d,a=SP[ST3[s]]['R' if r else 'L'][p]; e=(.2 if kind=='O' or p=='1B' else B_[p,r])*e0[k]
                if kind=='O' or p=='1B': o[k,4*m],o[k,4*m+1],o[k,4*m+2],o[k,4*m+3]=a+(e if kind=='O' else 0),d,7.5,7.5; continue
                o[k,4*m],o[k,4*m+1],o[k,4*m+2],o[k,4*m+3]=a+e,d,SDd[p,r],np.radians(max(SDa[p,r]**2-e.var(),.5)**.5)*d
    return o
if __name__=='__main__':
    starts(R,st,tp,'O').tofile('/root/w/st-O.f32')
    for a in ('g8','cA'):
        d=pd.concat([rec(a,s) for s in S],ignore_index=True); r_=(d.L==0).values; b=d.bases.values.astype(int); t=np.where(b>=2,2,np.where(b==1,1,0)); d.to_pickle('/root/w/s6/%s.pkl'%a)
        x=d[['ev','la','g','aa','L','bases','far']].copy(); x['far']=x.far.clip(30,200); A=np.zeros((len(d),16),'f4')
        for m,i in enumerate((3,4,5,6)): A[:,4*m],A[:,4*m+1]=np.degrees(np.arctan2(d['x%d'%i],d['y%d'%i])),np.hypot(d['x%d'%i],d['y%d'%i])
        for z,o in (('A',A),('F',starts(r_,t,d.tp.values,'F')),('O',starts(r_,t,d.tp.values,'O'))): x.values.astype('f4').tofile('/root/w/%s%s.f32'%(a,z)); o.tofile('/root/w/st%s%s.f32'%(a,z))
        print(a,len(d),'as played through %.1f'%(1000*d.had.between(6,8).mean()),'lean sd %.2f (MLB\'s expected %.2f)'%(d.tp.std(),np.std(tp)))
