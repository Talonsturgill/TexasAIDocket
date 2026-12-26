  /* THE LIGHT: the chassis's butter key from front left, through a window off frame */
  TXT.deckRig(R, CH.rigSpec(W, 4, 4096), Object.assign(CH.rigOpts([0.3, 1, BACK + 0.4], { distance: 12, shadowFar: 30, normalBias: 0.01 }), { light: KEY }));
  /* the window's frame, invisible to the camera, so the sun lands as panes on the wall and the desk */
  const sd = TXT.sunDir();
  const sdv = new THREE.Vector3(sd.x, sd.y, sd.z).normalize();
  const occ = new THREE.Shape(); occ.moveTo(-4, -4); occ.lineTo(4, -4); occ.lineTo(4, 4); occ.lineTo(-4, 4); occ.lineTo(-4, -4);
  const PW = 0.5, PH = 0.62, MULL = 0.06;
  [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([sx, sy]) => {
    const h = new THREE.Path(), cxp = sx * (PW / 2 + MULL / 2), cyp = sy * (PH / 2 + MULL / 2);
    h.moveTo(cxp - PW / 2, cyp - PH / 2); h.lineTo(cxp - PW / 2, cyp + PH / 2); h.lineTo(cxp + PW / 2, cyp + PH / 2); h.lineTo(cxp + PW / 2, cyp - PH / 2); h.lineTo(cxp - PW / 2, cyp - PH / 2);
    occ.holes.push(h);
  });
  const occMat = new THREE.MeshBasicMaterial({ name: 'window-occluder', colorWrite: false, depthWrite: false, side: THREE.DoubleSide });
  occMat.userData.txSurface = false;
  const occM = new THREE.Mesh(new THREE.ShapeGeometry(occ), occMat); occM.castShadow = true; occM.receiveShadow = false; occM.userData.txBevel = false;
  const hit = new THREE.Vector3(-0.05, 1.25, BACK);
  occM.position.copy(hit.clone().add(sdv.clone().multiplyScalar(1.9)));
  occM.lookAt(occM.position.clone().add(sdv));
  R.scene.add(occM);

