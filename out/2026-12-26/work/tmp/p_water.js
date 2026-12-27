  /* ---- THE WATER: calm, turquoise to cobalt, a fine cat's paw ripple so it holds light, a little transparent for the reflections ---- */
  CH.sea(THREE, R, { calm: 1, x: 200, width: 520, opacity: 0.76, tint: 0x46d6c8, mid: 0x1fb0b4, deep: 0x1668b8, foam: 0.7, ripple: 1.1, rough: 0.05 });
  const bed = new THREE.Mesh(new THREE.PlaneGeometry(2000, 2000), new THREE.MeshBasicMaterial({ name: 'deep-water-column', color: 0x0e5c86 }));
  bed.rotation.x = -Math.PI / 2; bed.position.set(200, -40, -200); bed.material.userData.txSurface = false; bed.userData.txBevel = false; R.scene.add(bed);
  CH.beach(THREE, R, { x: 200, width: 520, back: 150, dune: 3.2, color: 0xf6c088 });

