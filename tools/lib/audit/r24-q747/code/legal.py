import json,sys
A='/home/user/Baseball3/tools/lib/audit/r24-07b2y3d2/arms/'
KINDS=['fumble','wild','catch','dropOut','dropIn']
for arm in ['y7','y7n','y7f']:
    d=json.load(open(A+arm+'.json'))
    B=d.get('ERR.bases')
    print('==',arm,'kinds:',sorted(B.keys()) if B else None, 'steal:', json.dumps(d.get('ERR.steal')))
    if not B: continue
    tot=0; viol={}
    def v(kind,o,s,what):
        viol[(kind,o,s,what)]=viol.get((kind,o,s,what),0)+1
    for kind in B:
        W=B[kind]
        if not isinstance(W,list) or len(W)!=2: print(' bad outs dim',kind, type(W), len(W) if hasattr(W,'__len__') else ''); continue
        nlist=0; maxlen=0; minsum=9; maxsum=0; dup=0; zero=0
        for o in range(2):
            if len(W[o])!=8: v(kind,o,-1,'states!=8:%d'%len(W[o]))
            for s in range(len(W[o])):
                L=W[o][s]
                if not isinstance(L,list) or not L: v(kind,o,s,'empty/missing'); continue
                nlist+=1; maxlen=max(maxlen,len(L))
                sm=sum(e[0] for e in L); minsum=min(minsum,sm); maxsum=max(maxsum,sm)
                if abs(sm-1)>1e-6: v(kind,o,s,'sum')
                seen=set()
                for e in L:
                    tot+=1
                    if len(e)!=5: v(kind,o,s,'len'); continue
                    sh,b,e1,e2,e3=e
                    if not (isinstance(sh,(int,float)) and sh>0): zero+=1; v(kind,o,s,'share<=0')
                    if sh>1: v(kind,o,s,'share>1')
                    key=(b,e1,e2,e3)
                    if key in seen: dup+=1; v(kind,o,s,'dup')
                    seen.add(key)
                    if not (isinstance(b,int) and 1<=b<=4): v(kind,o,s,'batter'); continue
                    ends=[e1,e2,e3]; prev=b; ok=True
                    for i in range(3):
                        on=bool(s>>i&1); x=ends[i]
                        if (x is None)!=(not on): v(kind,o,s,'null-mismatch'); continue
                        if x is None: continue
                        if not (isinstance(x,int) and 1<=x<=4): v(kind,o,s,'range'); continue
                        if x<i+1: v(kind,o,s,'backward')
                        if x<prev: v(kind,o,s,'passed')
                        elif x==prev and x<4: v(kind,o,s,'same-base')
                        prev=x
                    # forced
                    if s&1 and e1 is not None and e1<2: v(kind,o,s,'forced1')
                    if (s&3)==3 and e2 is not None and e2<3: v(kind,o,s,'forced2')
                    if s==7 and e3 is not None and e3<4: v(kind,o,s,'forced3')
        print(' %-8s lists %d maxlen %d sum range %.9f..%.9f dups %d'%(kind,nlist,maxlen,minsum,maxsum,dup))
    print(' endings total',tot,'violations',sum(viol.values()))
    for k,n in sorted(viol.items()): print('   ',k,n)
