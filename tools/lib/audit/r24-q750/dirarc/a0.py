import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
t=time.time(); 
f=sorted(glob.glob(W+'/bip/bip-*.csv'))[0]; h=pd.read_csv(f,nrows=0,encoding='utf-8-sig').columns; print('bip missing of my list:',[c for c in UC if c not in h])
f=sorted(glob.glob(W+'/foul/foul-*.csv'))[0]; h=pd.read_csv(f,nrows=0,encoding='utf-8-sig').columns; print('foul missing of my list:',[c for c in UC if c not in h])
m,info=mlb(); print(info); print('rows',len(m),'fair',int(m.fair.sum()),'foul',int((~m.fair).sum()),'secs %.0f'%(time.time()-t))
print('years',m.y.value_counts().sort_index().to_dict())
for nm,q in (('fair',m[m.fair]),('foul',m[~m.fair])):
    print(nm,'n',len(q),'| missing of 100: ',' '.join('%s %.1f'%(c,100*q[c].isna().mean()) for c in ('ev','la','bs','ad','aa','dep','p','mph','ins','z','sl','tilt')))
o=ours(); print('ours rows',len(o),'high',int(o.high.sum()),'routes',o.route.value_counts().sort_index().to_dict()); print('ours NaN of 100:',' '.join('%s %.1f'%(c,100*o[c].isna().mean()) for c in NM if o[c].isna().any()))
pk=pd.read_pickle(W+'/m750.pkl'); print('m750 rows',len(pk),'fair',int(pk.fair.sum()),'cols',list(pk.columns))
ok=pd.read_pickle(W+'/o749.pkl'); print('o749 rows',len(ok),'cols extra',[c for c in ok.columns if c not in NM]); print('o749 vs raw ev equal on route>=3: max gap %.4f; la raw vs pkl la0 gap %.4f'%(np.abs(ok.evw.values-o.ev.values).max(), np.nanmax(np.abs(ok.la0.values-o.la.values))))
