# 7b2f22 (691), chosen after the paper was seen: chops at -65 to -51 by exit speed: the mix of direction, his share in each, and ours on MLB's mix; today, take 1.3, early .3 with wide 18.   python3 -I -W ignore why22.py sets.json
import sys; sys.argv=[sys.argv[0],sys.argv[1],'none']
exec(open(__file__.replace('why22','fit22')).read().split('if sys.argv[2]==')[0])
a=np.degrees(np.arctan2(P20.x.values,P20.yy.values)); E=[0,8,20,30,99]; IX=(0,5,[i for i,s in enumerate(S) if s=={"early":.3}][0])
for s in range(3):
    k=(mb==1)&(ms==s)&(mm<6); w=np.array([(k&(abs(a)>=u)&(abs(a)<v)).sum() for u,v in zip(E,E[1:])]); p=np.array([(mm[k&(abs(a)>=u)&(abs(a)<v)]==0).mean() for u,v in zip(E,E[1:])]); w=w/w.sum(); print(SN[s],'MLB mix by |deg| 0 8 20 30+:',np.round(100*w),'his share',np.round(100*p),'all %.0f'%(100*(w*p).sum()))
    for i in IX:
        o=np.degrees(np.arctan2(R[:,6+5*i],R[:,7+5*i])); q=(rb==1)&(rs==s)&(W(i)>=0); z=np.array([(q&(abs(o)>=u)&(abs(o)<v)).sum() for u,v in zip(E,E[1:])]); h=np.array([(W(i)[q&(abs(o)>=u)&(abs(o)<v)]==0).mean() for u,v in zip(E,E[1:])]); z=z/z.sum(); print('  ',S[i],'mix',np.round(100*z),'share',np.round(100*h),'all %.0f; on MLB mix %.0f'%(100*(z*h).sum(),100*(w*h).sum()))
