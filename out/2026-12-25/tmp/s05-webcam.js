  /* THE WEBCAM on the monitor's top edge */
  mon.updateMatrixWorld(true);
  const topW = scrAt(0.5, 0); const camGrp = new THREE.Group(); camGrp.name = 'webcam';
  const camBody = TXT.roundedBox(0.095, 0.03, 0.032, 0.012, K.mat('webcam-plastic', { color: 0x1c1d24, roughness: 0.4 }));
  camGrp.add(camBody);
  const lens = new THREE.Mesh(new THREE.CircleGeometry(0.009, 32), new THREE.MeshPhysicalMaterial({ name: 'lens-glass', color: 0x0a0d18, roughness: 0.05, clearcoat: 1 }));
  lens.position.set(0, 0, 0.0162); lens.userData.txBevel = false; camGrp.add(lens);
  const lensRing = new THREE.Mesh(new THREE.TorusGeometry(0.0095, 0.0012, 10, 40), K.finish.chrome()); lensRing.position.set(0, 0, 0.0162); camGrp.add(lensRing);
  const tally = new THREE.Mesh(new THREE.CircleGeometry(0.0022, 16), new THREE.MeshStandardMaterial({ name: 'tally-led', color: 0x4fc79a, emissive: 0x4fc79a, emissiveIntensity: 3 }));
  tally.material.userData.txSurface = false; tally.position.set(0.024, 0, 0.0163); tally.userData.txBevel = false; camGrp.add(tally);
  const clip = TXT.roundedBox(0.04, 0.012, 0.06, 0.004, K.mat('webcam-plastic', { color: 0x1c1d24, roughness: 0.4 })); clip.position.set(0, -0.012, -0.03); camGrp.add(clip);
  camGrp.position.set(topW[0], topW[1] + 0.028, topW[2] + 0.004); camGrp.rotation.x = -0.06; R.scene.add(camGrp);
  camGrp.traverse((m) => { if (m.isMesh) m.castShadow = true; });

