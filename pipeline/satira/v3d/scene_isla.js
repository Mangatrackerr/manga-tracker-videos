// Isla desierta al atardecer con un cofre de tres huecos: solo puedes llevarte tres animes.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = L.grad([[0, '#3a3a9a'], [0.45, '#d070a0'], [0.75, '#ff9a6a'], [1, '#ffd38a']]);
  scene.fog = new T3.Fog(0xf3a07a, 30, 140);
  scene.add(new T3.HemisphereLight(0xffd8c0, 0x305070, 1.0));
  const sun = new T3.DirectionalLight(0xffc890, 2.6); sun.position.set(-30, 14, -20); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, {left: -10, right: 10, top: 10, bottom: -10, near: 1, far: 90}); scene.add(sun);
  L.mesh(scene, new T3.SphereGeometry(10, 32, 16), new T3.MeshBasicMaterial({color: 0xffe0a0, fog: false}), -150, 18, -100, false);
  // mar con olas (vértices animados)
  const seaG = new T3.PlaneGeometry(260, 260, 110, 110); seaG.rotateX(-Math.PI / 2); const sea0 = seaG.attributes.position.array.slice();
  const sea = L.mesh(scene, seaG, L.mat(0x2a7fb0, {roughness: 0.25, metalness: 0.1, flatShading: true}), 0, 0, 0, false); sea.receiveShadow = true;
  // isla
  const isl = new T3.SphereGeometry(6, 40, 20, 0, Math.PI * 2, 0, Math.PI / 2); isl.scale(1, 0.22, 1);
  L.mesh(scene, isl, L.mat(0xf2d49a, {roughness: 1}), 0, -0.25, 0);
  // palmeras
  const palms = [];
  function palm(x, z, h, lean) { const g = new T3.Group(); g.position.set(x, 0.6, z); scene.add(g);
    const cv = new T3.CatmullRomCurve3([new T3.Vector3(0, 0, 0), new T3.Vector3(lean * 0.15, h * 0.35, 0), new T3.Vector3(lean * 0.55, h * 0.7, 0), new T3.Vector3(lean * 1.0, h, 0)]);
    L.mesh(g, new T3.TubeGeometry(cv, 24, 0.15, 8, false), L.mat(0x7a4c2a, {roughness: 0.9}), 0, 0, 0);
    const top = new T3.Group(); top.position.set(lean * 1.0, h, 0); g.add(top);
    for (let k = 0; k < 7; k++) { const lf = new T3.Group(); lf.rotation.y = k / 7 * Math.PI * 2; top.add(lf); const m = L.mesh(lf, new T3.ConeGeometry(0.35, 2.6, 4), L.mat(0x3f9a4a, {flatShading: true}), 1.2, -0.3, 0); m.rotation.z = -Math.PI / 2 - 0.35; m.scale.set(1, 1, 0.25); }
    L.mesh(top, new T3.SphereGeometry(0.16, 10, 8), L.mat(0x6a4a2a), 0.15, -0.15, 0.1); palms.push(top); return g; }
  palm(-2.2, -1.2, 4.2, 1); palm(-1.0, -2.6, 3.4, -1); palm(2.6, -2.0, 3.8, 1.2);
  // cofre con tres huecos
  const chest = new T3.Group(); chest.position.set(0.6, 0.95, 1.0); chest.rotation.y = -0.35; scene.add(chest);
  const wood = L.mat(0x8a5230, {roughness: 0.8}), gold = L.mat(0xf2c040, {metalness: 0.7, roughness: 0.3});
  L.mesh(chest, new T3.BoxGeometry(1.5, 0.7, 0.9), wood, 0, 0.35, 0);
  L.mesh(chest, new T3.BoxGeometry(1.52, 0.08, 0.92), gold, 0, 0.7, 0);
  for (const x of [-0.5, 0, 0.5]) L.mesh(chest, new T3.BoxGeometry(0.06, 0.62, 0.04), L.mat(0x5a3418), x + 0.25, 0.36, 0.46);
  const lid = new T3.Group(); lid.position.set(0, 0.72, -0.45); chest.add(lid);
  L.mesh(lid, new T3.BoxGeometry(1.52, 0.14, 0.92), wood, 0, 0.07, 0.46); L.mesh(lid, new T3.BoxGeometry(1.54, 0.04, 0.94), gold, 0, 0.15, 0.46);
  L.mesh(lid, new T3.BoxGeometry(0.16, 0.18, 0.06), gold, 0, 0.0, 0.93);
  const glow = new T3.PointLight(0xffd070, 0, 4); glow.position.set(0, 1.0, 0); chest.add(glow);
  const books = []; for (let i = 0; i < 3; i++) { const b = L.mesh(chest, new T3.BoxGeometry(0.36, 0.56, 0.1), L.mat([0xe84a5f, 0x3f8fe0, 0x52c27a][i], {emissive: [0xe84a5f, 0x3f8fe0, 0x52c27a][i], emissiveIntensity: 0.35}), -0.45 + i * 0.45, 0.55, 0); books.push(b); }
  // gaviotas
  const gulls = []; for (let i = 0; i < 5; i++) { const g = new T3.Group(); for (const s of [-1, 1]) { const w = L.mesh(g, new T3.BoxGeometry(0.5, 0.03, 0.14), L.mat(0xf8f8f8), s * 0.25, 0, 0, false); w.userData.s = s; } scene.add(g); g.userData = {r: 6 + i * 2, h: 5 + i * 0.8, v: 0.25 + i * 0.05, a: i * 1.3}; gulls.push(g); }
  // botella con mensaje que flota (gancho)
  const bottle = new T3.Group(); scene.add(bottle);
  L.mesh(bottle, new T3.CylinderGeometry(0.12, 0.12, 0.45, 16), new T3.MeshStandardMaterial({color: 0x7fe0b0, transparent: true, opacity: 0.6, roughness: 0.1}), 0, 0, 0).rotation.z = Math.PI / 2;
  L.mesh(bottle, new T3.CylinderGeometry(0.05, 0.05, 0.2, 10), L.mat(0x8a5a34), 0.3, 0, 0).rotation.z = Math.PI / 2;
  const s2 = S[2]; const tLid = S[0].s0 + 0.6, tB = [s2.line + 0.02 * s2.ldur, s2.line + 0.18 * s2.ldur, s2.line + 0.32 * s2.ldur];
  function update(t) {
    const p = seaG.attributes.position.array;
    for (let i = 0; i < p.length; i += 3) { const x = sea0[i], z = sea0[i + 2]; p[i + 1] = 0.18 * Math.sin(x * 0.35 + t * 1.6) + 0.14 * Math.cos(z * 0.3 + t * 1.3) + 0.06 * Math.sin((x + z) * 0.9 + t * 2.4); }
    seaG.attributes.position.needsUpdate = true; seaG.computeVertexNormals();
    palms.forEach((pt, k) => { pt.rotation.z = 0.06 * Math.sin(t * 1.2 + k); pt.rotation.x = 0.04 * Math.cos(t * 1.0 + k); });
    gulls.forEach((g, gi) => { const u = g.userData, a = u.a + t * u.v; g.position.set(Math.cos(a) * u.r, u.h + 0.3 * Math.sin(t * 2 + u.a), Math.sin(a) * u.r); g.rotation.y = -a; if (gi === 0 && t < 2.2) { const k = t / 2.2; g.position.set(L.lerp(4, -5, k), L.lerp(1.3, 3, k), L.lerp(14, 6, k)); g.rotation.y = 2.3; } g.children.forEach(w => w.rotation.z = w.userData.s * 0.5 * Math.sin(t * 7 + u.a)); });
    bottle.position.set(1.8 - t * 0.15, 0.12 + 0.12 * Math.sin(t * 1.6), 6.5); bottle.rotation.set(0.2 * Math.sin(t * 1.3), t * 0.2, 0.25 * Math.sin(t * 1.6));
    const kl = L.easeOut((t - tLid) / 0.7); lid.rotation.x = -1.9 * L.clamp(kl);
    books.forEach((b, i) => { const k = L.easeOut((t - tB[i]) / 0.4); b.visible = t > tB[i]; b.position.y = 0.92 + 0.9 * (1 - k); b.rotation.y = (1 - k) * 3; });
    glow.intensity = (t > tB[0] ? 4 : 1.5 * L.clamp(kl)) + 0.6 * Math.sin(t * 2);
  }
  const keys = [
    [0.0, [3.0, 0.7, 20.0], [1.0, 0.8, 8.0]],
    [S[1].s0 - 0.1, [3.0, 2.0, 6.0], [0.4, 1.2, 0.8]],
    [S[1].s0 + 0.2, [-9, 3.5, 11], [0, 1.6, 0]],
    [S[2].s0 - 0.05, [-11, 4.5, 8], [0, 1.6, 0]],
    [S[2].s0 + 0.3, [2.3, 2.6, 4.4], [0.6, 1.5, 1.0]],
    [S[3].s0, [2.6, 2.8, 4.8], [0.6, 1.5, 1.0]],
    [S[3].s0 + 0.6, [7, 4, 9], [0, 1.5, 0]],
  ];
  const orbit = (dt, k) => { const a = Math.atan2(k[1][2], k[1][0]) + dt * 0.14, r = Math.hypot(k[1][0], k[1][2]); return [[Math.cos(a) * r, k[1][1], Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit};
});
