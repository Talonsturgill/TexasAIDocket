  /* the gauge */
  const gauge = new THREE.Group(); gauge.name = 'gauge';
  const gBody = TXT.lathe([[0, 0], [0.03, 0], [0.032, 0.004], [0.032, 0.016], [0.029, 0.019], [0, 0.019]], K.finish.chrome(), { segments: 48 }); gauge.add(gBody);
  const faceTex = CH.canvasTex(THREE, 256, 256, (g, w, h) => {
    g.fillStyle = '#f6f1e6'; g.beginPath(); g.arc(128, 128, 126, 0, 7); g.fill();
    g.strokeStyle = '#2a2f55'; for (let i = 0; i <= 30; i++) { const a = Math.PI * 0.75 + i / 30 * Math.PI * 1.5, r0 = i % 5 ? 100 : 88; g.lineWidth = i % 5 ? 2 : 4; g.beginPath(); g.moveTo(128 + Math.cos(a) * r0, 128 + Math.sin(a) * r0); g.lineTo(128 + Math.cos(a) * 112, 128 + Math.sin(a) * 112); g.stroke(); }
  });
  const face = new THREE.Mesh(new THREE.CircleGeometry(0.0275, 48), new THREE.MeshPhysicalMaterial({ name: 'gauge-face', map: faceTex, roughness: 0.35, clearcoat: 1 }));
  face.material.userData.txSurface = false; face.rotation.x = -Math.PI / 2; face.position.y = 0.0192; face.userData.txBevel = false; gauge.add(face);
  const needle = new THREE.Mesh(new THREE.BoxGeometry(0.022, 0.0008, 0.0016), K.mat('gauge-needle', { color: 0xc8423a, roughness: 0.4 }));
  needle.geometry.translate(0.009, 0, 0); needle.position.y = 0.0202; needle.rotation.y = 2.2; needle.userData.txBevel = false; gauge.add(needle);
  const GX = CUFF_X + 0.11, GZ = CUFF_Z + 0.16;
  gauge.position.set(GX, TOP, GZ); gauge.rotation.x = 0; TXT.add(R, gauge); TXT.contact(R, gauge, { opacity: 0.6 });
  gauge.traverse((m) => { if (m.isMesh) m.castShadow = true; });
  addTube([port2, [port2[0] + 0.02, TOP + 0.03, port2[2] + 0.04], [GX - 0.02, TOP + 0.006, GZ - 0.06], [GX, TOP + 0.008, GZ - 0.033]], 0.003, tubeMat);

