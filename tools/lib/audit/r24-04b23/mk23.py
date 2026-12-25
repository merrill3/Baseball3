# A played arm from a fit of sim23.py: h2 with the place along the bat, contact and the direction's middle.   python3 mk23.py FIT.json OUT.json
import sys,json,os; H=os.path.dirname(os.path.abspath(__file__)); p=json.load(open(sys.argv[1])); a=json.load(open(H+'/../r24-04jb4/arms/h2.json')); h=a['SWING.hit']; r=lambda x:round(float(x),4)
h.update(c1=p['c1'],s=r(p['s']),top=r(p['top']),off=r(p['off']),keep=[r(p['b0']),r(p['bw']),r(p['bp'])],edge=dict(over=r(p['eo']),pow=r(p['ep']),most=r(p['em']),lose=r(p['lose'])))
a['SWING.near']['by']['aim']={t:round(-p['md'][i]/p['c1'],3) for i,t in enumerate('FF SI FC SL ST CU CH FS'.split())}; a['SWING.dir'].update(A=r(p['A']),per=r(p['dper']),sd=r(p['dsd']),wide=r(p['wide']),soft=r(p['soft'])); h['per']=r(h['per']+p['atk'])
a['SWING.along']=dict(at=r(p['at']),per=r(p['per']),foot=r(p['foot']),up=r(p['up']),sd=r(p['sd']),hand=[r(p['hp']),r(p['hf']),r(p['hw'])],end=[r(p['es']),r(p['ea']),r(p['ew'])],over={'from':r(p['sf']),'per':r(p['sh']),'wide':r(p['wd']),'rise':r(p['rise'])})
a['SWING.timeLoss']=0; a['SWING.lateLoss']=0; json.dump(a,open(sys.argv[2],'w'),indent=0); print(h,a['SWING.along'],a['SWING.dir'])
