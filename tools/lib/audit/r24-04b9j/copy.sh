#!/bin/sh
# One salted copy with every lever of 4b9, 4b9b and 4b12 (all off until set) and the probes: with no levers it plays as today's engine.   copy.sh NEW_FOLDER     from the repo's root
set -e; D=./tools/lib/audit; node $D/rule/season.js prepare $1
for p in r24-04b9/trial.patch r24-04b9/reader/one.patch r24-04b9b/meet.patch; do patch -p1 -s -d $1 < $D/$p; done
python3 $D/r24-04b12/lever.py $1; python3 $D/r24-04b9/probe9.py $1; python3 $D/r24-04b12/probe12.py $1
sed -i 's/(g.strikes >= 2 ? S.fairShare.two : 1)/(g.strikes >= 2 ? S.fairShare.two : g.strikes === 1 \&\& S.fairShare.one || 1)/' $1/js/core/pitch.js; grep -c 'S.fairShare.one || 1' $1/js/core/pitch.js   # the probe's core learns the one-strike share
