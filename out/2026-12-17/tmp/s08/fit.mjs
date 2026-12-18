import * as THREE from '../../../../assets/js/three.module.min.js';
const PW=0.305, PD=0.152, OUT=+process.argv[2]||0.205, Y=+process.argv[3]||0.168, TOP=1.15;
const rot=(x,y,z)=>new THREE.Vector3(z,y,-x); // rig rotation y +90
const plate=[]; for (const x of [-OUT-PW/2,-0.1525]) for (const z of [-PD/2+0.022,PD/2+0.022]) plate.push(rot(x,Y,z));
const stackPts=[]; for (const x of [-0.1525,0.1525]) for (const z of [-0.076,0.076]) for (const y of [0,0.1,0.2,0.3,0.4,0.6,0.8,1.0,TOP]) stackPts.push([y,rot(x,y,z)]);
const res=[];
for (let az=20; az<=80; az+=4) for (let el=18; el<=44; el+=3) for (const d of [0.5,0.6,0.7,0.8,0.95]) for (const fov of [26,30,34,40]) for (const sx of [300,360,420]) for (const sy of [620,680,740]) for (const pf of [0.4,0.7,1.0]) {
  const P0=rot(-OUT/2-0.1525-0.0,Y,0.022).add(rot(-PW/4,0,0)).sub(rot(0,0,0));
  const c=rot(-0.1525-OUT+PW/2 - (PW-OUT)/2 ,Y,0.022); // centre of exposed part approx
  const cam=new THREE.PerspectiveCamera(fov,1080/1350,0.01,50);
  const a=az*Math.PI/180,e=el*Math.PI/180;
  cam.position.set(c.x+d*Math.sin(a)*Math.cos(e), c.y+d*Math.sin(e), c.z+d*Math.cos(a)*Math.cos(e));
  cam.lookAt(c.x, c.y+pf*(cam.position.y-c.y), c.z); cam.updateMatrixWorld(); 
  // shift so c lands at sx,sy: approximate by screen offset (pan in screen space)
  const pr=v=>{const q=v.clone().project(cam);return [(q.x+1)/2*1080,(1-q.y)/2*1350];};
  const c0=pr(c), dx=sx-c0[0], dy=sy-c0[1];
  const P=v=>{const q=pr(v);return [q[0]+dx,q[1]+dy];};
  const pp=plate.map(P), py=pp.map(p=>p[1]), px=pp.map(p=>p[0]);
  const ph=Math.max(...py)-Math.min(...py);
  const sp=stackPts.map(([y,v])=>[y,P(v)]);
  const topY=Math.max(...sp.filter(s=>s[0]===TOP).map(s=>s[1][1]));
  const upperLeft=Math.min(...sp.filter(s=>s[1][1]<420).map(s=>s[1][0]).concat([2000]));
  // interpolate stack left x at y=150..420 using edges
  const footY=Math.max(...sp.filter(s=>s[0]===0).map(s=>s[1][1]));
  const ok = topY< -10 && Math.min(...py)>400 && Math.max(...py)<990 && ph>=+process.argv[4] && footY<+process.argv[5] && upperLeft>+process.argv[6] && Math.max(...px)<1040;
  if (process.env.DBG && az==60 && el==24 && d==0.7 && fov==34 && sx==360 && sy==680 && pf==1.0) console.log({topY,py,ph,footY,upperLeft,px});
  if (ok) res.push({pf,az,el,d,fov,sx,sy,ph:Math.round(ph),footY:Math.round(footY),ul:Math.round(upperLeft),pmin:Math.round(Math.min(...px)),pymin:Math.round(Math.min(...py)),pymax:Math.round(Math.max(...py))});
}
res.sort((a,b)=>b.ph-a.ph); console.log(res.length); console.log(res.slice(0,15));
