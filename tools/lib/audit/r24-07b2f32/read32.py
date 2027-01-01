# 7b2f32 (701): balls in play at launch 10 to 25 (25 to 40 beside), MLB's lists against rec32.js's rows. Counts only.   python3 -I -W ignore read32.py prep ARM .. | a | b | c | d ARM ..
import sys,glob,os,numpy as np,pandas as pd; from multiprocessing import Pool
W='/root/w/'; Y=(2024,2025,2026); SE=(631,632,633,634); POS='pitcher|catcher|first baseman|second baseman|third baseman|shortstop|left fielder|center fielder|right fielder'
OUTE=['field_out','force_out','grounded_into_double_play','double_play','fielders_choice_out','sac_fly','triple_play','sac_fly_double_play']; CUT=dict(single=8,double=9,triple=10,home_run=11,field_error=7,fielders_choice=12)
def mf(f):   # one list: numbers and flags only; the words are read and dropped
    d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_speed launch_angle bb_type events home_team game_year des stand hit_location hit_distance_sc hc_x hc_y game_pk at_bat_number on_1b on_2b on_3b outs_when_up'.split())
    s=d.des.fillna('').str.lower(); d=d[(d.home_team!='COL')&~s.str.contains('bunt')&d.launch_speed.notna()&d.launch_angle.between(0,45)]; s=d.des.fillna('').str.lower()
    air=s.str.contains(r'\b(?:lines|flies|pops) (?:out|into)|sacrifice fly|called out on (?:a )?fly|infield fly'); gr=s.str.contains(r'\b(?:grounds|grounded) (?:out|into)|force out|forced out|fielder.s choice')
    first=s.str.extract(r'(?:to|by) (%s)\b'%POS,expand=False).map({p:i+1 for i,p in enumerate(POS.split('|'))})
    x=(d.hc_x-126)*2.375; z=(205-d.hc_y)*2.375
    return pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev=d.launch_speed,la=d.launch_angle,y=d.game_year,L=(d.stand=='L')*1,bb=d.bb_type.fillna('none'),e=d.events.fillna('none'),code=np.where(d.events.isin(OUTE),1,d.events.map(CUT).fillna(0)),man=d.hit_location.fillna(0).astype(int),first=first.fillna(0).astype(int),air=air,gr=gr,foul=s.str.contains('foul'),had=np.hypot(x,z),dist=d.hit_distance_sc))
def mlb():
    p=W+'m32.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    with Pool(4) as P: m=pd.concat(P.map(mf,sorted(glob.glob(W+'bip/bip-*.csv')),chunksize=1),ignore_index=True)
    m=m.drop_duplicates(['gp','ab'],keep='last').drop(columns=['gp','ab']).reset_index(drop=True); m.to_pickle(p); return m
def us(a):
    L=[]
    for s in SE: q=pd.DataFrame(np.fromfile(W+'s32/%s-%d.f32.b'%(a,s),'f4').reshape(-1,16).astype(float),columns='ev la L c who caught bs outs had hdir dist ddir foul kind t hr'.split()); q['y']=s; L.append(q)
    o=pd.concat(L,ignore_index=True); o=o[o.la.between(0,45)].reset_index(drop=True); o['ev']=o.ev.round(1); o['la']=o.la.round(0); o['man']=(o.who+1).astype(int); o['foul']=o.foul>0
    o['code']=np.select([o.c.between(1,6),o.c==7],[1,7],o.c); o['air']=(o.caught>0)&(o.code==1); o['gr']=~o.air&(o.code==1); return o
# ours on MLB's mix: speed by 5 mph, launch by 5 degrees, side; home runs out of both first
box=lambda d:np.digitize(d.ev,range(50,115,5))*100+np.digitize(d.la,range(5,45,5))*2+d.L.astype(int)
def wt(m,o): A,B=box(m).value_counts(normalize=True),box(o).value_counts(normalize=True); return pd.Series(box(o)).map(A/B).fillna(0).values
def se(p,n,v): return max(np.sqrt(max(p*(1-p),1e-5)/max(n,1)),np.std(v,ddof=1)/np.sqrt(len(v)))
def M(m,q,x): a=m[q(m)]; X=x(a)*1.; v=[X[a.y==y].mean() for y in Y]; p=X.mean(); return 100*p,100*se(p,len(a),v),[100*i for i in v]
def O(o,q,x): a=o[q(o)]; X=(x(a)*1.).values; w=a.w.values; y=a.y.values; v=[(w*X)[y==s].sum()/w[y==s].sum() for s in SE]; p=(w*X).sum()/w.sum(); return 100*p,100*se(p,w.sum()**2/(w**2).sum(),v),[100*i for i in v]
def row(n,m,S,q,x):
    a=M(m,q,x); s='%-30s %5.1f (%s)'%(n,a[0],' '.join('%.1f'%i for i in a[2]))
    for k,o in S.items(): b=O(o,q,x); e=np.hypot(a[1],b[1]); D=b[0]-a[0]; s+=' | %s %5.1f [%.1f-%.1f] %+.1f (%.1f)%s'%(k,b[0],min(b[2]),max(b[2]),D,e,'*' if abs(D)>2*e else '')
    print(s)
def load(A,lo,hi,hr=False):
    m=mlb(); f=lambda d:d[(d.la>=lo)&(d.la<hi)&~d.foul&(d.code>0)&(hr|(d.code!=11))].reset_index(drop=True); m=f(m); S={}
    for a in A: o=f(us(a)); o['w']=wt(m,o); S[a]=o
    return m,S
