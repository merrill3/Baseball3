# 7b2o part 1 and 2: the groups the phrases fall into, one flag a play a kind (a play may hold several), counted by year and priced. python3 -I -W ignore kinds.py > out/kinds.txt     (after extract.py). kinds(x) is used by the other readers.
import pandas as pd,numpy as np,re
CH=r'(?:<\w+> to )+<\w+>'
def kinds(x):
    t=x.t; e=x.events.fillna(''); has=lambda r:t.str.contains(r,regex=True); K={}
    err=has(r'(?:fielding|throwing|catch|interference|dropped throw|dropped) error'); hit=e.isin(['single','double','triple','home_run']); bunt=has(r'\bbunt'); air=has(r'\b(?:flies|lines|pops|sacrifice fly)\b')
    roe=has(r'\{B\} reaches on a (?:fielding|throwing|missed catch|dropped)')|(e=='field_error'); inf=r'<(?:P|C|1B|2B|3B|SS)>'
    f=has(r'\{B\} reaches on a fielding error'); up=x.bb_type.isin(['fly_ball','popup','line_drive']); of=has(r'reaches on a fielding error by <(?:LF|CF|RF)>')
    K['error: batter reaches, a grounder misplayed']=f&~up&~of; K['error: batter reaches, a ball in the air dropped']=f&up; K['error: batter reaches, a grounder misplayed by an outfielder']=f&~up&of
    K['error: batter reaches, thrown']=has(r'\{B\} reaches on a throwing error')
    K['error: batter reaches, catch of a throw missed']=has(r'\{B\} reaches on a missed catch')
    ab=err&~roe
    K['error on a hit, an extra base']=ab&hit
    K['fielder\'s choice, nobody out, with an error']=ab&(e=='fielders_choice')
    K['error on an out']=ab&~hit&(e!='fielders_choice')&~e.isin(['strikeout','walk','hit_by_pitch','catcher_interf','truncated_pa','strikeout_double_play'])
    K['error on a strikeout or walk']=ab&e.isin(['strikeout','walk','hit_by_pitch','strikeout_double_play'])
    K['batter out trying for more on his hit']=hit&(x.eB==0)
    rout=((x.e1==0)|(x.e2==0)|(x.e3==0)); 
    K['runner out on a hit']=hit&rout&~has('hit by batted')
    K['runner hit by a batted ball']=has('hit by batted')
    inair=e.isin(['double_play','triple_play','sac_fly_double_play','field_out','sac_fly'])&air&~bunt
    own=((x.e1==0)&(x.a1==1))|((x.e2==0)&(x.a2==2))|((x.e3==0)&(x.a3==3)); past=((x.e1==0)&(x.a1>1))|((x.e2==0)&(x.a2>2))|((x.e3==0)&(x.a3>3))
    K['runner doubled off after a catch']=inair&own
    K['runner out advancing after a catch']=inair&past&~own
    K['fielder\'s choice, nobody out, no error']=(e=='fielders_choice')&~err
    K['runner out at the next base, not forced']=(e=='fielders_choice_out')
    K['ground double play not through second']=(e=='grounded_into_double_play')&~has(r'out at b2')
    K['infield fly']=has('infield fly rule')
    K['ball in the air falls, runner forced']=e.isin(['force_out'])&has(r'(?:flies|lines|pops) into a force')
    K['deflected, a hit']=hit&has('deflected by'); K['deflected, an out by two fielders']=(e=='field_out')&has(r'\{B\} grounds out(?: \w+)?, <\w+> to <\w+> to <1B>')
    K['sacrifice bunt']=e.isin(['sac_bunt','sac_bunt_double_play']); K['bunt hit']=bunt&hit; K['bunt, an out, no sacrifice']=bunt&~hit&~e.isin(['sac_bunt','sac_bunt_double_play','strikeout'])&~roe; K['strikeout on a foul bunt']=has('foul bunt')
    K['intentional walk']=(e=='intent_walk'); K['ground-rule double']=has('ground-rule double'); K['fan interference']=has('on fan interference')
    K['batter interference']=has('batter interference'); K['runner interference']=has('runner interference'); K['obstruction']=has(r'interference error|obstruction'); K['catcher interference']=(e=='catcher_interf')
    K['strike three gets away, batter on first']=e.isin(['strikeout','strikeout_double_play'])&(x.eB>0); K['strike three dropped, out at first']=e.isin(['strikeout'])&has(r'<C> to <1B>')&~(x.eB>0)
    K['strikeout and a runner out']=(e=='strikeout_double_play')
    K['batter takes second on the throw']=(e=='single')&(x.eB==2)&~err&~K['batter out trying for more on his hit']
    K['inside-the-park home run']=has('inside-the-park'); K['triple play']=(e=='triple_play')|has('triple play')
    K['double play by one fielder']=has('unassisted double play')
    K['throws among four or more (a rundown)']=has(r'(?:<\w+> to ){3,}<\w+>')
    K['automatic strike or ball ends it']=has(r'automatic')
    K['review, call turned']=has(r'overturned'); K['review, call stands']=has(r'(?:challenged|reviewed)[^:]*(?:upheld|confirmed|stands)')
    K['steal, wild pitch or out on the bases with the last pitch']=e.isin(['strikeout','walk','strikeout_double_play'])&has(r'steals|wild pitch|passed ball|caught stealing|picked')
    K['no batter finished (inning ended on the bases)']=(e=='truncated_pa')
    return pd.DataFrame(K)
