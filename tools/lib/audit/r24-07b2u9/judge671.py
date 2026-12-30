# 7b2u9: the verdict's reader: every row of rule670.json and the verdict; 614's rows by 659a's rule.   python3 -W ignore judge671.py DIR ARM SAVED614.json SEED ..      (called by judge670.sh read; needs nothing from Savant)
import subprocess; from read671 import *
if __name__=='__main__':
    D,arm,sv=sys.argv[1:4]; S=[int(x) for x in sys.argv[4:]]; L=json.load(open(H+'/rule670.json')); x=ourrows(D,arm,S); print('THE JUDGED ROWS: %s, seeds %s; rule: none past three errors, at most %d past two'%(arm,' '.join(map(str,S)),L['K']))
    def rows(d):
        z={}
        for k,m in d.items(): o=x[k]; z[k]=off(m,o); print('  %-42s MLB %6.2f (%.2f) | ours %6.2f (%.2f) | %+5.1f %-3s | by season %s'%(k.strip(),*m,o[0],o[1],z[k],'***' if abs(z[k])>3 else '**' if abs(z[k])>2 else '',' '.join('%.2f'%v for v in o[2])))
        return [k.strip() for k in z if abs(z[k])>2],[k.strip() for k in z if abs(z[k])>3]
    p2,p3=rows(L['rows']); a=len(p2)<=L['K'] and not p3; print('  past two %d (%s); past three %d (%s): %s'%(len(p2),', '.join(p2) or 'none',len(p3),', '.join(p3) or 'none','PASS' if a else 'MISS'))
    print('FITTED OR READ (a guard: printed, not in the verdict)'); g2,g3=rows(L['guard']); print('  past two %d, past three %d (%s)'%(len(g2),len(g3),', '.join(g3) or 'none'))
    t=subprocess.run([sys.executable,'-W','ignore','-c',"import sys,runpy; sys.path.insert(0,'%s'); import rows671; sys.argv=['r614.py']+sys.argv[1:]; runpy.run_path('%s/../r24-07b2u6/r614.py',run_name='__main__')"%(H,H),D,arm,sv]+[str(s) for s in S],capture_output=True,text=True).stdout; print(t.rstrip()); n2,n3=[int(v) for v in __import__('re').search(r'past two errors (\d+), past three (\d+)',t).groups()]; b=n2<=4 and n3<=1; print("  614's rows (659a as eased by 671a before the judged seeds were played: at most four past two, at most one past three): %s"%('PASS' if b else 'MISS'))
    print(('BUILD SEEDS, A PROOF OF THE SCRIPT AND NO VERDICT; it would read: ' if set(S)<={675,676,677,678} else '')+'VERDICT: %s (judged rows %s, 614\'s rows %s)'%('PASS' if a and b else 'MISS','pass' if a else 'MISS','pass' if b else 'MISS'))
