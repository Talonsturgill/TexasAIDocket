() => { const R=CH.R, T=CH.T; let key; R.scene.traverse(l=>{ if(l.isDirectionalLight&&l.castShadow) key=l; });
 const d=key.position.clone().sub(key.target.position).normalize(); const out={d:d.toArray()};
 const pts={tableNear:[0.3,0.001,0.9], tableLeft:[-0.5,0.001,0.4], flank:[-0.2,0.03,0.0], wall:[0,0.8,-1.79]};
 for(const k in pts){ const ray=new T.Raycaster(new T.Vector3(...pts[k]).addScaledVector(d,0.002), d, 0, 50); const hs=ray.intersectObjects(R.scene.children,true).filter(h=>h.object.castShadow).slice(0,5).map(h=>[h.object.name||h.object.type, h.object.material&&h.object.material.name, +h.distance.toFixed(3)]); out[k]=hs; }
 const t=R.scene.getObjectByName('kitchen-table'); const n=t.geometry.attributes.normal; let up=0,dn=0; for(let i=0;i<n.count;i++){ if(n.getY(i)>0.9) up++; if(n.getY(i)<-0.9) dn++; } out.tableNormals=[up,dn,n.count]; out.geomType=t.geometry.type;
 return JSON.stringify(out); }
