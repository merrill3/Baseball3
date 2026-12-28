// 7b2p (552): each pitcher's own draw for a kind's speed (from the id alone, so the same in every league): z.json {id: {kind: z}}.   node zdump.js OUT
const {loadCore}=require('../../load.js'),B3=loadCore(),o={};for(let i=1;i<=2500;i++){const p={id:'p'+i};o[i]={};for(const k of ['SI','FC','SL','ST','CU','FS'])o[i][k]=Math.round(1e4*B3.ratings.residOf(p,k).spd)/1e4;}
require('fs').writeFileSync(process.argv[2],JSON.stringify(o));
