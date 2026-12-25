exec(open('contact_why.py').read().split("num='game_pk")[0]); a=pd.read_pickle('w.pkl')
src=open('contact_why.py').read(); exec('def fit'+src.split('def fit')[1].split('\nbase=')[0])
for nm,sq in (('squared up, contact',['q']),('in play',['qi']),('both',['q','qi'])):
    for nn,ex in (('no angle',[]),('attack angle held',['aa'])):
        o=[]
        for lo in (100,150,350):
            T=a[a.pa>=lo].dropna(); o.append('%d+: xruns %.4f (%.4f) hr %.4f'%(lo,*fit(T,'xrun',['misses','bat','chase','zsw','lm','fly']+sq+ex),fit(T,'hrg',['misses','bat','chase','zsw','lm','fly']+sq+ex)[0]))
        print(nm,'|',nn,'|',' ; '.join(o))
b=a.copy(); b['y']+=1; X=['misses','q','bat','chase','zsw','lm','fly','aa']
for lo in (150,350):
    W=a[a.pa>=lo].merge(b[b.pa>=lo],on=['id','y'],suffixes=('','0')).dropna(); D=pd.DataFrame({c:W[c]-W[c+'0'] for c in X+['xrun','hrg']}); D['id']=W.id; D['y']=W.y; D['pa']=2/(1/W.pa+1/W.pa0); print('same hitter, angle held',lo,'%.4f (%.4f)'%fit(D,'xrun',X))
for lo in (100,350):
    T=a[a.pa>=lo].dropna(); print(lo,'a degree of attack angle: misses %+.2f (%.2f), homers a game %+.4f (%.4f), xruns %+.4f (%.4f)'%(*fit(T,'misses',['aa','bat']),*fit(T,'hrg',['aa','bat']),*fit(T,'xrun',['aa','bat'])),'spread of angle %.2f'%T.aa.std(),'r misses-angle %.2f'%T.misses.corr(T.aa))
