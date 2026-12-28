// parks.json for ../r24-07b2h6/map606.py (606): node parks.js > /root/w/parks.json (run from the repository)
const B3=require(require('path').resolve(__dirname, '../../load.js')).loadCore(),P=B3.teams.list.map(t=>t.park),A=[...Array(361)].map((_,i)=>-45+i/4);
const b=B3.tune.BALL; console.log(JSON.stringify({ball:b,bend:b.bend,id:B3.teams.list.map(t=>t.id),elev:P.map(p=>p.elevation||0),fence:P.map(p=>A.map(a=>B3.data.fenceAt(a,p))),wall:P.map(p=>A.map(a=>0))}));
