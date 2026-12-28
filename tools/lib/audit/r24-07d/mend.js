// 547d: the arms, on a lever file plus SPEED='{"add":.9}': add, every fastball that much faster, the hitters' reference left; anchor, PIT.velo itself (the reference goes along);
// v, the kinds' shares of his fastball; own, MOVE.speedSd; sd, PITCH.speedSd; shape, the arsenal's speed centre. Read only: nothing here goes into js/.
module.exports=function(B3){require('../r24arch/tweak.js')(B3);const T=B3.tune,s=JSON.parse(process.env.SPEED||'{}');
 for(const k in s)if(!['add','anchor','v','own','sd','shape'].includes(k))throw new Error('no arm '+k);
 if(s.add)T.RATE.steps.velocity=T.RATE.steps.velocity.map(([a,b])=>[a,b+s.add]);
 if(s.anchor)T.PIT.velo=s.anchor;
 for(const k in s.v||{}){B3.data.PITCH[k].v=s.v[k];if(B3.data.PITCH[k].v!==s.v[k])throw new Error('frozen '+k);}
 if(s.own)Object.assign(T.MOVE.speedSd,s.own);
 if(s.sd)T.PITCH.speedSd=s.sd;
 if(s.shape)B3.players.GEN.arsenal.shape.at[0]=s.shape;
 if(T.moveClear)T.moveClear();};
