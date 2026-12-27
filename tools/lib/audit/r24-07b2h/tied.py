# 7b2h part 1.2: at the same landing place, launch and speed, what else does MLB's carry move with? In degrees of backspin (what the flight would need), read apart on low, middle and high balls, where backspin's worth has another sign.   python3 tied.py
from lib7h import *
def prep(Y,q=Q0):
    d=mlb(Y); d=d[d.has&d.tl.notna()&d.front.notna()&d.z.notna()].reset_index(drop=True); s=aim(d,q); o=fly(d.ev,d.la,s,d.aa,q,ex=d.ex); r,_=read(o,d.out.values,d.sgl.values); d['s0']=s; d['res']=(d.dist-r)
    q1=read(fly(d.ev,d.la,s,d.aa,q,ex=d.ex,ab=np.full(len(d),3.)),d.out.values,d.sgl.values)[0]; q2=read(fly(d.ev,d.la,s,d.aa,q,ex=d.ex,ab=np.full(len(d),-3.)),d.out.values,d.sgl.values)[0]; d['g']=(q1-q2)/6   # ft a degree of backspin
    d['cell']=(d.la//1).astype(int)*1000+(np.clip((d.p+45)//7.5,-1,12).astype(int)+1)*10+np.digitize(d.ev,EB[1:-1]); return d
def dm(v,c): return v-pd.Series(v).groupby(c).transform('mean').values
def reg(d,cols,k):   # backspin a unit, all together, with the cell's mean, speed and the exact place taken out
    q=d[k]; c=q.cell.values; y=np.clip(q.res.values,-60,60); X=[q[x].values.astype(float)*q.g.values for x in cols]+[q.ev.values.astype(float),q.p.values,q.g.values]; X=np.array([dm(x,c) for x in X]).T; y=dm(y,c)
    for _ in range(12): w=1/np.sqrt(1+(y-X@(b if _ else 0*X[0]))**2/100); b=np.linalg.lstsq(X*w[:,None],y*w,rcond=None)[0]
    r=y-X@b; V=np.linalg.pinv((X*w[:,None]).T@(X*w[:,None]))*(w*w*r*r).sum()/len(y); return b[:len(cols)],np.sqrt(np.diag(V))[:len(cols)]
BN=[('10 to 18',10,18),('18 to 26',18,26),('26 to 32',26,32),('32 to 40',32,41),('all',10,41)]
def main(q=Q0):
    for Y in ((2024,2025),(2026,)):
        d=prep(Y); print('\n#',Y,len(d),'| ft of carry for a degree of backspin, by launch:',' '.join('%d: %.2f'%(l,d.g[(d.la0//4*4)==l].mean()) for l in range(12,40,4)))
        d['left']=(~d.R)*1.; d['adx']=d.ad; d['off']=d.pitch_type.isin(['CH','FS','FO'])*1.; d['brk']=d.pitch_type.isin(['SL','ST','CU','KC','CS','SV'])*1.; d['si']=d.pitch_type.isin(['SI','FC'])*1.; d['velo']=d.release_speed.fillna(90); d['frontx']=d.front.fillna(30.); d['ins']=d.ins.fillna(0); d['z']=d.z.fillna(2.5)
        for nm,cols in (('the climb alone (0: ours is right; ours counts -.517 a degree)',['aa']),("the bat's direction alone",['ad']),('in front alone (an inch)',['frontx']),('tilt alone',['tl']),('left-handed',['left']),('off-speed, breaking, sinker or cutter against four-seam',['off','brk','si']),('height of the pitch (a foot)',['z']),('all together',['aa','ad','frontx','tl','left','off','brk','si','z'])):
            print(nm); 
            for n,a,b in BN:
                B_,E_=reg(d,cols,d.la0.between(a,b-.5)); print('   %-9s'%n,' '.join('%s %+.3f (%.3f)'%(c,x,e) for c,x,e in zip(cols,B_,E_)))
if __name__=='__main__': main()
