  const pencilTo = () => {   /* point the pencil from its rest on the door to where the stroke lifted, length checked */
    sheetG.updateMatrixWorld(true);
    const tipL = sheetUV(STROKE[1] + 0.012, CITY.top + CITY.h * (0.5 - 0.155), 0.0025);
    sheet.localToWorld(tipL); hero.worldToLocal(tipL);
    const baseY = MB + 0.009 + RAD, dy = baseY - tipL.y;
    if (PTOT <= Math.abs(dy)) throw new Error('the pencil is too short to reach the stroke from the door');
    const hz = Math.sqrt(PTOT * PTOT - dy * dy), a = -0.35;
    const base = new THREE.Vector3(tipL.x + hz * Math.sin(a), baseY, tipL.z + hz * Math.cos(a));
    if (base.z > ZF + 0.014 + DH - 0.008 || base.z < ZF + 0.03 || Math.abs(base.x) > DW / 2 - 0.006) throw new Error('the pencil does not rest on the door ' + [base.x, base.z - ZF].map((n) => n.toFixed(3)).join(' '));
    pencil.position.copy(base);
    pencil.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), tipL.clone().sub(base).normalize());
  };
