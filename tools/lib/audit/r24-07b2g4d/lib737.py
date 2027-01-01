# 7b2g4d (737): shared. 734's lib for MLB; ours from rec737. Counts only.
import sys,os; HD=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HD,'../r24-07b2g4c')); import lib734; from lib734 import *
P=W+'/s737/'; NM='route game who high inn p R type mph ins z vaa vz bs dv dvT aa dep out0 out1 spot end x woff mean wide reach usual aim lk csd over meet sqh hz gs ne la ev ad tm'.split()
def raw(s,a='joined'): return np.fromfile(P+'%s-%d.f32'%(a,s),'f4').reshape(-1,41)
def us():
    L=[]
    for s in SEEDS: d=pd.DataFrame(raw(s).astype(float),columns=NM); d['y']=s; L.append(d)
    d=pd.concat(L,ignore_index=True); d['R']=d.R==1; d['high']=d.high==1; d['fair']=d.route>=6; d['la0']=d.la; d['la']=np.round(d.la); d['u']=d.la-d.aa; d['lost']=(1-d.ev/(1.23*d.bs+.2116*d.mph)).clip(0,.7); return d
def them():
    d=touched(); d.loc[:,'who']=d.who.astype(int); return d
LG=((-99,10,'under 10'),(10,25,'10 to 25'),(25,99,'25 up'))
def cuts(d): return np.percentile(d.dep[d.fair&(d.la<10)],[10,30,50,70,90])
def band(d,c): return np.digitize(d.dep,c)
def err(x,y): # mean and error: larger of the count's and the years'
    x=np.asarray(x,float); g=pd.Series(x).groupby(np.asarray(y)).mean(); return x.mean(),max(x.std()/np.sqrt(max(len(x),1)),g.std(ddof=1)/np.sqrt(len(g)))
def table(ev,lost,b,y): return [(100*err(ev[b==j]>=95,y[b==j])[0],100*err(ev[b==j]>=95,y[b==j])[1],*err(lost[b==j],y[b==j])) for j in range(6)]
def bips(o,d,f=sys.stdout):
    m=mlb(); print('balls in play a game, ours:',' '.join('%.1f'%(g.fair.sum()/g.game.nunique()) for _,g in o.groupby('y')),'| MLB',' '.join('%.1f'%(len(g)/g.game.nunique()) for _,g in m.groupby('y')),file=f)
