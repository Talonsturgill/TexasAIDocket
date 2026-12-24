  /* SOFT CONTACT SHADOWS drawn at true size (the engine's contact mark is sized for metre objects and swallows a 6 cm
   * bench): a feathered navy violet patch under each thing, offset away from the front left key */
  const softTex = CH.canvasTex(THREE, 256, 256, (g, w, h) => { g.clearRect(0, 0, w, h); g.filter = 'blur(18px)'; g.fillStyle = '#ffffff'; g.beginPath(); g.roundRect(40, 40, w - 80, h - 80, 30); g.fill(); });
  const soft = (parent, w, d, x, y, z, a) => {
    const m = new THREE.MeshBasicMaterial({ name: 'contact-shade', map: softTex, color: 0x1b1460, transparent: true, opacity: a, depthWrite: false });
    m.userData.txSurface = false;
    const q = new THREE.Mesh(new THREE.PlaneGeometry(w, d), m); q.rotation.x = -Math.PI / 2; q.position.set(x, y, z);
    q.userData.txBevel = false; q.castShadow = false; q.receiveShadow = false; q.renderOrder = 1; parent.add(q); return q;
  };