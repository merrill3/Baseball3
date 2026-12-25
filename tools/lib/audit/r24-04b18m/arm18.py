# An arm with the bend, the lines, the spots and a refitted direction.   python3 arm18.py BASE.json OUT.json FLIGHT.json 'c=..,D=..' ['BALL.corner=28,...']
import sys,json; a=json.load(open(sys.argv[1])); f=json.load(open(sys.argv[3])); q=dict((k,float(v)) for k,v in (z.split('=') for z in sys.argv[4].split(',')))
a.update({'SWING.pullAt0':-round(q['c'],2),'SWING.depthLine':dict(per=round(q['D'],3),at=30),'SWING.insidePull':round(q['I'],2),'SWING.evPull':round(q['E'],2),'SWING.topLoose':round(q['W'],2),'SWING.sprayLA':round(q['S'],3),'SWING.sprayTop':round(q['S'],3),'SWING.sprayCap':round(q['C'],1),'BAT.sprayNoise':round(q['N'],1),'SWING.sprayBase':q.get('B',0.),'SWING.foulLine':90,'BALL.lines':True,'BALL.fielded':True,'BALL.bend':dict(w=f['w'],at=f['at'],hop=0,tilt=1,drag=f['sdrag'])})
for k in ('drag','lift','liftFull','sliceLift','hookLift','hookFrom','hookTo'): a['BALL.'+k]=f[k]
for z in (sys.argv[5].split(',') if len(sys.argv)>5 else []): k,v=z.split('='); a[k]=json.loads(v)
json.dump(a,open(sys.argv[2],'w'),indent=1)
