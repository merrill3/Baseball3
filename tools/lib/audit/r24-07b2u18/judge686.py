# 7b2u18: every judged row, guard and read of rule684.json, 614's rows, and the verdict.   python3 -W ignore judge686.py ARM 614.txt SEED ..      (called by judge684.sh read; needs nothing from Savant)
from lib686 import *; import re
if __name__=='__main__':
    arm,f6=sys.argv[1:3]; S=[int(x) for x in sys.argv[3:]]; L=json.load(open(HB+'/rule684.json')); x=rows30(arm,S); x.update(bands(arm,S)); x.update(byhand(oursT(arm,S)))
    def rows(d):
        z={}
        for k,m in d.items(): o=x[k]; z[k]=(o[0]-m[0])/np.hypot(m[1],o[1]); print('  %-52s ours %6.2f (%.2f) | MLB %6.2f (%.2f) | %+5.1f %-3s | by season %s'%(k.strip(),o[0],o[1],*m,z[k],'***' if abs(z[k])>3 else '**' if abs(z[k])>2 else '',' '.join('%.2f'%v for v in o[2])))
        return [k.strip() for k in z if abs(z[k])>2],[k.strip() for k in z if abs(z[k])>3]
    print('THE %d JUDGED ROWS: %s, seeds %s; none past three errors, at most %d past two'%(len(L['rows']),arm,' '.join(map(str,S)),L['K'])); p2,p3=rows(L['rows']); a=len(p2)<=L['K'] and not p3; print('  past two %d (%s); past three %d (%s): %s'%(len(p2),', '.join(p2) or 'none',len(p3),', '.join(p3) or 'none','PASS' if a else 'MISS'))
    print('THE GUARDS: none past three'); g2,g3=rows(L['guard']); g=not g3; print('  past three %d (%s): %s'%(len(g3),', '.join(g3) or 'none','hold' if g else 'BROKEN'))
    t=open(f6).read(); print(t.rstrip()); n2,n3=[int(v) for v in re.search(r'past two errors (\d+), past three (\d+)',t).groups()]; b=n2<=4 and n3<=1; print("  614's rows (at most four past two, at most one past three): %s"%('hold' if b else 'BROKEN'))
    print('READ, NOT JUDGED'); rows(L['read'])
    print(('BUILD SEEDS, A PROOF OF THE SCRIPT AND NO VERDICT; it would read: ' if set(S)<=set(range(675,683)) else '')+"VERDICT: %s (judged rows %s, guards %s, 614's rows %s)"%('PASS' if a and g and b else 'MISS','pass' if a else 'MISS','hold' if g else 'BROKEN','hold' if b else 'BROKEN'))
