# What a joint may do, in one place: audit.py checks against it, stance.py's guard keeps to it. A limit is the mean of a measured group plus about one spread (a supple one in six), degrees unless it says otherwise.
# Read from search summaries and abstracts, not whole papers, unless it says so. 'no source': kept from the first session, by judgement.
LIMITS=dict(
 wrist=(81,'hand against forearm, whichever way: wrist extension 67 +-14 in adults (goniometer study, PMC6535937, table 2)'),
 palm=(67,'palm bent back or forward: extension 67 +-14, flexion 74 in the same study; its mean, because the hand is also gripping'),
 forearm=(80,'turn from neutral each way: professional position players 70 +-8 thumb in, 82 +-7 thumb out (PMC9214907)'),
 elbow=(140,'the low end of two common clinical tables, 140 to 150 (from card 2c)'),
 knee=(140,'the same tables, 135 to 150; it was 125, tighter than any source'),
 neck=(81,'chin from chest: 71 +-10 in 300 people aged 18 to 29 (goniometer, 2023, PMC9967952); it was 85'),
 twist=(56,'chest from hips: 53 in Morishita\'s measured hitter; 55 +-6 in elite pitchers and 46 +-9 in batters (Fleisig 2013 abstract)'),
 ankle=(50,'shin forward over a flat foot: no source'),
 footturn=(62,'foot from hips: no source'),
 kneetoe=(55,'knee from its own toe, seen from above: no source'),
 grip=(8,'degrees past the nearest way an arm can hold the bat (motion.py strain): a tolerance'))
L={k:v[0] for k,v in LIMITS.items()}
if __name__=='__main__':
    for k,(v,s) in LIMITS.items(): print(f'{k:9} {v:4} {s}')
