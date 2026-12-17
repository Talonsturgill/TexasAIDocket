  /* THE FALCON brought forward onto a refuge island nose at the crossing's left end, beside the fresh week, big at the
     left edge, its camera head turned three quarters toward the bars and the waiting car; lens dark, the accent absent */
  const FAL_U = U0 + 4.25 * PITCH, FAL_V = -BAR_L / 2 - 0.62;
  { const NOSE_C = FAL_V + 0.08, ISL = 4.0;
    const med = TXT.roundedBox(1.0, 0.15, ISL, 0.06, conc); place(med, FAL_U, 0.075, NOSE_C - ISL / 2); TXT.add(R, med); TXT.contact(R, med);
    const nose = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.15, 40, 1, false, 0, Math.PI), conc); place(nose, FAL_U, 0.075, NOSE_C, Math.PI / 2); TXT.add(R, nose);
    const tail = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.15, 40, 1, false, Math.PI, Math.PI), conc); place(tail, FAL_U, 0.075, NOSE_C - ISL, Math.PI / 2); TXT.add(R, tail);
    const fal = K.make('plate_reader', Object.assign({}, CH.POLE, { state: 'off' })); place(fal, FAL_U, 0.15, FAL_V, -0.72); TXT.add(R, fal); TXT.contact(R, fal);
    if (fal.userData.lens && fal.userData.lens.material) { fal.userData.lens.material = fal.userData.lens.material.clone(); fal.userData.lens.material.color.setHex(CH.DARK_LENS); } }
  if (!(FAL_U > U0 && FAL_U < U0 + (DAYS - 1) * PITCH)) throw new Error('the Falcon must stand beside the fresh week');

