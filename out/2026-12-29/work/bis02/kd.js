() => { const R=CH.R; let key; R.scene.traverse(l=>{ if(l.isDirectionalLight&&l.castShadow) key=l; });
 const shot=()=>{ R.renderer.render(R.scene,R.camera); return R.renderer.domElement.toDataURL('image/png'); };
 const a=shot(); key.intensity=0; const b=shot(); key.intensity=4.4; key.castShadow=false; R.scene.traverse(m=>{ if(m.material) m.material.needsUpdate=true; }); const c=shot(); return JSON.stringify([a,b,c]); }