# phrases a routine play is made of
A=r'(?: (?:sharply|softly))?'; B=r'(?:\s?(?:soft|sharp))?\s?'
RO=[r'\{B\} (?:strikes out swinging|called out on strikes|strikes out on a foul tip|walks|hit by pitch)',r'(?:\{[B123]\}|N) (?:scores|to b[123]|out at (?:b[123]|home))',r'\{B\} (?:grounds|flies|lines|pops) out'+A+r'(?: to <\w+>|, '+CH+r')(?: in foul territory)?',
  r'\{B\} (?:singles|doubles \(#\)|triples \(#\)) on an? (?:soft |sharp )?(?:line drive|ground ball|fly ball|pop up) to <\w+>',r'\{B\} (?:homers \(#\) on an? .* to|hits a grand slam \(#\) to) (?:left|right|center|left center|right center) field',
  r'\{B\} grounds into a (?:force out|double play)(?:, '+CH+r'|, fielded by <\w+>)?',r'\{B\} out on a sacrifice fly to <\w+>(?: in foul territory)?']
KN=r"error|deflected|bunt|fielder's choice|on the throw|out at|infield fly|challenged|reviewed|interference|steals|caught stealing|wild pitch|passed ball|unassisted|into an? (?:unassisted |sacrifice )?(?:double play|force out|triple play)|ground-rule|inside-the-park|intentionally|automatic|strikes out swinging, |called out on strikes, |hit by batted|reaches on|lines out|flies out|pops out"
def leftover(x):
    ro=re.compile('^(?:'+'|'.join(RO)+r')\.?$'); kn=re.compile(KN); o=[]
    for t in x.t:
        o.append(next((s for s in re.split(r'(?<=[.:])\s+',t) if s and not ro.match(s) and not kn.search(s)),''))
    return pd.Series(o,index=x.index)
def price(x,m,pool):
    """mean price against a pool's mean in the same bases and outs, and against nothing"""
    a=x[m&x.w.notna()]; 
    if pool is None or not len(a): return a.w.mean(),np.nan
    p=x[pool&~m&x.w.notna()].groupby(['occ','outs_when_up']).w.mean(); z=a.w-p.reindex(pd.MultiIndex.from_arrays([a.occ,a.outs_when_up])).values
    return a.w.mean(),np.nanmean(z)
def pools(x,K):
    e=x.events.fillna(''); hit=e.isin(['single','double','triple']); outb=e.isin(['field_out','force_out','grounded_into_double_play','double_play','fielders_choice_out']); airo=e.isin(['field_out','sac_fly'])&x.t.str.contains('flies|lines|pops|sacrifice fly'); so=e.eq('strikeout')
    return outb,hit,airo,so
if __name__=='__main__':
    x=pd.read_pickle('/root/w/x.pkl'); K=kinds(x); ys=sorted(x.y.unique()); G=x.groupby('y').game_pk.nunique(); PA=x.groupby('y').size(); e=x.events.fillna('')
    outb,hit,airo,so=pools(x,K); FAM={'batter reaches':outb,'after a catch':airo,'infield fly':airo,'strike three gets':so,'strikeout and a':so,'ground-rule':e.eq('double')}
    print('games',G.to_dict(),'plate appearances',PA.to_dict()); print('counts are a league-season of 2,430 games; price is runs a play, then runs a league-season; "against" is the same bases and outs without the kind'); print('%-62s'%'kind','  '.join('%6d'%y for y in ys),'   all  per 10k  outs/play  price  against(pool)  runs/season')
    for k in K:
        c=[K[k][x.y==y].sum()*2430/G[y] for y in ys]; al=K[k].sum()*2430/G.sum(); m=K[k]
        pool=next((v for a,v in FAM.items() if a in k),None); nm='outs' if pool is outb else 'air outs' if pool is airo else 'strikeouts' if pool is so else 'doubles'
        if k in('error on a hit, an extra base','batter out trying for more on his hit','runner out on a hit','batter takes second on the throw'):
            z=[]; 
            for h in ('single','double','triple'):
                q=e.eq(h); s=x[m&q&x.w.notna()]
                if len(s): z+= [(price(x[q],m[q],q[q])[1],len(s))]
            ag=sum(a*b for a,b in z)/max(1,sum(b for a,b in z)); nm='the same hit'; w=price(x,m,None)[0]
        else: w,ag=price(x,m,pool)
        o=(x.outs2-x.outs_when_up)[m].mean(); r=ag if ag==ag else w
        print('%-62s'%k,'  '.join('%6.0f'%v for v in c),'%6.0f %7.1f %8.2f %8.2f'%(al,1e4*m.sum()/len(x),o,w),('%8.2f (%s)'%(ag,nm)).ljust(24) if ag==ag else ' '*24,'%7.0f'%(r*al))
    odd=K.any(axis=1); lo=leftover(x); lo[e=='truncated_pa']=''; print('\nplays with any kind %.1f of 100; with two or more %.1f'%(100*odd.mean(),100*(K.sum(axis=1)>1).mean()))
    # the honest rest: a play with a phrase that isn't a routine play's and that stands in no kind
    ro=re.compile('^(?:'+'|'.join(RO)+r')\.?$'); no=~odd&(e!='truncated_pa'); re2=pd.Series([next((s for s in re.split(r'(?<=[.:])\s+',t) if s and not ro.match(s)),'') for t in x.t[no]],index=x.index[no]); re2=re2[re2!='']
    print('EVERYTHING ELSE: %d plays, %.0f a league-season, %.2f of 100 of the plays in a kind'%(len(re2),len(re2)*2430/G.sum(),100*len(re2)/odd.sum())); print(re2.value_counts().head(25).to_string())
    z=(lo!='')|((x.t=='')&(e!='truncated_pa')); print('plays holding a phrase no group takes: %d, %.2f of 100 of the plays that are in a kind; no words at all: %d'%((lo!='').sum(),100*(lo!='').sum()/odd.sum(),((x.t=='')&(e!='truncated_pa')).sum())); print(lo[lo!=''].value_counts().head(40).to_string())
