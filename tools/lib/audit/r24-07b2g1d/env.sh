# the bench on v3: source env.sh, then run r24-07b2g1b's door.py and gates.py from their own folder
export BASELEV=/home/user/Baseball3/tools/lib/audit/r24-07b2p/arms/v3.json DUMP=/root/w/dump-v3.json SB='{"fouls":51.8,"strikeouts":23.5,"walks":8.4,"exit wrong":1.3,"launch wrong":2.2}'
export MEAS=/home/user/Baseball3/tools/lib/audit/r24-07b2g1d/out/meas.json FT=1.1   # FT: the bench reads fouls .8 under our seasons (51.0 v 51.8), so the fit aims that much lower
