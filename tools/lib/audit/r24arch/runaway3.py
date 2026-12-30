# The architect, after runaway2.py: early breaks and big jumps per CHANCE (Savant's running table: n_init, chances to go to second), by the runner's speed. Counts only.
import json,glob,csv,collections,statistics as st
SP={}
for y in (2024,2025,2026):
    for r in csv.DictReader(open('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig')):
        try: SP[(y,r['player_id'])]=float(r['sprint_speed'])
        except: pass
band=lambda v:'under 26' if v<26 else('26 to 27' if v<27 else ('27 to 28' if v<28 else ('28 to 29' if v<29 else '29 and up')))
O=collections.defaultdict(lambda:[0,0,0,0,0,0]); miss=0      # chances, tries, picked off, early breaks, big jumps, caught
for y in (2024,2025,2026):
    for r in csv.DictReader(open('/root/w/sv/run-2B-%d-All.csv'%y,encoding='utf-8-sig')):
        v=SP.get((y,r['player_id']))
        if v is None: miss+=int(float(r['n_init'] or 0)); continue
        o=O[band(v)]; o[0]+=int(float(r['n_init'] or 0)); o[2]+=int(float(r['n_pk'] or 0))
T={}
for f in sorted(glob.glob('/root/w/svc/*.json')):
    for r in json.load(open(f))['data']:
        if r.get('target_base')!='2B' or r.get('r_primary_lead') in (None,'') or r.get('is_sba_delayed'): continue
        T[r['play_id']]=r
A=list(T.values()); m=st.mean(float(r['r_primary_lead']) for r in A)
for r in A:
    v=SP.get((int(r['year']),str(r['runner_id'])))
    if v is None: continue
    x=float(r['r_primary_lead'])-m; o=O[band(v)]; o[1]+=1; o[3]+=x>=12; o[4]+=6<=x<12; o[5]+=1 if r.get('is_runner_cs') else 0
print('chances without a sprint speed, left out: %d'%miss)
print('by the runner\'s speed: chances | of 1,000 chances: tries, EARLY BREAKS (12 ft+), BIG JUMPS (6 to 12 ft), the other tries, picked off | caught of 100 tries')
for b in ('under 26','26 to 27','27 to 28','28 to 29','29 and up'):
    o=O[b]; n=o[0]
    if n: print('  %-10s %7d | %6.2f  %5.3f (%d)  %5.3f (%d)  %6.2f  %5.2f | %5.1f'%(b,n,1000*o[1]/n,1000*o[3]/n,o[3],1000*o[4]/n,o[4],1000*(o[1]-o[3]-o[4])/n,1000*o[2]/n,100*o[5]/o[1] if o[1] else 0))
