// Cueva del tesoro: manhwas buenísimos escondidos bajo los de siempre.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = new T3.Color(0x0a0604); scene.fog = new T3.Fog(0x0a0604, 6, 26);
  scene.add(new T3.HemisphereLight(0xa08060, 0x201008, 1.3));
  // túnel de roca (cilindro por dentro con vértices desplazados)
  const tg = new T3.CylinderGeometry(3.2, 3.2, 40, 24, 30, true); tg.rotateX(Math.PI / 2);
  { const p = tg.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i); const n = 1 + 0.12 * Math.sin(z * 1.3 + x * 2) + 0.1 * Math.cos(y * 2.5 + z * 0.7) + (L.rnd() - 0.5) * 0.08; p.setX(i, x * n); p.setY(i, y * n); } tg.computeVertexNormals(); }
  const tun = L.mesh(scene, tg, L.mat(0x5a4030, {side: T3.BackSide, flatShading: true, roughness: 1}), 0, 1.6, -10, false); tun.receiveShadow = true;
  L.mesh(scene, new T3.PlaneGeometry(8, 44), L.mat(0x3a2a1e, {roughness: 1}), 0, 0, -10).rotation.x = -Math.PI / 2;
  // cámara del tesoro al fondo (más ancha)
  const room = L.mesh(scene, new T3.SphereGeometry(7, 28, 20), L.mat(0x4a3424, {side: T3.BackSide, flatShading: true}), 0, 2, -32, false);
  // antorchas
  const torches = [];
  for (let i = 0; i < 6; i++) { const z = 2 - i * 6, x = i % 2 ? 2.6 : -2.6; const g = new T3.Group(); g.position.set(x, 2.0, z); scene.add(g);
    L.mesh(g, new T3.CylinderGeometry(0.06, 0.08, 0.7, 8), L.mat(0x5a3a20), 0, 0, 0, false);
    const fl = L.mesh(g, new T3.ConeGeometry(0.13, 0.4, 10), new T3.MeshBasicMaterial({color: 0xffa040}), 0, 0.5, 0, false);
    const pl = new T3.PointLight(0xff9a40, 22, 10, 1.4); pl.position.set(0, 0.6, 0); g.add(pl); torches.push({fl, pl, p: L.rnd() * 6}); }
  // montaña de libros "de siempre" (grises) con la joya brillando debajo
  const TZ = -30; const pile = new T3.Group(); pile.position.set(0, 0, TZ); scene.add(pile);
  const gray = [0x8a8a92, 0x9a9aa2, 0x76767e, 0xa8a8b0];
  for (let i = 0; i < 70; i++) { const a = L.rnd() * 6.28, r = Math.sqrt(L.rnd()) * 1.8, h = (1.8 - r) * 0.7 + L.rnd() * 0.2; const b = L.mesh(pile, new T3.BoxGeometry(0.3, 0.06, 0.42), L.mat(gray[i % 4], {roughness: 0.8}), Math.cos(a) * r, h, Math.sin(a) * r); b.rotation.set((L.rnd() - 0.5) * 0.6, L.rnd() * 3, (L.rnd() - 0.5) * 0.6); }
  const gemBook = new T3.Group(); pile.add(gemBook);
  const bkM = L.mat(0x30d0b0, {emissive: 0x30d0b0, emissiveIntensity: 0.6, roughness: 0.3});
  const bkL = L.mesh(gemBook, new T3.BoxGeometry(0.34, 0.06, 0.5), bkM, -0.17, 0, 0); const bkR = L.mesh(gemBook, new T3.BoxGeometry(0.34, 0.06, 0.5), bkM, 0.17, 0, 0);
  const pages = []; for (let i = 0; i < 8; i++) { const pg = L.mesh(gemBook, new T3.PlaneGeometry(0.3, 0.44), new T3.MeshStandardMaterial({color: 0xfff8e8, side: T3.DoubleSide, emissive: 0xfff0c0, emissiveIntensity: 0.3}), 0.15, 0.04, 0, false); pg.geometry.translate(0.15, 0, 0); pg.position.x = 0; pg.rotation.x = -Math.PI / 2; pages.push(pg); }
  const gemL = new T3.PointLight(0x40ffd0, 0, 8); gemBook.add(gemL); gemL.position.set(0, 0.5, 0);
  const glowT = L.tex(256, 256, (g) => { const rg = g.createRadialGradient(128, 128, 0, 128, 128, 128); rg.addColorStop(0, 'rgba(120,255,220,0.9)'); rg.addColorStop(1, 'rgba(40,200,180,0)'); g.fillStyle = rg; g.fillRect(0, 0, 256, 256); });
  const halo = L.sprite(gemBook, glowT, 2.5, 2.5, 0, 0.1, 0); halo.material.blending = T3.AdditiveBlending;
  // cofre con monedas y gemas a un lado
  const chest = new T3.Group(); chest.position.set(-2.6, 0, TZ + 1.2); chest.rotation.y = 0.6; scene.add(chest);
  L.mesh(chest, new T3.BoxGeometry(1.2, 0.6, 0.8), L.mat(0x7a4a28), 0, 0.3, 0); L.mesh(chest, new T3.BoxGeometry(1.1, 0.12, 0.7), L.mat(0xf2c040, {metalness: 0.8, roughness: 0.3, emissive: 0x805010, emissiveIntensity: 0.4}), 0, 0.62, 0);
  const lid = L.mesh(chest, new T3.BoxGeometry(1.22, 0.12, 0.82), L.mat(0x7a4a28), 0, 0.95, -0.38); lid.rotation.x = -1.2;
  const gems = []; for (let i = 0; i < 14; i++) { const gm = L.mesh(scene, new T3.OctahedronGeometry(0.1 + L.rnd() * 0.08), L.mat([0xff4f7a, 0x4fd8ff, 0xffd24a, 0x9a6aff][i % 4], {emissive: [0xff4f7a, 0x4fd8ff, 0xffd24a, 0x9a6aff][i % 4], emissiveIntensity: 0.5, metalness: 0.3, roughness: 0.2}), -3 + L.rnd() * 6, 0.12, TZ + (L.rnd() - 0.2) * 3); gm.userData.p = L.rnd() * 6; gems.push(gm); }
  // chispas que flotan
  const sparks = []; for (let i = 0; i < 40; i++) { const s = L.sprite(scene, glowT, 0.12, 0.12, 0, 0, 0); s.material = s.material.clone(); s.material.blending = T3.AdditiveBlending; s.userData = {a: L.rnd() * 6.28, r: 0.3 + L.rnd() * 1.2, v: 0.3 + L.rnd() * 0.5, p: L.rnd()}; sparks.push(s); }
  const s1 = S[1], s2 = S[2]; const tRise = s2.line + 0.15 * s2.ldur, tOpen = s2.line + 0.45 * s2.ldur;
  function update(t) {
    torches.forEach(o => { const f = 0.85 + 0.15 * Math.sin(t * 5 + o.p) * Math.sin(t * 3.3 + o.p * 2); o.fl.scale.set(1, f, 1); o.pl.intensity = 20 * f; });
    const kr = L.easeOut((t - tRise) / 0.9); gemBook.position.set(0, 0.55 + kr * 1.1 + 0.06 * Math.sin(t * 2), 0); gemBook.rotation.y = t * 0.5 * (t > tRise ? 1 : 0.3);
    gemL.intensity = (t < s1.s0 ? 2 : 4) + 3 * kr + 0.5 * Math.sin(t * 1.5); halo.scale.setScalar(1.4 + 0.8 * kr + 0.1 * Math.sin(t * 1.8));
    const op = L.smooth((t - tOpen) / 0.4); bkL.rotation.z = op * 1.3; bkR.rotation.z = -op * 1.3; bkL.position.x = -0.17 * (1 - op * 0.3); bkR.position.x = 0.17 * (1 - op * 0.3);
    pages.forEach((pg, i) => { const ph = ((t - tOpen) * 2.2 + i / 8) % 1; pg.visible = op > 0.5; pg.rotation.z = ph * Math.PI; pg.position.x = -0.0; });
    gems.forEach(g => { g.rotation.y = t + g.userData.p; g.position.y = 0.12 + 0.02 * Math.sin(t * 2 + g.userData.p); });
    sparks.forEach(s => { const u = s.userData, k = (t * u.v + u.p) % 1; s.position.set(Math.cos(u.a + t * 0.4) * u.r, gemBook.position.y + k * 2.2, TZ + Math.sin(u.a + t * 0.4) * u.r); s.material.opacity = Math.sin(k * Math.PI); });
  }
  const keys = [
    [0.0, [0, 1.6, 4.5], [0, 1.4, -6]],
    [S[1].s0 - 0.1, [0, 1.7, TZ + 9], [0, 1.0, TZ]],
    [S[1].s0 + 0.2, [2.4, 3.0, TZ + 5.2], [0, 0.9, TZ]],
    [S[2].s0 - 0.05, [2.8, 2.8, TZ + 4.6], [0, 1.0, TZ]],
    [S[2].s0 + 0.3, [-1.8, 2.2, TZ + 4.0], [0, 1.4, TZ]],
    [S[3].s0, [-1.6, 2.3, TZ + 3.6], [0, 1.7, TZ]],
    [S[3].s0 + 0.6, [3, 3.0, TZ + 5], [0, 1.4, TZ]],
  ];
  const orbit = (dt, k) => { const cz = TZ; const a = Math.atan2(k[1][2] - cz, k[1][0]) + dt * 0.15, r = Math.hypot(k[1][0], k[1][2] - cz); return [[Math.cos(a) * r, k[1][1], cz + Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit, fov: t => t < S[1].s0 ? 70 - 18 * L.smooth(t / S[1].s0) : 52};
});
