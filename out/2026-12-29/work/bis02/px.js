() => { const R=CH.R, gl=R.renderer.getContext(); let key; R.scene.traverse(l=>{ if(l.isDirectionalLight&&l.castShadow) key=l; });
 const pts={tableNear:[0.3,0,0.9], tableLeft:[-0.5,0,0.4], flank:[-0.16,0.03,0.07], far:[0.4,0,-0.8]};
 const T=R.renderer.domElement; const W=gl.drawingBufferWidth,H=gl.drawingBufferHeight;
 const rd=()=>{ R.renderer.render(R.scene,R.camera); const o={}; for(const k in pts){ const v=new CH.T.Vector3(...pts[k]).project(R.camera); const x=Math.round((v.x+1)/2*W), y=Math.round((v.y+1)/2*H); const px=new Uint8Array(4); gl.readPixels(x,y,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px); o[k]=Array.from(px.slice(0,3)); } return o; };
 const a=rd(); key.castShadow=false; R.scene.traverse(m=>{ if(m.material) m.material.needsUpdate=true; }); const b=rd(); key.intensity=0; const c=rd(); key.intensity=40; const d=rd();
 const sm=key.shadow.camera; return JSON.stringify({on:a, noShadow:b, off:c, x10:d, sc:[sm.left,sm.right,sm.near,sm.far], radius:key.shadow.radius, bias:key.shadow.bias, type:R.renderer.shadowMap.type, enabled:R.renderer.shadowMap.enabled}); }
