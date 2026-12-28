# 7b2g1h: fit a point as m4 to m6 were fitted, the place's own side number held, then every gate.   bash fit7.sh m7 bNN
P=$1; cd /home/user/Baseball3/tools/lib/audit/r24-07b2g1b; . ../r24-07b2g1d/env.sh; export SWEEP=1 PAIR=1 EW=.45 HELD=ins BENCH=/root/w/$2 MEAS=$(realpath ../r24-07b2g1h/out/meas-$P.json); O=$(realpath ../r24-07b2g1h/out)
python3 -W ignore door.py l$P m4 c twos widen reach keep bat flat onea top > /root/w/l$P.log 2>&1; (cd ../r24-07b2g1d; python3 -W ignore reach.py l$P $P > /dev/null); rm -f out/door-l$P.json
for y in "" 2026; do (cd ../r24-07b2g1e; python3 -W ignore pairgates.py $P $y all > $O/pairgates-$P$y.txt); python3 -W ignore gates.py $P $y > $O/gates-$P$y.txt; done; echo done $P
