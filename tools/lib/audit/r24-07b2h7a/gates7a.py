# part 3: every gate for a list of fits, on odd games, by year.   python -W ignore gates7a.py NAME..   (today, steep: 617's steeper drag)
import sys; A=sys.argv[1:]; sys.argv=['x','none']; src=open(__file__.replace('gates7a','part3')).read().split("DF,SF=")[0]; exec(src,globals()); PS={}
for n in A:
    q=dict(T0) if n=='today' else dict(T0,drag=.9424,lift=.9089,powD=.2814) if n=='steep' else json.load(open(OUT7+'fit-%s.json'%n))['x']
    u,v=deals(D,4,**kn(q)),deals(S,4,**kn(q)); print('\n## '+n,{a:round(b,3) for a,b in q.items()})
    for y,h in (('2024',lambda d:d.y==2024),('2026',lambda d:d.y==2026),('24+26',lambda d:d.y!=2025),('2025',lambda d:d.y==2025)):
        o=lambda d:(h(d)&(d.game_pk%2==1)).values; a,b,c=cells(u,v,o(D),o(S)); F,Z,V,HG=feet(u,o(D)),secs(v,o(S)),five(u,o(D)),hang(v,o(S)); e=lambda x,g:int(np.nansum(abs(x)>g))
        print('%-5s out: feet %d, secs %d, sides %d, hang sides %d, speed %d of 30 | feet'%(y,e(F,3.045),e(Z,.0505),e(V,1.55),e(HG,.0505),e(c,3.045)),T(F,'%+4.1f'),'| secs',T(Z,'%+5.2f'),'| sides',T(V,'%+4.1f'),'| hang',T(HG,'%+5.2f'))
        if y=='24+26':
            print('   feet by side, launch 15 25 30 35 40:',' / '.join(T(i,'%+4.1f') for i in a)); print('   seconds by side (less the made world), launch 25 30 35-49:',' / '.join(T(i,'%+5.2f') for i in b)); print('   feet by speed 64 76 84 90 95 100, launch 15 25 30 35 40:',' / '.join(T(i,'%+4.1f') for i in c),flush=True)
