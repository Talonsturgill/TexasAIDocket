import * as THREE from '../../../../../assets/js/three.module.min.js';
const V3=THREE.Vector3, rad=Math.PI/180, W=1080,H=1350;
const P=JSON.parse(process.argv[2]||'{}');
const F=P.F??60, YH=P.yh??145, CAMH=P.camh??50, HP=6.2;
const pitch=Math.atan((1-2*YH/H)*Math.tan(F/2*rad));
const cam=new THREE.PerspectiveCamera(F,W/H,0.1,6000);cam.position.set(0,CAMH,0);
cam.lookAt(new V3(0,CAMH-Math.sin(pitch),-Math.cos(pitch)));cam.updateMatrixWorld(true);cam.updateProjectionMatrix();
const at=(sx,sy,y)=>{const o=cam.position.clone();const d=new V3(sx/W*2-1,1-sy/H*2,0.5).unproject(cam).sub(o).normalize();return o.addScaledVector(d,(y-o.y)/d.y);};
const scr=(p)=>{const v=p.clone().project(cam);return[(v.x+1)/2*W,(1-v.y)/2*H];};
function pipeCurve(Pp,bend){const c=new THREE.CurvePath();let a=Pp[0];for(let i=1;i<Pp.length;i++){if(i===Pp.length-1){c.add(new THREE.LineCurve3(a,Pp[i]));break;}const u=Pp[i-1].clone().sub(Pp[i]),w=Pp[i+1].clone().sub(Pp[i]),k=Math.min(bend,u.length()*0.48,w.length()*0.48),s=Pp[i].clone().add(u.normalize().multiplyScalar(k)),e=Pp[i].clone().add(w.normalize().multiplyScalar(k));c.add(new THREE.LineCurve3(a,s));c.add(new THREE.QuadraticBezierCurve3(s,Pp[i].clone(),e));a=e;}return c;}
const [a,c1,c2,ex]=P.pts; const A1=at(a[0],a[1],HP),A0=A1.clone();A0.y=0.9;
const C1g=at(c1[0],c1[1],HP),C2g=at(c2[0],c2[1],HP),EXg=at(ex[0],ex[1],HP);
const d1=C1g.clone().sub(A1).normalize(),d2=C2g.clone().sub(C1g).normalize(),d3=EXg.clone().sub(C2g).normalize();
const BAY=P.bay,S0x=P.s0??1.5,BEND=P.bend??3,n1=P.n1,n2=P.n2;
let L1=C1g.distanceTo(A1),L2=C2g.distanceTo(C1g);let cv,cl,S0,mids;
for(let it=0;it<30;it++){const C1=A1.clone().addScaledVector(d1,L1),C2=C1.clone().addScaledVector(d2,L2),EX=C2.clone().addScaledVector(d3,140);
cv=pipeCurve([A0,A1,C1,C2,EX],BEND);cl=cv.getCurveLengths();S0=cl[1]+S0x;mids=[];let acc=0;cv.curves.forEach((c)=>{const l=c.getLength();if(c.isQuadraticBezierCurve3)mids.push([acc,acc+l]);acc+=l;});
const e1=S0+(n1+0.5)*BAY-(mids[1][0]+mids[1][1])/2,e2=S0+(n1+n2+0.5)*BAY-(mids[2][0]+mids[2][1])/2;L1+=e1;L2+=e2-e1;}
const L=cv.getLength();const SB=[];for(let k=0;k<=19;k++)SB.push(S0+k*BAY);
const pts=SB.map(s=>scr(cv.getPointAt(Math.min(1,s/L))));
const clear=Math.min(...mids.slice(1).map(z=>Math.min(...SB.map(s=>s<z[0]?z[0]-s:s>z[1]?s-z[1]:-1))));
console.log(JSON.stringify({pitch:+(pitch/rad).toFixed(2),L1:+L1.toFixed(2),L2:+L2.toFixed(2),clear:+clear.toFixed(2),bents:pts.map((q,k)=>k+':'+q.map(Math.round)).join(' '),gaps:pts.slice(1).map((q,k)=>Math.round(Math.hypot(q[0]-pts[k][0],q[1]-pts[k][1]))).join(','),corners:[A1,A1.clone().addScaledVector(d1,L1),A1.clone().addScaledVector(d1,L1).addScaledVector(d2,L2)].map(p=>scr(p).map(Math.round)).join(' | ')}));
