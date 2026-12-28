// 606: the parks and the flight's numbers for lib7h.py, from js/.   node parks606.js > /root/w/parks.json
const B3=require('../../../../tools/lib/load.js').loadCore(),P=B3.teams.list.map(t=>t.park),A=[...Array(361)].map((_,i)=>-45+i/4);
const b=B3.tune.BALL; console.log(JSON.stringify({ball:b,bend:b.bend,id:B3.teams.list.map(t=>t.id),elev:P.map(p=>p.elevation||0),fence:P.map(p=>A.map(a=>B3.data.fenceAt(a,p))),wall:P.map(p=>A.map(a=>0))}));
