#!/bin/sh
# 7b2g1: one set of sizes told on paper: the kinds fitted again, then every curve.   sh one.sh NAME OWN SD '{"per":..}'   (over q-3.8.json; writes /root/w/t-NAME.json)
cd "$(dirname "$0")"; python3 -c "import json,sys; q=json.load(open('/root/w/q-3.8.json')); q.update(json.loads(sys.argv[2])); json.dump(q,open('/root/w/s-%s.json'%sys.argv[1],'w'))" $1 "$4"
P="python3 -W ignore"; $P fit2.py /root/w/s-$1.json $2 $3 /root/w/t-$1.json > /root/w/t-$1.log; { echo "== $1 $2 $3 $4"; grep direction, /root/w/t-$1.log; $P tell46.py short x=/root/w/t-$1.json | sed -n '/^x /,$p'; } > /root/w/t-$1.txt
