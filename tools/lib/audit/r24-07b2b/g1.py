from game import *
d=rows('/root/w/recc/c-201.f32','/root/w/recc/c-202.f32'); M=M26(); print('MLB        ',line5(M[0],M[1])); r=d.r.values; n=len(d)/100; H=lambda l,w:np.histogram(l,E,weights=w*1.)[0]/n; print('base played',line5(H(d.la,r==2),H(d.la,r<2)),'glanced %.1f'%((r==0).mean()*100))
G=geo(d); print('collision check: launch, mine less the game\'s (fair balls): %.2f sd %.2f'%((G['la']-d.la)[r==2].mean(),(G['la']-d.la)[r==2].std()),'| line %.2f'%G['line'].mean(),'| x mean %.2f sd %.2f'%(d.x.mean(),d.x.std()))
for t,c in (('base told',(1.4315,3.908,0)),('1.65',(1.65,4.5,0)),('one+line',(1.184,4.645,.567)),('1.55',(1.55,4.6,0)),('1.6 line',(1.10,4.645,.567))):
    a,b,k,_=told(d,c); print('%-11s'%t,line5(a,b),'glanced %.1f'%((1-k).mean()*100)); show(a,b,M,t)
for i,t in enumerate(T): j=d.t==i; q=d[j]; print(t,'x mean %.2f sd %.2f'%(q.x.mean(),q.x.std()),end=' | ')
print(); a,b,k,_=told(d,(1.184,4.645,.567)); print('fair M',f_(M[0])); print('fair r',f_(a)); print('foul M',f_(M[1])); print('foul r',f_(b))
