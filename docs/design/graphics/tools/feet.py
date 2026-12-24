# MLB feet, measured (Baseball Savant, /visuals/batting-stance: the page carries, for each hitter, toes and heels at three moments and the average contact point). No name is printed or kept.
#   curl -sL https://baseballsavant.mlb.com/visuals/batting-stance -o page.html; python -c "import json;s=open('page.html').read();i=s.index('const vizData = ')+16;json.dump(json.JSONDecoder().raw_decode(s[i:])[0],open('viz.json','w'))"; python feet.py viz.json
import json,sys,numpy as np
V=json.load(open(sys.argv[1])); R=[]
for v in V:
    m=1 if v['bat_side']=='R' else -1; f,b=('l','r') if m==1 else ('r','l'); o={}
    if any(v[f'avg_{s}{p}_{a}{k}'] is None for s in'lr' for p in('bigtoe','smalltoe','heel') for a in'xy' for k in'012'): continue
    for n,s in(('F',f),('B',b)):
        for k in'012':
            P={p:12*np.array([m*v[f'avg_{s}{p}_x{k}'],v[f'avg_{s}{p}_y{k}']]) for p in('bigtoe','smalltoe','heel')}
            ball=.5*(P['bigtoe']+P['smalltoe']); d=ball-P['heel']; o[n+k]=P['bigtoe']; o['c'+n+k]=.5*(ball+P['heel']); o['yaw'+n+k]=np.degrees(np.arctan2(d[1],d[0])); o['len'+n+k]=np.linalg.norm(d)
    o['hip']=-v['avg_batter_y_position']+0; o['hx']=v['avg_batter_x_position']; o['ip']=v['avg_intercept_y_vs_batter']; o['v']=v; R.append(o)
q=lambda n,x:print(f'{n:44}',np.percentile(x,[1,10,50,90,99]).round(1),'mean',np.mean(x).round(1),'sd',np.std(x).round(1)); G=lambda f:np.array([f(o) for o in R]); an=lambda o,k:-np.degrees(np.arctan2(*(o['F'+k]-o['B'+k])))
print(len(R),'batter-sides; inches, x toward the plate, y toward the pitcher')
for k,n in zip('012',('stance (1 s before release)','release','contact')):
    q(n+': big toes apart',G(lambda o:np.linalg.norm(o['F'+k]-o['B'+k]))); q(' angle, minus = open',G(lambda o:-np.degrees(np.arctan2(-(o['F'+k]-o['B'+k])[0],(o['F'+k]-o['B'+k])[1])))); q(' feet middles apart',G(lambda o:np.linalg.norm(o['cF'+k]-o['cB'+k]))); q(' front foot yaw',G(lambda o:o['yawF'+k])); q(' back foot yaw',G(lambda o:o['yawB'+k]))
for s in'FB':
    for a,b in('01','12','02'): 
        for i,c in enumerate('xy'): q(f'{s} toe moves {c} {a}->{b}',G(lambda o:(o[s+b]-o[s+a])[i]))
        for i,c in enumerate('xy'): q(f'{s} middle moves {c} {a}->{b}',G(lambda o:(o['c'+s+b]-o['c'+s+a])[i]))
s0,s2=G(lambda o:(o['cF0']-o['cB0'])[1]),G(lambda o:(o['cF2']-o['cB2'])[1]); x0,x2=G(lambda o:(o['cF0']-o['cB0'])[0]),G(lambda o:(o['cF2']-o['cB2'])[0]); mv=G(lambda o:(o['cF2']-o['cF0'])[1]); bm=G(lambda o:(o['cB2']-o['cB0'])[1]); ip=G(lambda o:o['ip'])
c=lambda n,a,b:print(f'{n:52} r {np.corrcoef(a,b)[0,1]:.2f}  slope {np.polyfit(a,b,1).round(3)}  left-over sd {np.std(b-np.polyval(np.polyfit(a,b,1),a)):.1f}')
c('width at contact from width in stance',s0,s2); c('stride from width',s0,mv); c('front-back x at contact from x in stance',x0,x2); c('contact depth from width',s0,ip); c('contact depth from stride',mv,ip); c('contact depth from width at contact',s2,ip); c('contact depth from hip-to-back-foot',G(lambda o:o['hip']-o['cB0'][1]),ip); q('hips ahead of the back foot, stance (share of width)',G(lambda o:np.nan_to_num((o['hip']+17-o['cB0'][1])/(o['cF0']-o['cB0'])[1]))); q('hip y minus feet middle y',G(lambda o:o['hip']-.5*(o['cF0']+o['cB0'])[1])); q('ip minus front foot at contact (y vs hip-ref)',G(lambda o:o['v']['avg_intercept_y']*12-o['cF2'][1])); q('ip minus back foot stance',G(lambda o:o['v']['avg_intercept_y']*12-o['cB0'][1])); q('hip x minus feet x',G(lambda o:-o['hx']-.5*(o['cF0']+o['cB0'])[0]))
q('intercept_y raw in',G(lambda o:o['v']['avg_intercept_y']*12)); q('intercept vs plate',G(lambda o:o['v']['avg_intercept_y_in_vs_plate'])); q('intercept x in',G(lambda o:o['v']['avg_intercept_x']*12*(1 if o['v']['bat_side']=='R' else -1)))
q('ball ahead of front foot middle at contact, x',G(lambda o:o['v']['avg_intercept_x']*12*(1 if o['v']['bat_side']=='R' else -1)-o['cF2'][0]))
x0r=x0; y1=G(lambda o:(o['cF1']-o['cF0'])[1]); x1=G(lambda o:(o['cF1']-o['cB1'])[0]); sw=G(lambda o:(o['cF1']-o['cB1'])[1])
c('x at release from x in stance',x0,x1); c('foot y move by release from width',s0,y1); c('hips ahead of back foot from width',s0,G(lambda o:17+o['hip']-o['cB0'][1])); c('back foot slide from stride',mv,bm); c('front yaw stance from x0',x0,G(lambda o:o['yawF0'])); c('front yaw contact from x0',x0,G(lambda o:o['yawF2'])); c('direct: contact x of ball from back foot',x0,G(lambda o:o['v']['avg_intercept_x']*12*(1 if o['v']['bat_side']=='R' else -1)-o['cB0'][0]))
for k in'012': q('foot length seen from above F'+k,G(lambda o:o['lenF'+k])); q('foot length seen from above B'+k,G(lambda o:o['lenB'+k]))
