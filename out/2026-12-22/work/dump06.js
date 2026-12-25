const fs=require('fs'),vm=require('vm');
const src=fs.readFileSync('assets/js/deck/2026-12-22-rolemodel-bespoke.js','utf8');
const g={TXDECK:{declare(){}},TXLOOK:{grade(){return{}},palette(){return{ink:'#fff'}}},Math,console};g.global=g;
vm.createContext(g);vm.runInContext(src.replace('})(this);','})(globalThis);'),g);
const L=g.CH.hundred(60,40);
const b=L.filter(p=>p.side==='before');
console.log(b.map((p,i)=>i+': x '+p.x.toFixed(2)+' z '+p.z.toFixed(2)+' h '+p.opts.height.toFixed(2)+' '+p.opts.build+' yaw '+p.yaw.toFixed(2)+' shirt '+p.opts.shirt.toString(16)).join('\n'));
const a=L.filter(p=>p.side==='past'&&Math.abs(p.x)<3);
console.log('past near axis\n'+a.map(p=>'x '+p.x.toFixed(2)+' z '+p.z.toFixed(2)).join('\n'));
// search natural compositions
const D2R=Math.PI/180, res=[];
for(let cx=-6;cx<=6;cx+=0.1)for(let cz=2.6;cz<=8.2;cz+=0.1){
  const dd=Math.hypot(cx,cz); if(dd<3.2||dd>7) continue;
  for(let off=-5;off<=5;off+=2.5){
    const yaw=Math.atan2(-cx,-(-cz))*0; // placeholder
    const ax=Math.atan2(0-cx,0-cz)+off*D2R; // angle of view dir, measured from +z toward +x
    const u=[Math.sin(ax),Math.cos(ax)], v=[-u[1],u[0]].map(q=>-q); // right = ?
    // right of view: for view -z (u=[0,-1]) right is +x => v=[ -u[1], u[0] ] = [1,0]
    const rgt=[-u[1],u[0]];
    const obl=Math.abs(Math.atan2(u[0],-u[1]))/D2R; if(obl>28) continue;
    let L=null,Rr=null,T=null,bad=false;
    b.forEach((p,i)=>{const rx=p.x-cx,rz=p.z-cz,al=rx*u[0]+rz*u[1],pe=rx*rgt[0]+rz*rgt[1],d=Math.hypot(rx,rz);
      if(d<0.5){bad=true;return;} if(al<=0.2) return; const an=Math.atan2(pe,al)/D2R;
      if(al<0.95&&Math.abs(an)<40) {bad=true;return;}
      if(al>=0.95&&al<=1.8&&an>=-20&&an<=-9) L=L?(bad=true,L):i;
      else if(al>=0.95&&al<=1.8&&an>=9&&an<=20) Rr=Rr?(bad=true,Rr):i;
      else if(al<1.8&&Math.abs(an)<26) bad=true;
      else if(al>=1.8&&al<=3.4&&Math.abs(an)>=4.5&&Math.abs(an)<=15) T=(T==null)?i:T;
      else if(al>=1.8&&al<dd-0.2&&Math.abs(an)<4.5) bad=true;
    });
    if(bad||L==null||Rr==null||T==null) continue;
    res.push({cx:+cx.toFixed(1),cz:+cz.toFixed(1),off,obl:+obl.toFixed(0),L,Rr,T,dd:+dd.toFixed(1)});
  }}
console.log(res.length); console.log(res.filter((r,i)=>i%Math.ceil(res.length/40)==0).map(r=>JSON.stringify(r)).join('\n'));
