#!/bin/sh
# 7b2f29 (698), chosen AFTER rows were seen: what a level ball (launch 0 to 9.5, 70 up) becomes by the pitcher's part in the catch, 1,000 seeded games of gametest (no season). Best P: he had the best chance in the air.   sh probe29.sh ARM (needs /root/w/c29)
rm -rf /root/w/cp; cp -r /root/w/c29 /root/w/cp; python3 - <<'P'
p='/root/w/cp/js/core/ball.js'; s=open(p).read(); a="const missed = low ? hot(g, path, best.k, best.fd) : 0,"; assert s.count(a)==1
s=s.replace(a,"B3.RT = null; "+a); b="if (missed !== 2 && g.rng.chance(p)) {"; assert s.count(b)==1
s=s.replace(b,"B3.RT = best.fd.pos === 'P' ? 'air, best P, ' + (missed === 2 ? 'got by' : best.margin < 0.05 ? 'margin<.05' : 'margin ok') : 'air, best not P'; "+b); open(p,'w').write(s)
P
cat > /root/w/tw.js <<'E2'
module.exports=function(B3){require('/root/w/cp/tools/lib/audit/r24arch/tweak.js')(B3);const was=B3.ball.inPlay,N={};B3.ball.inPlay=function(g,c,st){B3.PAST=null;B3.RT=null;const o=was(g,c,st);if(!o.foul&&!c.bunt&&c.la>=0&&c.la<9.5&&c.ev>=70&&B3.RT){const k=B3.RT+' | '+(o.fielder==='P'?'P':/^[123CS]/.test(o.fielder||'')?'inf':'of')+' '+(/^(1B|2B|3B|HR)$/.test(o.code)?'hit':o.code==='E'?'E':'out');N[k]=(N[k]||0)+1;}return o;};process.on('exit',()=>console.log(Object.entries(N).sort().map(e=>e.join(': ')).join('\n')));};
E2
cd /root/w/cp; LEVERS="$(cat /root/w/arms/$1.json)" B3_TWEAK=/root/w/tw.js node tools/gametest.js 1000 7 2>&1 | grep "air,\|checksum"
