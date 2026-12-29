// Biblioteca mágica: portal isekai que gira + estrella de magia flotando → móvil gigante con portadas que no se acaban y un reloj que vuela.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = new T3.Color(0x1a1030); scene.fog = new T3.Fog(0x1a1030, 6, 18);
  L.toonLights(scene, {sky: 0xc0a0ff, ground: 0x3a2a3a, sun: 0xffe0c0, sunPos: [3, 8, 5], hemi: 1.1, sunI: 1.3, rim: 0xff7ae0});
  const portalL = new T3.PointLight(0xa070ff, 16, 6); portalL.position.set(0.9, 1.8, -0.6); scene.add(portalL);
  L.tmesh(scene, new T3.BoxGeometry(14, 0.1, 12), 0x6a3a3a, 0, -0.05, 0, 0);
  // estanterías altas llenas de libros de colores
  const bc = [0xe23b4e, 0x3a7af0, 0xffd24a, 0x4aa070, 0xb07aff, 0xff9a3a, 0x2a2a4a];
  for (const [x, z, ry] of [[-2.6, -2.2, 0.5], [0, -3.0, 0], [2.6, -2.2, -0.5], [-3.6, 0.2, 1.3], [3.6, 0.2, -1.3]]) { const sh = new T3.Group(); sh.position.set(x, 0, z); sh.rotation.y = ry; scene.add(sh);
    L.tmesh(sh, new T3.BoxGeometry(2.4, 4.2, 0.08), 0x6a4a2a, 0, 2.1, -0.22, 0.04); for (const sx of [-1.18, 1.18]) L.tmesh(sh, new T3.BoxGeometry(0.08, 4.2, 0.5), 0x5a3a1a, sx, 2.1, 0, 0.03);
    for (let r = 0; r < 6; r++) { L.tmesh(sh, new T3.BoxGeometry(2.3, 0.05, 0.48), 0x5a3a1a, 0, 0.3 + r * 0.66, 0.02, 0); let xx = -1.05;
      while (xx < 1.0) { const w = 0.08 + L.rnd() * 0.08, h = 0.38 + L.rnd() * 0.18; L.tmesh(sh, new T3.BoxGeometry(w, h, 0.32), bc[Math.floor(L.rnd() * 7)], xx + w / 2, 0.33 + r * 0.66 + h / 2, 0.08, 0.012); xx += w + 0.015; } } }
  // velas flotantes
  const candles = []; for (let k = 0; k < 10; k++) { const g = new T3.Group(); g.position.set(-2.5 + L.rnd() * 5, 2.6 + L.rnd() * 1.4, -1.5 + L.rnd() * 2.5); scene.add(g);
    L.tmesh(g, new T3.CylinderGeometry(0.05, 0.05, 0.22, 10), 0xfff4e0, 0, 0, 0, 0.015);
    L.mesh(g, new T3.SphereGeometry(0.035, 8, 6), new T3.MeshBasicMaterial({color: 0xffc040}), 0, 0.15, 0, false); g.userData.p = L.rnd() * 6; candles.push(g); }
  // portal isekai: anillos que giran + disco brillante
  const portal = new T3.Group(); portal.position.set(0.6, 1.9, -0.7); scene.add(portal);
  const disc = new T3.Mesh(new T3.CircleGeometry(0.62, 40), new T3.MeshBasicMaterial({map: L.tex(256, 256, (g, w, h) => { const gr = g.createRadialGradient(128, 128, 10, 128, 128, 128); gr.addColorStop(0, '#ffffff'); gr.addColorStop(0.35, '#c090ff'); gr.addColorStop(1, '#3a1a8a'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }), transparent: true})); portal.add(disc);
  const pr = []; for (let k = 0; k < 4; k++) { const r = new T3.Mesh(new T3.TorusGeometry(0.66 + k * 0.08, 0.022, 6, 60, Math.PI * (1.2 + k * 0.2)), new T3.MeshBasicMaterial({color: [0xd0a0ff, 0x9a6aff, 0xff9ae0, 0x7ad0ff][k]})); portal.add(r); pr.push(r); }
  // estrella de magia
  const shape = new T3.Shape(); for (let j = 0; j < 10; j++) { const R = j % 2 ? 0.12 : 0.3, a = -Math.PI / 2 + j * Math.PI / 5; j ? shape.lineTo(Math.cos(a) * R, Math.sin(a) * R) : shape.moveTo(Math.cos(a) * R, Math.sin(a) * R); }
  const star = L.tmesh(scene, new T3.ExtrudeGeometry(shape, {depth: 0.08, bevelEnabled: true, bevelSize: 0.02, bevelThickness: 0.02}), 0xffd24a, -0.35, 2.55, -0.5, 0.03);
  const sparks = L.particles(scene, 40, {color: 0xfff0a0, size: 0.05, box: [1.2, 1.2, 0.6], y0: 1.5}); sparks.position.set(-0.35, 0.5, -0.5);
  // móvil gigante con portadas que pasan sin parar (escena 1)
  const phone = new T3.Group(); phone.position.set(0.9, 1.55, -0.3); phone.rotation.y = -0.25; scene.add(phone);
  L.tmesh(phone, new T3.BoxGeometry(1.1, 2.0, 0.08), 0x15121e, 0, 0, 0, 0.04);
  const tiles = L.tex(256, 512, (g, w, h) => { g.fillStyle = '#20202c'; g.fillRect(0, 0, w, h); const cc = ['#ff6a8a', '#5ab0ff', '#ffd24a', '#6ad08a', '#b07aff'];
    for (let r = 0; r < 4; r++) for (let k = 0; k < 3; k++) { g.fillStyle = cc[(r * 3 + k) % 5]; g.beginPath(); g.roundRect(12 + k * 80, 12 + r * 125, 70, 112, 8); g.fill(); } });
  tiles.wrapT = T3.RepeatWrapping;
  const scr = new T3.Mesh(new T3.PlaneGeometry(0.98, 1.85), new T3.MeshBasicMaterial({map: tiles})); scr.position.z = 0.045; phone.add(scr);
  // reloj grande que vuela
  const clock = new T3.Group(); clock.position.set(-1.1, 2.4, -0.6); scene.add(clock);
  L.tmesh(clock, new T3.CylinderGeometry(0.38, 0.38, 0.07, 32), 0xffffff, 0, 0, 0, 0.03).rotation.x = Math.PI / 2;
  const hand = new T3.Group(); hand.position.z = 0.05; clock.add(hand); L.mesh(hand, new T3.BoxGeometry(0.03, 0.3, 0.02), L.toon(0xe23b4e), 0, 0.14, 0, false);
  // chica
  const c = L.chibi(scene, {hairStyle: 'bob', hair: 0xc8401a, top: 0x3aa04a, bottom: 0x3a3a6a, eyes: 0x3a7a4a, girl: true, scale: 1.1});
  c.g.position.set(-0.5, 0, 0.6); c.g.rotation.y = 0.35;
  const t1 = S[1].s0, t2 = S[2].s0;
  function update(t) {
    candles.forEach(g => { g.position.y += 0; g.children[1].scale.setScalar(1 + 0.2 * Math.sin(t * 9 + g.userData.p)); g.rotation.z = 0.05 * Math.sin(t + g.userData.p); g.position.y = g.userData.y0 = (g.userData.y0 || g.position.y); g.position.y = g.userData.y0 + 0.08 * Math.sin(t * 1.3 + g.userData.p); });
    const magic = t < t1;
    portal.visible = star.visible = sparks.visible = magic; phone.visible = clock.visible = !magic;
    pr.forEach((r, k) => { r.rotation.z = t * (1.2 + k * 0.5) * (k % 2 ? -1 : 1); }); disc.rotation.z = -t * 0.6; portal.scale.setScalar(L.easeOut((t + 0.1) / 0.5)); portalL.intensity = magic ? 16 : 0;
    star.rotation.y = t * 1.6; star.position.y = 2.55 + 0.1 * Math.sin(t * 2); sparks.userData.update(t, 0.4);
    tiles.offset.y = -t * 1.6;                        // scroll infinito
    hand.rotation.z = -Math.max(0, t - t1) * 7;      // el reloj vuela
    if (magic) { L.cpose(c, 'point', t, L.clamp(t / 0.3), 'idle'); L.cface(c, t < 1.2 ? 'open' : 'happy'); }
    else { L.cpose(c, 'shrug', t, L.clamp((t - t1) / 0.4), 'point'); L.cface(c, 'frown'); }
  }
  const keys = [
    [0.0, [0.1, 1.8, 3.3], [0.1, 1.7, -0.6]],
    [0.7, [0.0, 1.9, 3.8], [0.2, 1.6, -0.6]],
    [t1 - 0.05, [-0.3, 2.0, 4.0], [0.2, 1.6, -0.6]],
    [t1 + 0.4, [-0.2, 1.7, 3.4], [0.2, 1.5, -0.3]],
    [t2 - 0.05, [0.0, 1.8, 3.6], [0.2, 1.5, -0.3]],
    [t2 + 0.6, [1.8, 2.4, 4.4], [0.0, 1.6, -0.5]],
  ];
  const orbit = (dt, k) => { const a = Math.atan2(k[1][2], k[1][0]) + dt * 0.08, r = Math.hypot(k[1][0], k[1][2]); return [[Math.cos(a) * r, k[1][1], Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit, shake: t => (t < 0.45 ? 0.04 * (1 - t / 0.45) : 0)};
});
