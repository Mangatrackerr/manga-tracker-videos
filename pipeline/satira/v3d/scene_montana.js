// Montaña nevada con una escalera de capítulos en espiral (One Piece: más de 1.100 capítulos).
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = L.grad([[0, '#2d3c8f'], [0.5, '#9a8fd8'], [0.85, '#ffb8a0'], [1, '#ffd9b0']]);
  scene.fog = new T3.Fog(0xcfd8ee, 30, 120);
  scene.add(new T3.HemisphereLight(0xe8f0ff, 0x6a6a80, 1.0));
  const sun = new T3.DirectionalLight(0xfff0dc, 2.4); sun.position.set(25, 30, 20); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, {left: -18, right: 18, top: 22, bottom: -6, near: 1, far: 100}); scene.add(sun);
  L.mesh(scene, new T3.PlaneGeometry(400, 400), L.mat(0xe8eef8, {roughness: 1})).rotation.x = -Math.PI / 2;
  const Rc = 8.5, Hm = 15;
  const mtn = new T3.ConeGeometry(Rc, Hm, 9, 6); { const p = mtn.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i); if (y < Hm / 2 - 0.1 && y > -Hm / 2 + 0.1) { p.setX(i, p.getX(i) * (0.92 + L.rnd() * 0.16)); p.setZ(i, p.getZ(i) * (0.92 + L.rnd() * 0.16)); } } mtn.computeVertexNormals(); }
  L.mesh(scene, mtn, L.mat(0x8a7a8c, {flatShading: true, roughness: 0.95}), 0, Hm / 2, 0);
  L.mesh(scene, new T3.ConeGeometry(Rc * 0.36, Hm * 0.36, 9, 1), L.mat(0xfafcff, {flatShading: true}), 0, Hm - Hm * 0.18 + 0.02, 0);
  for (let i = 0; i < 7; i++) { const a = i * 0.9 + 0.4, r = 22 + L.rnd() * 20, h = 6 + L.rnd() * 9; L.mesh(scene, new T3.ConeGeometry(h * 0.6, h, 7), L.mat(0x9aa0b8, {flatShading: true}), Math.cos(a) * r, h / 2, Math.sin(a) * r); }
  // escalera en espiral: cada escalón, un capítulo
  const NS = 360, turns = 4.3; const steps = new T3.InstancedMesh(new T3.BoxGeometry(1.1, 0.12, 0.42), L.mat(0xffffff, {roughness: 0.7}), NS); steps.castShadow = steps.receiveShadow = true;
  const PAL = [0xe84a5f, 0xf6c445, 0x3f8fe0, 0x52c27a, 0x8a5cf0, 0xff8a3d, 0xf2f2f2, 0x26b5b0];
  const stepPos = []; const m4 = new T3.Matrix4(), q4 = new T3.Quaternion(), e = new T3.Euler();
  for (let i = 0; i < NS; i++) {
    const k = i / (NS - 1), h = k * (Hm - 1.2) + 0.1, th = k * turns * Math.PI * 2, r = Rc * (1 - h / Hm) + 0.55;
    const x = Math.cos(th) * r, z = Math.sin(th) * r; stepPos.push([x, h, z, th]);
    e.set(0, -th, 0); q4.setFromEuler(e); m4.compose(new T3.Vector3(x, h, z), q4, new T3.Vector3(1, 1, 1)); steps.setMatrixAt(i, m4); steps.setColorAt(i, new T3.Color(PAL[i % PAL.length]));
  }
  scene.add(steps);
  // banderas en los hitos
  function flag(i, txt, big = false) { const [x, h, z, th] = stepPos[i]; const g = new T3.Group(); g.position.set(x + Math.cos(th) * 0.5, h, z + Math.sin(th) * 0.5); scene.add(g);
    L.mesh(g, new T3.CylinderGeometry(0.04, 0.04, big ? 2.6 : 1.8, 8), L.mat(0x444455), 0, big ? 1.3 : 0.9, 0);
    const f = new T3.Group(); f.position.set(0, big ? 2.15 : 1.5, 0); g.add(f); const fm = new T3.MeshStandardMaterial({map: L.label(txt, {w: 512, h: 280, bg: big ? '#e23b4e' : '#ffd24a', fg: big ? '#fff' : '#2a1a40', font: 'bold 150px Arial', radius: 10})});
    for (const r of [0, Math.PI]) { const pl = L.mesh(f, new T3.PlaneGeometry(big ? 1.5 : 1.0, big ? 0.8 : 0.55), fm, (big ? 0.75 : 0.5) * (r ? -1 : 1) * 0 + (big ? 0.75 : 0.5), 0, r ? -0.005 : 0.005, false); pl.rotation.y = r; }
    g.userData.f = f; return g; }
  const flags = [flag(33, '100'), flag(163, '500'), flag(327, '1000'), flag(NS - 1, '+1.100', true)];
  flags.forEach(g => { g.lookAt(0, g.position.y, 0); g.rotateY(Math.PI); });
  // escalador
  const P = L.person(scene, {hood: 0xe8742a, pants: 0x2b3a5a}); P.g.scale.setScalar(0.8);
  // copos de nieve
  const sn = new T3.BufferGeometry(); const sp = new Float32Array(1500 * 3); for (let i = 0; i < 1500; i++) { sp[i * 3] = (L.rnd() - 0.5) * 40; sp[i * 3 + 1] = L.rnd() * 25; sp[i * 3 + 2] = (L.rnd() - 0.5) * 40; } sn.setAttribute('position', new T3.BufferAttribute(sp, 3));
  const snow = new T3.Points(sn, new T3.PointsMaterial({color: 0xffffff, size: 0.09, transparent: true, opacity: 0.9})); scene.add(snow);
  const s1 = S[1], s2 = S[2];
  const climb = t => t < s2.s0 ? 150 : 150 + (t - s2.s0) * 2.4;
  function update(t) {
    const fi = Math.min(NS - 2, climb(t)), i0 = Math.floor(fi), f = fi - i0; const a = stepPos[i0], b = stepPos[i0 + 1];
    P.g.position.set(L.lerp(a[0], b[0], f), L.lerp(a[1], b[1], f) + 0.06, L.lerp(a[2], b[2], f)); P.g.rotation.y = -a[3] - Math.PI; L.walk(P, t * 6, 0.45);
    snow.position.y = -((t * 1.2) % 25); snow.rotation.y = t * 0.05;
    flags.forEach((g, k) => g.userData.f.rotation.y = 0.25 * Math.sin(t * 3 + k));
  }
  const sp0 = stepPos[0], c = (i, d, up) => { const [x, h, z, th] = stepPos[i]; return [x + Math.cos(th) * d, h + up, z + Math.sin(th) * d]; };
  const keys = [];
  for (let j = 0; j <= 8; j++) { const i = 2 + j * 7; const ahead = stepPos[Math.min(NS - 1, i + 14)]; keys.push([j * (S[1].s0 - 0.1) / 8, c(i, 2.4 + j * 0.15, 0.9 + j * 0.15), [ahead[0], ahead[1] + 0.6, ahead[2]]]); }
  const tg2 = (i) => { const [x, h, z] = stepPos[i]; return [x, h + 1.4, z]; };
  keys.push(
    [S[1].s0 + 0.2, [24, 9, 26], [0, 7.5, 0]]);
  keys.push(
    [S[2].s0 - 0.05, [27, 11, 22], [0, 8, 0]],
    [S[2].s0 + 0.25, c(143, 4.2, 1.6), tg2(151)],
    [S[3].s0, c(150, 4.4, 1.9), tg2(158)],
    [S[3].s0 + 0.6, [26, 12, 24], [0, 8, 0]]);
  const orbit = (dt, k) => { const a = Math.atan2(k[1][2], k[1][0]) + dt * 0.12, r = Math.hypot(k[1][0], k[1][2]); return [[Math.cos(a) * r, k[1][1], Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit, fov: t => t < S[1].s0 ? 62 - 10 * L.smooth(t / S[1].s0) : 52};
});
