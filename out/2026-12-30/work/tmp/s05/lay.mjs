import * as THREE from '../../../../../assets/js/three.module.min.js';
const V3=THREE.Vector3, rad=Math.PI/180, W=1080,H=1350;
const P=JSON.parse(process.argv[2]||'{}');
const F=P.F??50, YH=P.yh??150, CAMH=P.camh??40, YAW=P.yaw??0, HP=6.2, PR=1.05;
const pitch=Math.atan((1-2*YH/H)*Math.tan(F/2*rad));
const cam=new THREE.PerspectiveCamera(F,W/H,0.1,6000);
cam.position.set(0,CAMH,0);
const look=new V3(Math.sin(YAW*rad)*Math.cos(pitch),-Math.sin(pitch),-Math.cos(YAW*rad)*Math.cos(pitch));
cam.lookAt(cam.position.clone().add(look));cam.updateMatrixWorld(true);cam.updateProjectionMatrix();
const at=(sx,sy,y)=>{const o=cam.position.clone();const d=new V3(sx/W*2-1,1-sy/H*2,0.5).unproject(cam).sub(o).normalize();const k=(y-o.y)/d.y;return o.addScaledVector(d,k);};
const scr=(p)=>{const v=p.clone().project(cam);return[(v.x+1)/2*W,(1-v.y)/2*H];};
// pipeCurve copy
function pipeCurve(pts,bend){const Pp=pts,c=new THREE.CurvePath();let a=Pp[0];for(let i=1;i<Pp.length;i++){if(i===Pp.length-1){c.add(new THREE.LineCurve3(a,Pp[i]));break;}const u=Pp[i-1].clone().sub(Pp[i]),w=Pp[i+1].clone().sub(Pp[i]),k=Math.min(bend,u.length()*0.48,w.length()*0.48),s=Pp[i].clone().add(u.normalize().multiplyScalar(k)),e=Pp[i].clone().add(w.normalize().multiplyScalar(k));c.add(new THREE.LineCurve3(a,s));c.add(new THREE.QuadraticBezierCurve3(s,Pp[i].clone(),e));a=e;}return c;}
const pts=P.pts; const A1=at(pts[0][0],pts[0][1],HP); const A0=A1.clone();A0.y=0.9;
const RUN=[A0,...pts.map(q=>at(q[0],q[1],HP))];
const cv=pipeCurve(RUN,P.bend??4); const L=cv.getLength(), cl=cv.getCurveLengths();
const S0=cl[1]+(P.s0??0.7);
// bend zones: curves indices 2,4,... are beziers
const zones=[];let acc=0;cv.curves.forEach((c,i)=>{const l=c.getLength();if(c.isQuadraticBezierCurve3)zones.push([acc,acc+l]);acc+=l;});
const NB=18; const BAY=P.bay; const SB=[];for(let k=0;k<=NB;k++)SB.push(S0+k*BAY);
const out={pitch:pitch/rad,BAY,L:+L.toFixed(1),camToA1:+A1.distanceTo(cam.position).toFixed(1)};
out.bents=SB.map((s,k)=>{const p=cv.getPointAt(Math.min(1,s/L));const q=scr(p);const inz=zones.some(z=>s>z[0]-1.0&&s<z[1]+1.0);return [k,Math.round(q[0]),Math.round(q[1]),inz?'BEND':''].join(' ');});
out.gaps=SB.slice(1).map((s,k)=>{const a=scr(cv.getPointAt(Math.min(1,SB[k]/L))),b=scr(cv.getPointAt(Math.min(1,s/L)));return Math.round(Math.hypot(a[0]-b[0],a[1]-b[1]));}).join(',');
const n19=scr(cv.getPointAt(Math.min(1,(S0+19*BAY)/L)));out.b19=n19.map(Math.round);
out.legs=RUN.slice(1).map((p,i,a)=>i?+(p.distanceTo(a[i-1])).toFixed(1):0).join(',');
out.ang=RUN.slice(2).map((p,i)=>{const d=p.clone().sub(RUN[i+1]);return Math.round(Math.atan2(d.z,d.x)/rad);}).join(',');
out.zones=zones.map(z=>z.map(v=>+v.toFixed(1)));out.pr=Math.round(PR/ A1.distanceTo(cam.position)*(H/2)/Math.tan(F/2*rad));
console.log(JSON.stringify(out,null,0).replace(/"bents":/,'\n"bents":'));
if(P.search){let best=[];for(let s0=0.7;s0<8;s0+=0.1)for(let bay=6.0;bay<7.6;bay+=0.02){const sb=[];for(let k=0;k<=18;k++)sb.push(cl[1]+s0+k*bay);let m=1e9;zones.slice(1).forEach(z=>sb.slice(1).forEach(s=>{const d=s<z[0]?z[0]-s:s>z[1]?s-z[1]:-1;m=Math.min(m,d);}));const e=scr(cv.getPointAt(Math.min(1,sb[18]/L))),n=scr(cv.getPointAt(Math.min(1,(sb[18]+bay)/L)));if(e[0]<(P.xlo??860)||e[0]>1040||n[0]<1090)continue;best.push([+m.toFixed(2),+s0.toFixed(2),+bay.toFixed(2),Math.round(e[0])]);}best.sort((a,b)=>b[0]-a[0]);console.log(best.slice(0,5));}
