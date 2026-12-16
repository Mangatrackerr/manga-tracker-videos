// Desierto con un reloj de arena gigante: una semana entera para un capítulo.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = L.grad([[0, '#3a78c8'], [0.6, '#8fc0f0'], [1, '#ffe2b0']]);
  scene.fog = new T3.Fog(0xf5d8a8, 30, 140);
  scene.add(new T3.HemisphereLight(0xfff2d8, 0xb08050, 1.0));
  const sun = new T3.DirectionalLight(0xfff0d0, 2.6); sun.position.set(20, 25, 10); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, {left: -12, right: 12, top: 14, bottom: -6, near: 1, far: 80}); scene.add(sun);
  // dunas
  const dg = new T3.PlaneGeometry(300, 300, 120, 120); dg.rotateX(-Math.PI / 2); { const p = dg.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i), r = Math.hypot(x, z); const h = (Math.sin(x * 0.08) * Math.cos(z * 0.06) * 2.2 + Math.sin(x * 0.03 + z * 0.05) * 3) * L.smooth((r - 10) / 25); p.setY(i, h); } dg.computeVertexNormals(); }
  L.mesh(scene, dg, L.mat(0xe8c27a, {roughness: 1, flatShading: true}));
  for (let i = 0; i < 9; i++) { const g = new T3.Group(); const a = i * 0.7 + 0.3, r = 9 + L.rnd() * 10; g.position.set(Math.cos(a) * r, 0, Math.sin(a) * r - 4); scene.add(g); const c = L.mat(0x4f9a50, {flatShading: true});
    L.mesh(g, new T3.CapsuleGeometry(0.3, 1.8, 4, 8), c, 0, 1.2, 0); const ar = L.mesh(g, new T3.CapsuleGeometry(0.18, 0.6, 4, 8), c, 0.45, 1.5, 0); ar.rotation.z = -0.6; }
  // reloj de arena gigante
  const HG = new T3.Group(); HG.position.set(0, 0, 0); scene.add(HG);
  const pivot = new T3.Group(); pivot.position.y = 3.2; HG.add(pivot);
  const wood = L.mat(0x8a5230, {roughness: 0.7});
  for (const y of [-3, 3]) L.mesh(pivot, new T3.CylinderGeometry(2.0, 2.0, 0.3, 32), wood, 0, y, 0);
  for (let k = 0; k < 3; k++) { const a = k / 3 * Math.PI * 2; L.mesh(pivot, new T3.CylinderGeometry(0.12, 0.12, 6, 10), wood, Math.cos(a) * 1.8, 0, Math.sin(a) * 1.8); }
  const glassM = new T3.MeshStandardMaterial({color: 0xd8f0ff, transparent: true, opacity: 0.18, roughness: 0.05, depthWrite: false});
  L.mesh(pivot, new T3.ConeGeometry(1.5, 2.8, 32, 1, true), glassM, 0, -1.45, 0, false).rotation.x = Math.PI;
  L.mesh(pivot, new T3.ConeGeometry(1.5, 2.8, 32, 1, true), glassM, 0, 1.45, 0, false);
  const sandM = L.mat(0xf2c25a, {roughness: 0.9});
  const topSand = L.mesh(pivot, new T3.ConeGeometry(1.3, 2.4, 32), sandM, 0, 1.4, 0, false);   // apunta abajo: arena de arriba
  topSand.rotation.x = Math.PI;
  const botSand = L.mesh(pivot, new T3.ConeGeometry(1.35, 1.2, 32), sandM, 0, -2.3, 0, false);
  const stream = L.mesh(pivot, new T3.CylinderGeometry(0.04, 0.04, 2.8, 8), sandM, 0, -1.4, 0, false);
  // pedestal con el capítulo semanal
  const ped = new T3.Group(); ped.position.set(3.6, 0, 1.6); scene.add(ped);
  L.mesh(ped, new T3.CylinderGeometry(0.5, 0.6, 1.1, 16), L.mat(0xd8c8a8), 0, 0.55, 0);
  const book = new T3.Group(); book.position.set(0, 1.35, 0); ped.add(book);
  const bL = L.mesh(book, new T3.BoxGeometry(0.42, 0.04, 0.6), L.mat(0xe84a5f), -0.21, 0, 0); const bR = L.mesh(book, new T3.BoxGeometry(0.42, 0.04, 0.6), L.mat(0xe84a5f), 0.21, 0, 0);
  const bookLight = new T3.PointLight(0xffe08a, 0, 4); bookLight.position.set(0, 0.6, 0); book.add(bookLight);
  // lector (se sienta a esperar)
  const P = L.person(scene, {hood: 0x3a6ad8, pants: 0x3a3a46}); P.g.position.set(4.6, 0, 2.4); P.g.rotation.y = -1.0;
  // siete piedras de los días
  const days = ['L', 'M', 'X', 'J', 'V', 'S', 'D'].map((d, i) => { const a = -0.95 + i * 0.317; const g = new T3.Group(); g.position.set(Math.sin(a) * 7.5, 0, -Math.cos(a) * 7.5 - 0.5); scene.add(g);
    const st = L.mesh(g, new T3.BoxGeometry(1.1, 1.6, 0.4), L.mat(0xb8a48a, {emissive: 0xffc040, emissiveIntensity: 0}), 0, 0.7, 0);
    L.mesh(g, new T3.PlaneGeometry(0.9, 0.9), new T3.MeshBasicMaterial({map: L.label(d, {w: 128, h: 128, fg: '#5a3a20', font: 'bold 100px Arial'}), transparent: true}), 0, 0.9, 0.21, false); g.lookAt(0, 0, 9); return st; });
  const dust = []; for (let i = 0; i < 30; i++) { const m = L.mesh(scene, new T3.SphereGeometry(0.12 + L.rnd() * 0.15, 8, 6), new T3.MeshStandardMaterial({color: 0xf0d8a0, transparent: true, opacity: 0.6, depthWrite: false}), 0, 0, 0, false); m.userData = {a: L.rnd() * 6.28, v: 2 + L.rnd() * 3, up: L.rnd() * 2}; dust.push(m); }
  const s1 = S[1], s2 = S[2]; const tBook = s1.line + 0.3 * s1.ldur, tRead = s2.line, tDays = s2.line + 0.45 * s2.ldur;
  function update(t) {
    const flip = L.easeOut((t + 0.15) / 0.7); pivot.rotation.z = Math.PI * (1 - flip);
    dust.forEach(d => { const u = d.userData, k = L.clamp((t + 0.15) / 1.4); d.visible = k < 1 && t > -0.15; d.position.set(Math.cos(u.a) * (1.5 + k * u.v), 0.2 + u.up * k, Math.sin(u.a) * (1.5 + k * u.v)); d.material.opacity = 0.6 * (1 - k); d.scale.setScalar(1 + 2 * k); });
    const lvl = L.clamp((t - 0.6) / (L.TL.total - 0.6)); topSand.scale.set(1 - lvl * 0.55, 1 - lvl * 0.55, 1 - lvl * 0.55); botSand.scale.set(0.5 + lvl * 0.6, 0.5 + lvl * 0.6, 0.5 + lvl * 0.6); stream.visible = flip > 0.95;
    const kb = L.easeOut((t - tBook) / 0.5); book.visible = t > tBook; book.position.y = 1.35 + 0.15 * Math.sin(t * 2) + (1 - kb) * 2; book.rotation.y = t * 0.6; bookLight.intensity = 3 * kb;
    const open = t > tRead ? L.smooth((t - tRead) / 0.4) * (1 - L.smooth((t - tRead - 1.6) / 0.4)) : 0; bL.rotation.z = open * 1.2; bR.rotation.z = -open * 1.2;
    days.forEach((st, i) => { st.material.emissiveIntensity = t > tDays + i * 0.28 ? 0.9 : 0; });
    P.head.rotation.x = t > tRead && t < tRead + 2 ? 0.4 : -0.1; P.armL.rotation.x = P.armR.rotation.x = t > tRead && t < tRead + 2 ? -1.0 : 0;
  }
  const keys = [
    [0.0, [2.2, 1.2, 6.0], [0, 3.0, 0]],
    [S[1].s0 - 0.1, [5.5, 3.5, 11], [0.5, 3.0, 0]],
    [S[1].s0 + 0.2, [8, 3.0, 8], [2.6, 1.6, 1.2]],
    [S[2].s0 - 0.05, [8.5, 3.2, 7], [3.0, 1.5, 1.4]],
    [S[2].s0 + 0.2, [7.5, 2.2, 6.5], [3.8, 1.3, 1.8]],
    [S[2].line + 0.42 * S[2].ldur, [7.8, 2.4, 6.8], [3.8, 1.3, 1.8]],
    [S[2].line + 0.42 * S[2].ldur + 0.4, [-10.5, 4.2, 4.5], [-1.0, 1.2, -6]],
    [S[3].s0, [-11, 4.4, 4], [-1.0, 1.2, -6]],
    [S[3].s0 + 0.6, [9, 6, 12], [0, 3, 0]],
  ];
  const orbit = (dt, k) => { const a = Math.atan2(k[1][2], k[1][0]) + dt * 0.12, r = Math.hypot(k[1][0], k[1][2]); return [[Math.cos(a) * r, k[1][1], Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit, shake: t => (t > 0.2 && t < 0.8) ? 0.06 * (1 - (t - 0.2) / 0.6) : 0};
});