al=lambda d:d.ev>0; out=lambda d:d.code==1; hit=lambda d:d.code.between(8,11)
RES=[('outs',out),('hits',hit),('  singles',lambda d:d.code==8),('  doubles',lambda d:d.code==9),('  triples',lambda d:d.code==10),('errors, choices with no out',lambda d:d.code.isin([7,12]))]
SP=[('under 80',0,80),('80 to 90',80,90),('90 to 100',90,100),('100 up',100,200)]
if __name__=='__main__':
    P,A=sys.argv[1],sys.argv[2:]
    if P=='prep':
        m=mlb(); k=m[m.la.between(10,24.99)]; print('MLB rows 0 to 45: %d; 10 to 25: %d by year %s'%(len(m),len(k),k.groupby('y').size().to_dict())); print('foul flag %d, no event %d, no distance %.1f of 100, no written place %.1f'%(k.foul.sum(),(k.code==0).sum(),100*k.dist.isna().mean(),100*k.had.isna().mean()))
        for a in A: o=us(a); k=o[o.la.between(10,24.99)]; print(a,'rows 10 to 25:',len(k),'caught fouls',int(k.foul.sum()),'code x',int((k.code==0).sum()),'no had %.1f, no landing %.1f'%(100*(k.had<0).mean(),100*(k.dist<0).mean()))
    if P=='a':   # 699's reader line taken apart: 70 up, launch 10 to 25
        m=mlb(); k=m[m.la.between(10,24.99)&(m.ev>=70)]; print('MLB, of 100 balls 70 up at 10 to 25: by ball type, share, outs of 100 in it, and those outs told in the air')
        for b,g in k.groupby('bb'): print('  %-12s %5.1f %5.1f %5.1f'%(b,100*len(g)/len(k),100*out(g).mean(),100*g.air[out(g)].mean()))
        print('MLB outs of 100: all %.1f; called a ground ball %.1f; the reader %.1f; told in the air %.1f, on a bounce %.1f, neither %.1f'%tuple(100*v.mean() for v in (out(k),out(k)&(k.bb=='ground_ball'),out(k)&(k.bb!='ground_ball'),out(k)&k.air,out(k)&~k.air&k.gr,out(k)&~k.air&~k.gr)))
        for a in A: o=us(a); o=o[o.la.between(10,24.99)&(o.ev>=70)]; print(a,'outs of 100, unweighted: all %.1f; caught %.1f; on a bounce %.1f; home runs %.1f'%tuple(100*v.mean() for v in (out(o),o.air,o.gr,o.code==11)),'MLB home runs %.1f'%(100*(k.code==11).mean()))
    if P=='b':
        for lo,hi in ((10,25),(25,40)):
            m,S=load(A,lo,hi); print('launch %d to %d, home runs out, of 100; MLB n %d, ours %s'%(lo,hi,len(m),{a:len(o) for a,o in S.items()})); [row(n,m,S,al,f) for n,f in RES]
            for n,a,b in SP:
                q=lambda d:(d.ev>=a)&(d.ev<b); print(' %s mph (MLB %.0f of 100 balls)'%(n,100*q(m).mean())); [row('   '+n2,m,S,q,f) for n2,f in RES[:5]]
            if lo==10:
                print(' outs by launch'); [row('   %d to %d'%(c,c+5),m,S,lambda d:(d.la>=c)&(d.la<c+5),out) for c in (10,15,20)]
            m,S=load(A,lo,hi,True); print(' home runs left in'); [row('   '+n,m,S,al,f) for n,f in RES[:2]+[('home runs',lambda d:d.code==11)]]
    WH=[('infielder in the air',lambda d:d.air&d.man.between(1,6)),('infielder, not in the air',lambda d:~d.air&d.man.between(1,6)),('left in the air',lambda d:d.air&(d.man==7)),('center in the air',lambda d:d.air&(d.man==8)),('right in the air',lambda d:d.air&(d.man==9)),('outfield on the ground',lambda d:~d.air&(d.man>=7)),('nobody named',lambda d:d.man==0)]
    if P=='c':   # part 2: whose
        m,S=load(A,10,25); print('launch 10 to 25, home runs out: who ended with it, of 100 balls'); [row(n,m,S,al,f) for n,f in WH]
        print('by infielder, in the air'); [row('  '+n,m,S,al,lambda d,i=i:d.air&(d.man==i)) for i,n in ((1,'pitcher'),(3,'first'),(4,'second'),(5,'third'),(6,'short'))]
        print('hits of 100 such'); [row('  '+n,m,S,f,hit) for n,f in (WH[1],WH[5])]
        print('the hits, of 100 balls'); [row('  '+n,m,S,al,lambda d,f=f:f(d)&hit(d)) for n,f in (WH[1],WH[5])]
    if P=='d':   # part 2: where it came down; dist (MLB's distance, our first landing), then had (written feet, our first hold)
        m,S=load(A,10,25)
        for c,t in (('dist','came down'),('had','was had')):
            B=[(0,100),(100,160),(160,220),(220,280),(280,340),(340,999)]+([(120,220)] if c=='dist' else []); print('feet where it',t)
            for a,b in B: q=lambda d:(d[c]>=a)&(d[c]<b); n='  %d to %d'%(a,b); row(n+' share of 100',m,S,al,q); row(n+' outs of 100',m,S,q,out); row(n+' hits, of 100 balls',m,S,al,lambda d:q(d)&hit(d))
            print('  quartiles of feet, MLB',np.percentile(m[c].dropna(),[10,25,50,75,90]).round(),{a:[round(float(np.interp(p,np.cumsum(s.w)/s.w.sum(),s[c]))) for p in (.1,.25,.5,.75,.9)] for a,s in ((a,o.sort_values(c)) for a,o in S.items())})
