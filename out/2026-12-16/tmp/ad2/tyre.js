  /* a firmer violet contact where the front tyres bear on the stop bar */
  { const CT = CH.canvasTex(THREE, 256, 128, (g, w, h) => { const gr = g.createRadialGradient(w / 2, w / 2, 4, w / 2, w / 2, w / 2);
      gr.addColorStop(0, 'rgba(34,16,58,0.85)'); gr.addColorStop(0.45, 'rgba(40,20,66,0.45)'); gr.addColorStop(1, 'rgba(40,20,66,0)'); g.save(); g.scale(1, h / w); g.fillStyle = gr; g.fillRect(0, 0, w, w); g.restore(); });
    const cm = new THREE.MeshBasicMaterial({ name: 'tyre-contact', map: CT, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4 }); cm.userData.txSurface = false;
    [-0.78, 0.78].forEach((du) => { const pg = new THREE.PlaneGeometry(0.9, 0.55); pg.rotateX(-Math.PI / 2); const pm = new THREE.Mesh(pg, cm); pm.userData.txBevel = false;
      place(pm, CAR_U + du, T_BAR + 0.003, NOSE_V + 0.95, Math.PI / 2); TXT.add(R, pm); }); }
