#!/bin/sh
# 7b2pt2 (727): a scratch copy of the audit folder, where every older reader and fetcher is run, so nothing is written in the repository's older steps.   sh mirror.sh     Then the fetchers in it: curl's own User-Agent, one try, stop at a refusal.
R=$(cd "$(dirname "$0")/../../../.." && pwd); M=/root/w/m; rm -rf $M; mkdir -p $M/tools/lib; cp -r $R/js $R/index.html $M/; cp $R/tools/*.js $M/tools/; cp $R/tools/lib/*.js $M/tools/lib/; cp -r $R/tools/lib/audit $M/tools/lib/; cd $M/tools/lib/audit
sed -i 's/ -A "Mozilla\/5.0"//; s/ -A Mozilla\/5.0//; s/for i in 1 2 3 4; do curl/for i in 1; do curl/' r24-07b2f/fetch.sh r24-07b2f16/fetch16.sh r24-07b2f23/fetch23.sh
P=$R/tools/lib/audit/r24-07b2pt1/arms; mkdir -p /root/w/arms /root/w/oaa; for a in off t16f e4 joined joinedn; do cp $P/$a.json /root/w/arms/; done
for a in t16f e4; do node -e 'const a=JSON.parse(require("fs").readFileSync(process.argv[1]));a["BALL.nil"]=true;process.stdout.write(JSON.stringify(a))' $P/$a.json > /root/w/arms/${a}n.json; done
# the steal reader's own file of an arm's words (le4.json): the joined arm has the steal's words of e4, so it is read with e4's
for a in e4n joined joinedn; do cp r24-07b2u17/arms/le4.json r24-07b2u17/arms/l$a.json; done; echo 20 > /root/w/acc36.json; ls /root/w/arms | tr '\n' ' '
