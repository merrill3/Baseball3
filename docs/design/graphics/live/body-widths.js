// Fits each player's width dials (BUILD in view.js) to the measured men and prints the widths of a standing player: node body-widths.js
global.window={};global.atob=s=>Buffer.from(s,'base64').toString('binary');const L=__dirname+'/';for(const f of['motion-data','face-data','body-data','body','figure'])require(L+f+'.js');const V=window.LIVE,M=V.make,{add,unit,sub}=M;
function standing(k){const J={},P=(n,...v)=>J[n]=v,Z=3.4; const a=2.2*Math.PI/180;P('pc',0,0,Z+34.5*Math.cos(a));J.sc=add(J.pc,[1.05,0,19.47]);J.head=add(J.sc,[1.0,0,8.95]);
 for(const[s,m]of[['F',1],['B',-1]]){J['hip'+s]=add(J.pc,[0,3.7*m,0]);J['knee'+s]=add(J['hip'+s],[.5,17.5*Math.sin(a)*m,-17.47]);J['ank'+s]=[0,J['knee'+s][1]+17*Math.sin(a)*m,Z];J['sh'+s]=add(J.sc,[0,7.4*m,0]);const d=unit([-.05,.17*m,-1]),e=unit([.28,.07*m,-1]);J['elb'+s]=add(J['sh'+s],d,12);J['wr'+s]=add(J['elb'+s],e,10.5);J['hand'+s]=add(J['wr'+s],e,3.1);J['foot'+s]=add(J['ank'+s],[5.55,.9*m,-3.4]);J['yaw'+s]=9*m;J['pit'+s]=0;J['palm'+s]=[0,-m,0]}
 J.look=[1,0,0];J.sl=[0,1,0];J.hl=[0,1,0];J.up=unit(sub(J.sc,J.pc));J.neck=unit(sub(J.head,J.sc));J.sf=[1,0,0];J.hf=[1,0,0];return J}
const widths=(P,n,J,k,R)=>{let h=0,s=0,g=0,w=1e9;const a=J.pc[2],b=J.sc[2];const lo=[],W={};for(let i=0;i<n;i++){const y=Math.abs(P[i*3+1]),z=P[i*3+2];if(z>a-3&&z<a+4&&(R?R[i*3+2]<5&&Math.abs(R[i*3])<9.5:1))h=Math.max(h,y);if(z>a-11&&z<=a-3&&(R?R[i*3+2]<0:1))g=Math.max(g,y);if(z>b-7&&z<b+2)s=Math.max(s,y)}return[h*2*k,s*2*k,g*2*k]};
module.exports={standing,widths,V,M};
if(require.main===module){
 const T={plain:[13.8,20.4],slugger:[14.9,21.9],sparkplug:[13.3,19.8],kicker:[13.5,19.8]},CH={plain:{},slugger:{big:.55,belly:.4},sparkplug:{legs:.2},kicker:{thin:.6}},J=standing(),out={};
 for(const w in T){const k=(V.players[w].look.height||74)/74,go=(x)=>{const b=V.sculpt.make({...CH[w],hips:x[0],shoulders:x[1],thighs:x[2]});const P=new Float32Array(b.n*3),N=new Float32Array(b.n*3);b.solve(J,4);b.skin(P,N);return widths(P,b.n,J,k,b.rest)};let x=[0,0,0];const g=go(x),t=[T[w][0]+.3,T[w][1]+.3,T[w][0]];
  for(let i=0;i<12;i++)for(let j=0;j<3;j++){const a=go(x)[j],y=x.slice();y[j]+=.1;x[j]+=(t[j]-a)/((go(y)[j]-a)/.1)}
  out[w]={...CH[w],hips:+x[0].toFixed(2),shoulders:+x[1].toFixed(2),thighs:+x[2].toFixed(2)};console.log(w,'before',g.map(v=>v.toFixed(1)),'after',go(x).map(v=>v.toFixed(1)),'real',T[w],JSON.stringify(out[w]))}
}