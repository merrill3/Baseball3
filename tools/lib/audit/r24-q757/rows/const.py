import sys,numpy as np; sys.path.insert(0,__file__.rsplit('/',1)[0]); from lib import packet
P=packet(); n=dict(A=0,B=0,C=0,D=0,E=0,F=0); tot=0; w1=0; w2=0
print('the unconditional rows (no step, no kind, no hold): packet\'s INPUT half, JUDGED, error, and input less judged in errors (all read from out/rows.txt)')
for (g,nm),v in P.items():
    n[g]+=1
    if g in 'CEF':
        z=(v['input']-v['judged'])/max(v['err'],1e-9); tot+=1; w1+=abs(z)<=1; w2+=abs(z)<=2; print('  %s | %-34s input %8.3f judged %8.3f error %.3f %s | %+.1f'%(g,nm,v['input'],v['judged'],v['err'],v['flag'],z))
print('rows a group',n,'| unconditional rows',tot,'| a candidate set to the INPUT value lands within one error of JUDGED in',w1,'and within two in',w2)
# rows at a step: how much of the nine steps a straight line (the input's form) already gives: judged rows less the judged rows' own weighted line, in errors
