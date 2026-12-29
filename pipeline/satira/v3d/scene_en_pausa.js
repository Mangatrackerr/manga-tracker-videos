// Salón: tele gigante en PAUSA con telarañas y polvo → tarjetas EP. ? flotando alrededor de la chica que no recuerda por dónde iba.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = new T3.Color(0x2a2440);
  L.toonLights(scene, {sky: 0xd8d0ff, ground: 0x5a4a5a, sun: 0xfff0e0, sunPos: [3, 7, 6], hemi: 1.1, sunI: 1.4, rim: 0x6ad0ff});
  const tvGlow = new T3.PointLight(0x7ab0ff, 8, 6); tvGlow.position.set(0, 1.8, -1.2); scene.add(tvGlow);
  L.tmesh(scene, new T3.BoxGeometry(12, 0.1, 10), 0x8a6a5a, 0, -0.05, 0, 0);
  L.tmesh(scene, new T3.BoxGeometry(12, 5, 0.2), 0x6a6a9a, 0, 2.5, -2.4, 0);
  L.tmesh(scene, new T3.CylinderGeometry(1.8, 1.8, 0.02, 32), 0xd0b070, 0, 0.01, 0.6, 0);
  // estantería con plantas a un lado
  L.tmesh(scene, new T3.BoxGeometry(0.8, 2.2, 0.5), 0x8a6a4a, -2.6, 1.1, -2.0, 0.03);
  for (let r = 0; r < 3; r++) L.tmesh(scene, new T3.SphereGeometry(0.2, 12, 10), 0x4aa070, -2.6, 0.6 + r * 0.7, -1.8, 0.02);
  // mueble + tele grande
  L.tmesh(scene, new T3.BoxGeometry(3.0, 0.5, 0.6), 0x5a4a3a, 0, 0.25, -2.0, 0.03);
  L.tmesh(scene, new T3.BoxGeometry(2.8, 1.65, 0.12), 0x121018, 0, 1.55, -2.1, 0.04);
  const screen = new T3.Mesh(new T3.PlaneGeometry(2.6, 1.45), new T3.MeshBasicMaterial({map: L.grad([[0, '#1a2a6a'], [1, '#3a5ab0']])})); screen.position.set(0, 1.55, -2.03); scene.add(screen);
  const pause = new T3.Group(); pause.position.set(0, 1.55, -2.0); scene.add(pause);
  for (const sx of [-0.22, 0.22]) L.mesh(pause, new T3.PlaneGeometry(0.22, 0.8), new T3.MeshBasicMaterial({color: 0xffffff}), sx, 0, 0, false);
  // telarañas en las esquinas de la tele
  const webM = new T3.LineBasicMaterial({color: 0xeeeeee, transparent: true, opacity: 0.85});
  for (const [cx, cy, sx, sy] of [[1.38, 2.36, -1, -1], [-1.38, 0.74, 1, 1]]) { const g = new T3.Group(); g.position.set(cx, cy, -1.98); scene.add(g);
    for (let a = 0; a <= 6; a++) { const an = a / 6 * Math.PI / 2; g.add(new T3.Line(new T3.BufferGeometry().setFromPoints([new T3.Vector3(0, 0, 0), new T3.Vector3(sx * Math.cos(an) * 0.6, sy * Math.sin(an) * 0.6, 0)]), webM)); }
    for (const r of [0.2, 0.38, 0.56]) { const pts = []; for (let a = 0; a <= 6; a++) { const an = a / 6 * Math.PI / 2; pts.push(new T3.Vector3(sx * Math.cos(an) * r, sy * Math.sin(an) * r, 0)); } g.add(new T3.Line(new T3.BufferGeometry().setFromPoints(pts), webM)); } }
  const dust = L.particles(scene, 70, {color: 0xfff0d0, size: 0.03, box: [5, 3, 3], y0: 0.3}); dust.position.z = -0.5;
  // sofá
  const sofa = new T3.Group(); sofa.position.set(0, 0, 1.3); scene.add(sofa);
  L.tmesh(sofa, new T3.BoxGeometry(2.4, 0.45, 0.9), 0xe0606a, 0, 0.3, 0, 0.04);
  L.tmesh(sofa, new T3.BoxGeometry(2.4, 0.7, 0.25), 0xd0505a, 0, 0.75, 0.4, 0.04);
  for (const sx of [-1.2, 1.2]) L.tmesh(sofa, new T3.BoxGeometry(0.25, 0.65, 0.9), 0xd0505a, sx, 0.45, 0, 0.04);
  // chica
  const c = L.chibi(scene, {hairStyle: 'long', hair: 0x14101c, top: 0x2a3a7a, bottom: 0x3a3a5a, eyes: 0x5a3a2a, girl: true, scale: 1.1});
  c.g.position.set(0, 0.42, 1.2); c.g.rotation.y = Math.PI;
  const remote = L.tmesh(c.arms[1], new T3.BoxGeometry(0.06, 0.2, 0.03), 0x2a2a2a, 0, -0.3, 0.05, 0.015);
  // tarjetas EP. ? (escena 1)
  const cards = []; const posters = ['#ff6a8a', '#5ab0ff', '#ffd24a'];
  for (let k = 0; k < 3; k++) { const g = new T3.Group(); scene.add(g);
    const tex = L.tex(256, 360, (gg, w, h) => { gg.fillStyle = '#ffffff'; gg.beginPath(); gg.roundRect(0, 0, w, h, 24); gg.fill(); gg.fillStyle = posters[k]; gg.fillRect(18, 18, w - 36, 190); gg.fillStyle = '#7b3fe4'; gg.font = 'bold 80px Arial'; gg.textAlign = 'center'; gg.fillText('EP. ?', w / 2, 300); });
    const a = new T3.Mesh(new T3.PlaneGeometry(0.7, 0.98), new T3.MeshBasicMaterial({map: tex, transparent: true, })); g.add(a); g.userData.k = k; cards.push(g); }
  const t1 = S[1].s0, t2 = S[2].s0;
  function update(t) {
    dust.userData.update(t, 0.05);
    pause.scale.setScalar(1 + 0.05 * Math.sin(t * 3)); tvGlow.intensity = 7 + Math.sin(t * 2);
    if (t < t1) { L.cpose(c, 'shock', t, L.clamp(t / 0.3), 'sit'); L.cface(c, 'open'); }
    else { L.cpose(c, 'think', t, L.clamp((t - t1) / 0.4), 'shock'); L.cface(c, 'frown'); }
    c.legs.forEach(l => { l.rotation.x = -1.4; }); c.root.position.y = -0.12;
    cards.forEach(g => { const k = g.userData.k, u = t - t1 - k * 0.3; g.visible = u > 0;
      const a = k / 3 * Math.PI * 2 + t * 0.6; g.position.set(Math.cos(a) * 1.25, 2.25 + 0.12 * Math.sin(t * 2 + k), 1.4 + Math.sin(a) * 0.5); g.lookAt(L.cam.position); g.scale.setScalar(L.easeOut(u / 0.4)); });
  }
  const keys = [
    [0.0, [0.7, 2.0, 2.3], [0.0, 1.55, -2.0]],
    [0.8, [1.0, 2.5, 4.4], [0.0, 1.5, -1.2]],
    [t1 - 0.05, [1.2, 2.6, 4.7], [0.0, 1.5, -1.2]],
    [t1 + 0.4, [0.4, 1.8, -1.5], [0.0, 1.6, 1.3]],
    [t2 - 0.05, [0.1, 1.9, -1.8], [0.0, 1.7, 1.3]],
    [t2 + 0.6, [1.6, 2.7, 4.6], [0.0, 1.4, -0.8]],
  ];
  const orbit = (dt, k) => { const a = Math.atan2(k[1][2], k[1][0]) + dt * 0.07, r = Math.hypot(k[1][0], k[1][2]); return [[Math.cos(a) * r, k[1][1], Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit, shake: t => (t < 0.45 ? 0.04 * (1 - t / 0.45) : 0)};
});
