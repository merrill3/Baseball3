# builds my own small tables from the search files + j.pkl. No text kept.
import glob,numpy as np,pandas as pd
W='/root/w/'; S='/tmp/claude-0/s/436410762147/scratchpad/v34/sweep745/'
J=pd.read_pickle(W+'j.pkl'); J=J.drop_duplicates(['game_pk','at_bat_number']).set_index(['game_pk','at_bat_number'])[['tx','ty','sx','sy','ft','pos','way']]
PW=['pitcher','catcher','first baseman','second baseman','third baseman','shortstop','left fielder','center fielder','right fielder']
L=[]
for f in sorted(glob.glob(W+'bip/bip-*.csv')):
    d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed hit_location des home_team game_year events hc_x hc_y stand game_pk at_bat_number bb_type on_1b on_2b on_3b outs_when_up'.split())
    s=d.des.fillna(''); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~s.str.lower().str.contains('bunt')&(d.home_team!='COL')]; s=d.des.fillna('')
    first=s.str.extract(r'^(.*?)(?:, deflected by|\. )',expand=False).fillna('')
    of=s.str.contains('deflected by')&first.str.contains(r'\bto (?:left|center|right) fielder')
    to=pd.Series(0,index=d.index); dfl=pd.Series(0,index=d.index)
    for i,w in enumerate(PW):
        to[first.str.contains(r'\bto '+w)&(to==0)]=i+1
        dfl[s.str.contains('deflected by '+w)&(dfl==0)]=i+1
    # the first fielder named in an out's chain: "<role> Name to <role>" : count the roles named in the first sentence, in order
    sent=s.str.split(r'\.\s',n=1).str[0].fillna('')
    pos_=[sent.str.find(w) for w in PW]; P=np.array([p.values for p in pos_]).T; P=np.where(P<0,10**6,P); firstrole=np.where(P.min(1)<10**6,P.argmin(1)+1,0); nroles=(P<10**6).sum(1)
    L.append(pd.DataFrame(dict(gp=d.game_pk.values,ab=d.at_bat_number.values,ev=d.launch_speed.values,la=d.launch_angle.values,man=d.hit_location.fillna(0).astype(int).values,y=d.game_year.values,e=d.events.values,bb=d.bb_type.values,
        x=((d.hc_x-126)*2.375).values,z=((205-d.hc_y)*2.375).values,defl=s.str.contains('deflected by').values,of=of.values,to=to.values,dfl=dfl.values,firstrole=firstrole,nroles=nroles,
        bases=(d.on_1b.notna()*1+d.on_2b.notna()*2+d.on_3b.notna()*4).values,outs=d.outs_when_up.values)))
m=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last').reset_index(drop=True); m=m.join(J,on=['gp','ab']).drop(columns=['gp','ab'])
m['hit']=m.e.isin(['single','double','triple'])
m.to_pickle(S+'low.pkl'); print(len(m),'low balls; tracked joined',int(m.tx.notna().sum()),'by year',m.groupby('y').size().to_dict())
