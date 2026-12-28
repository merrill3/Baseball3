# 7b2g2b 3: both rulers and the kinds, read on games no fit saw.   PLACE=1 python3 -W ignore read2.py odd|2026 NAME ..   (g8x: today's; d1: 601's door 1)
import sys,os; sys.argv,ARG_=['x'],list(sys.argv); HB_=os.path.dirname(os.path.abspath(__file__)); s_=open(HB_+'/fit2.py').read().split("if __name__=='__main__'")[0].replace('ARG_=list(sys.argv); ',''); exec(compile(s_,HB_+'/fit2.py','exec')); EB=np.r_[0,40:121:5]
yy=(2026,) if ARG_[1]=='2026' else (2024,2025); d=real(yy); d=d if ARG_[1]=='2026' else d[d.game_pk.values%2==1]; d=d.sample(min(len(d),260000),random_state=5).reset_index(drop=True); g['d']=d; write(d); m=fair(d); FB=[8,18,23,28,33,38,43,48,60]
print('##',ARG_[1],'fair',len(m)); q5=lambda x:x.kp.quantile(QQ).values
print('MLB kept by place met',FB); [print('   %2.0f'%(100*q),T([m[m.front.between(a,b)].kp.quantile(q) for a,b in zip(FB,FB[1:])],'%.3f')) for q in QQ]
E_={}
for nm in ARG_[2:]:
    p=json.load(open(HB_+('/../r24-07b2g2a/out/fit-place.json' if nm=='d1' else '/out/fit-%s.json'%nm))); e=bench(p,'r'); x=fair(e); x['mt']=1; print('\n%s: exit fit %.2f; squared up all %+.1f'%(nm,wrong(x.ev,m.ev,EB),100*((x.kp>=.8).mean()-(m.kp>=.8).mean())),'' if len(yy)==1 else '| 2024 %.2f, 2025 %.2f'%tuple(wrong(x[d.yr.values[x.index]==y].ev,m[m.yr==y].ev,EB) for y in yy))
    [print('   %2.0f by place met, less'%(100*q),T([x[x.front.between(a,b)].kp.quantile(q)-m[m.front.between(a,b)].kp.quantile(q) for a,b in zip(FB,FB[1:])],'%+.3f')) for q in QQ]
    sq=lambda x:100*(x.kp>=.8).mean(); print('   by side (thirds and off)',T([sq(x[x.ins.between(a,b)])-sq(m[m.ins.between(a,b)]) for a,b in zip([-2,-.85,-.28,.28,.85],[-.85,-.28,.28,.85,2])],'%+.1f'),'| kinds',T([sq(x[x.t==t])-sq(m[m.t==t]) for t in range(8)],'%+.1f'))
    c=lambda x:np.digitize(x.ins,S2)*1000+np.digitize(x.z,H2)*100; o=[]
    for t in range(8):   # the kind at MLB's own mix of side, height (and depth met): cells of all kinds of ours carried
        a,b=m[m.t==t],x[x.t==t]; k=lambda x:c(x)+np.digitize(x.front,[23,30,37]); A,B=(a.kp>=.8).groupby(k(a)).agg(['mean','size']),(b.kp>=.8).groupby(k(b)).agg(['mean','size']); j=A.join(B,lsuffix='m').dropna(); j=j[(j.sizem>=20)&(j['size']>=20)]; o.append(100*np.average(j['mean']-j['meanm'],weights=j.sizem))
    print('   kinds at the same side, height and depth met',T(o,'%+.1f'),'| off center only: launch less climb within 10, sq',T([sq(x[(x.t==t)&(abs(x.la-x.aa)<10)])-sq(m[(m.t==t)&(abs(m.la-m.aa)<10)]) for t in range(8)],'%+.1f'),'share of them',T([100*((abs(x[x.t==t].la-x[x.t==t].aa)<10).mean()-(abs(m[m.t==t].la-m[m.t==t].aa)<10).mean()) for t in range(8)],'%+.1f'))
    print('   depth met, 10 50 90 less, by kind',' '.join(T((x[x.t==t].front.quantile([.1,.5,.9]).values-m[m.t==t].front.quantile([.1,.5,.9]).values),'%+.1f')+' |' for t in range(8)))
