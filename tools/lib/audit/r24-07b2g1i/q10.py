# 7b2g1i step 5: facts for outside question 10: the high inside sinker, left on left (over 2.75 ft and over .25 ft inside of the plate's middle), beside its neighbors.   python3 -W ignore q10.py m8
import os,json; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
nm=sys.argv[1]; Q=[.1,.25,.5,.75,.9]; q=setup(json.load(open('out/door-%s.json'%nm))); N=['RvR','RvL','LvL','LvR']
for Y in ((2024,2025),(2026,)):
    d=swings(None,Y); d=d[(d.bat_speed>=50)&(d.k<2)].reset_index(drop=True); d['same']=d.same.astype(bool); write(d); ES=[told(d,run({**q,'seed':s},'qx'+os.path.basename(W))) for s in range(1,7)]
    if Y[0]==2024: print('columns',list(d.columns))
    pr=((~d.R)*2+(~d.same)*1).values; tc=(d.c>0).values
    def box(l,m):
        t=d[m&tc]; o=lambda a:np.mean([np.nanquantile(np.where(e.c[m]>0,e[a][m],np.nan),Q) for e in ES],0); dr=np.mean([np.nanquantile(np.where(e.c[m]>0,e.ad[m],np.nan),Q) for e in ES],0)-t.ad.dropna().quantile(Q).values
        print('  %-34s touched %5d of %5d | missed %4.1f ours %4.1f | foul of touched %4.1f ours %4.1f | bat %s ours %s | place %s ours %s | direction %s ours %s | less %s'%(l,len(t),m.sum(),100*(d.c[m]==0).mean(),100*np.mean([(e.c[m]==0).mean() for e in ES]),100*(t.c==1).mean(),100*np.mean([(e.c[m]==1).sum()/(e.c[m]>0).sum() for e in ES]),T(t.bat_speed.quantile([.1,.5,.9]).values,'%.0f'),T(np.mean([np.nanquantile(e.bs[m],[.1,.5,.9]) for e in ES],0),'%.0f') if 'bs' in ES[0] else '-',T(t.front.quantile(Q).values,'%.0f'),T(o('front'),'%.0f'),T(t.ad.quantile(Q).values,'%+.0f'),T(o('ad'),'%+.0f'),T(dr,'%+.1f')))
    hi=((d.z>2.75)&(d.ins>.25)).values; print('##',Y,nm,'high inside, four pairs')
    for k,kn in ((1,'sinker'),(0,'four-seam')):
        for p in range(4): box(kn+' '+N[p],hi&(d.k==k).values&(pr==p))
    L=(d.k==1).values&(pr==2)&hi; S2=(d.strikes>=2).values if 'strikes' in d else None
    print('  -- left v left sinkers, high inside, apart')
    if S2 is not None: box('two strikes',L&S2); box('fewer',L&~S2)
    f=(d.c==2).values; rs=d.release_pos_x.values; q3=np.quantile(rs[L],[1/3,2/3]); box('release nearest the middle',L&(rs<=q3[0])); box('release widest',L&(rs>q3[1])); g=d.v.values; box('under 93 mph',L&(g<93)); box('93 up',L&(g>=93))
    for a,b in ((.25,.6),(.6,.95),(.95,3)): box('side %.2f to %.2f'%(a,b),L&(d.ins.values>a)&(d.ins.values<=b))
    print('  -- direction at the SAME place (middle of the bat\'s direction by inches in front; n MLB), high inside: sinker LvL | sinker RvR | four-seam LvL')
    for a,b in ((0,15),(15,20),(20,25),(25,30),(30,36),(36,60)):
        o=[]
        for k,p in ((1,2),(1,0),(0,2)):
            m=hi&(d.k==k).values&(pr==p); t=d[m&tc&d.front.between(a,b).values]; o.append('MLB %+5.1f (n %4d) ours %+5.1f'%(t.ad.median(),len(t),np.nanmean([np.nanmedian(np.where((e.c[m]>0)&(e.front[m]>=a)&(e.front[m]<b),e.ad[m],np.nan)) for e in ES])))
        print('    %2d-%2d in  %s'%(a,b,' | '.join(o)))
    # weigh: ours given MLB's own places in the box
    for k,p in ((1,2),(1,0),(0,2)):
        m=hi&(d.k==k).values&(pr==p); B=np.arange(0,62,2.); h=np.histogram(d.front[m&tc],B)[0]; r=[]
        for e in ES:
            x=e.front[m].values; a=np.where(e.c[m]>0,e.ad[m],np.nan); ok=~np.isnan(a)&~np.isnan(x); x,a=x[ok],a[ok]; j=np.clip(np.digitize(x,B)-1,0,len(h)-1); w=(h/np.maximum(np.histogram(x,B)[0],1))[j]; s=np.argsort(a); c=np.cumsum(w[s])/w.sum(); r.append([a[s][np.searchsorted(c,z)] for z in Q])
        print('  ours at MLB\'s own places: %s %s, direction less MLB 10 25 50 75 90 %s'%(['four-seam','sinker'][k],N[p],T(np.mean(r,0)-d.ad[m&tc].dropna().quantile(Q).values,'%+.1f')))
