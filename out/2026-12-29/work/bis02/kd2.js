() => { const R=CH.R; let key; R.scene.traverse(l=>{ if(l.isDirectionalLight&&l.castShadow) key=l; });
 const t=R.scene.getObjectByName('kitchen-table'); const info={mat:t.material.type, bump:t.material.bumpScale, nmap:!!t.material.normalMap, ud:JSON.stringify(t.material.userData).slice(0,200), onb:!!t.material.onBeforeCompile, rough:t.material.roughness};
 const shot=()=>{ R.renderer.render(R.scene,R.camera); return R.renderer.domElement.toDataURL('image/png'); };
 const a=shot(); key.intensity=0; const b=shot(); key.intensity=5; t.material=new CH.T.MeshStandardMaterial({color:0xa5602f, roughness:0.6}); const c=shot(); key.intensity=0; const d=shot(); return JSON.stringify([a,b,c,d,info]); }
