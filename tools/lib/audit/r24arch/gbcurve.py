# Can one bend in how the ball follows the bat's direction give MLB's grounders their shape? Fitted on the first half of 2025-2026's low contacts, read on the second (state.md 520h).   python3 -I gbcurve.py CACHE2.pkl (gbrule.py's)
import pandas as pd,numpy as np,sys; from scipy.optimize import minimize
d=pd.read_pickle(sys.argv[1]).reset_index(drop=True); d['half']=np.where(d.index<len(d)/2,0,1); a=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)); d['p']=np.where(d.stand=='R',-a,a); d['ad']=-d.attack_direction; d['u']=d.launch_angle-d.attack_angle; d['ins']=np.where(d.stand=='R',-d.plate_x,d.plate_x)
q=d[d.ad.between(-45,45)&d.attack_angle.between(-30,50)&d.plate_z.notna()&d.ins.notna()&d.bat_speed.between(50,95)&d.release_speed.notna()&d.launch_speed.notna()].copy(); rg=np.random.default_rng(2); q['z']=rg.normal(size=len(q)); u=q.u.clip(-70,70).values
kept=(1-q.launch_speed/(1.23*q.bat_speed+.23*.92*q.release_speed)).clip(0,.7).values; tl=np.radians((33.2-7*(q.plate_z-2.25)).clip(15,45)).values; base=np.sqrt(((2.7744+1.8923*u*u/1000)*(1+17.154*kept**2))**2+(np.radians(5.5)/np.cos(tl)**2*u)**2); ad=q.ad.values; ins=q.ins.values; z=q.z.values; h=q.half.values; fair=((q.inplay==1)&q.p.abs().le(48)).values; p=q.p.values
E=np.arange(-48,49,4); bins=np.arange(-30,31,10); S=lambda v:np.histogram(v,E)[0]/len(v)
def out(x,form):
    A,b,k,s,c,w=x[:6]; g=b*ad
    if form=='bend': g=b*w*(1-np.exp(-(ad+20)/w)) if w>1 else g # concave: follows the bat fully when it points the other way, less and less to the pull side
    return A+k*np.tan(tl)*(-u)+g+c*ins+z*base*s
def cost(x,form,H,parts=False):
    m=h==H; o=out(x,form); ok=np.abs(o)<=45; e=50*np.abs(S(o[m&ok&fair|m&ok])-S(p[m&fair])).sum(); r=[]
    for lo in bins[:-1]:
        i=m&(ad>=lo)&(ad<lo+10); f=S(p[i&fair]); t=S(o[i&ok]) if (i&ok).sum()>50 else f*0; r.append((50*np.abs(f-t).sum(),i.mean()))
    w=sum(a*b for a,b in r)/sum(b for _,b in r); return (e,w) if parts else e+w
for form,x0 in (('line',[15.5,1.3,1,1,7.7,0]),('bend',[-8,1.9,.6,1,7.7,25])):
    print(form,'as is' if form=='line' else 'start','first half %.1f all, %.1f by bat direction; second half %.1f, %.1f'%(*cost(x0,form,0,1),*cost(x0,form,1,1))); st=np.array([x0]+[[v+(k==j)*max(abs(v)*.25,.2) for k,v in enumerate(x0)] for j in range(6)]); f=minimize(cost,x0,args=(form,0),method='Nelder-Mead',options=dict(maxfev=350,initial_simplex=st,xatol=.01,fatol=.01)); x=f.x
    print('  fitted',np.round(x,3).tolist(),'first half %.1f, %.1f; second half %.1f, %.1f'%(*cost(x,form,0,1),*cost(x,form,1,1))); o=out(x,form); ok=np.abs(o)<=45; F=np.arange(-48,49,8); g=lambda v:' '.join('%5.1f'%y for y in np.histogram(v,F)[0]/len(v)*100); print('   MLB, second half ',g(p[(h==1)&fair])); print('   rule, second half',g(o[(h==1)&ok]),'fair %.3f of all'%ok.mean())
print('two halves of MLB against each other: %.1f'%(50*np.abs(S(p[(h==0)&fair])-S(p[(h==1)&fair])).sum()))
