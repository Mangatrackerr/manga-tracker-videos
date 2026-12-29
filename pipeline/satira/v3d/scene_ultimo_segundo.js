// Cráter al atardecer: el chico chibi con aura → paliza (vida al 1 %) → transformación con pelo dorado (NIVEL 2).
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  const skyT = L.grad([[0, '#2a1a5a'], [0.45, '#c8507a'], [0.75, '#ffb060'], [1, '#ffe0a0']]);
  const sky = new T3.Mesh(new T3.SphereGeometry(80, 32, 16), new T3.MeshBasicMaterial({map: skyT, side: T3.BackSide})); scene.add(sky);
  scene.fog = new T3.Fog(0xe89a7a, 18, 70);
  L.toonLights(scene, {sky: 0xffd0b0, ground: 0x6a3a3a, sun: 0xffc890, sunPos: [-6, 7, 5], hemi: 1.0, sunI: 1.6, rim: 0xff6aa0});
  // suelo y cráter
  L.tmesh(scene, new T3.CircleGeometry(60, 48), 0xd89a5a, 0, 0, 0, 0).rotation.x = -Math.PI / 2;
  L.tmesh(scene, new T3.CircleGeometry(3.4, 40), 0xa8683a, 0, 0.01, 0, 0).rotation.x = -Math.PI / 2;
  const rim = L.tmesh(scene, new T3.TorusGeometry(3.5, 0.45, 10, 40), 0xc0804a, 0, 0.05, 0, 0.04); rim.rotation.x = -Math.PI / 2; rim.scale.z = 0.5;
  // mesetas al fondo
  for (let i = 0; i < 9; i++) { const a = -2.3 + i * 0.55, r = 22 + L.rnd() * 8, h = 3 + L.rnd() * 5;
    L.tmesh(scene, new T3.CylinderGeometry(2 + L.rnd() * 2, 3 + L.rnd() * 2, h, 7), 0xb86a4a, Math.sin(a) * r, h / 2, -Math.cos(a) * r, 0.1); }
  // rocas que levitan con el aura
  const rocks = [];
  for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2, r = 2.3 + L.rnd() * 1.4;
    const k = L.tmesh(scene, new T3.DodecahedronGeometry(0.12 + L.rnd() * 0.18, 0), 0x9a5a3a, Math.cos(a) * r, 0.1, Math.sin(a) * r, 0.03); k.userData.p = L.rnd() * 6; k.userData.base = [Math.cos(a) * r, Math.sin(a) * r]; rocks.push(k); }
  // chico chibi
  const c = L.chibi(scene, {hairStyle: 'spiky', hair: 0x1a1830, top: 0xff7a1a, bottom: 0x2a3a7a, eyes: 0x2a2a6a, scale: 1.25});
  c.g.position.set(0, 0, 0);
  const hairMats = []; c.head.traverse(o => { if (o.isMesh && o.material.isMeshToonMaterial && o.material.color.getHex() === 0x1a1830) hairMats.push(o.material); });
  const uniq = [...new Set(hairMats)];
  // aura: conos aditivos + anillos
  const auraM = new T3.MeshBasicMaterial({color: 0xffb030, transparent: true, opacity: 0.1, blending: T3.AdditiveBlending, depthWrite: false, side: T3.DoubleSide});
  const aura = new T3.Group(); scene.add(aura);
  for (let k = 0; k < 2; k++) { const m = new T3.Mesh(new T3.ConeGeometry(1.0 + k * 0.25, 3.0 + k * 0.5, 24, 1, true), auraM.clone()); m.position.y = 1.4 + k * 0.2; aura.add(m); }
  const rings = []; for (let k = 0; k < 3; k++) { const r = new T3.Mesh(new T3.TorusGeometry(0.9, 0.025, 6, 40), auraM.clone()); r.rotation.x = Math.PI / 2; aura.add(r); rings.push(r); }
  const sparks = L.particles(aura, 60, {color: 0xfff0a0, size: 0.06, box: [2.2, 2.8, 2.2], y0: 0});
  // estrellitas de mareo
  const dizzy = new T3.Group(); scene.add(dizzy);
  for (let k = 0; k < 4; k++) { const s = L.sign(dizzy, '★', {w: 0.3, h: 0.3, bg: null, fg: '#ffe040', font: 'bold 220px Arial', tw: 256, th: 256}); s.userData.k = k; }
  // rayos lentos alrededor en la transformación
  const bolts = []; for (let k = 0; k < 4; k++) { const pts = []; for (let j = 0; j < 7; j++) pts.push(new T3.Vector3((L.rnd() - 0.5) * 0.4, j * 0.4, (L.rnd() - 0.5) * 0.4));
    const l = new T3.Line(new T3.BufferGeometry().setFromPoints(pts), new T3.LineBasicMaterial({color: 0xbfe8ff, transparent: true})); const a = k / 4 * Math.PI * 2; l.position.set(Math.cos(a) * 1.1, 0.1, Math.sin(a) * 1.1); scene.add(l); bolts.push(l); }

  const t1 = S[1].s0, t2 = S[2].s0, t3 = S[3].s0, tTrans = S[2].line + 0.6 * S[2].ldur;
  function update(t) {
    let pw = 0;   // potencia del aura 0..1.4
    if (t < t1) { pw = 0.6 + 0.4 * L.clamp(t / 1.0); L.cpose(c, 'cheer', t, L.clamp(t / 0.3), 'idle'); L.cface(c, 'open'); c.root.rotation.z = 0; }
    else if (t < t2) { pw = Math.max(0, 1 - (t - t1) / 0.6); L.cpose(c, 'shrug', t, L.clamp((t - t1) / 0.4), 'cheer'); L.cface(c, 'frown'); c.root.rotation.z = 0.12 * L.smooth((t - t1) / 0.6); }
    else if (t < tTrans) { pw = 0.2 * L.clamp((t - t2) / 1.0); L.cpose(c, 'point', t, L.clamp((t - t2) / 0.5), 'shrug'); L.cface(c, 'smile'); c.root.rotation.z = 0.12 * (1 - L.smooth((t - t2) / 0.6)); }
    else { pw = 1.4; L.cpose(c, 'cheer', t, L.clamp((t - tTrans) / 0.3), 'point'); L.cface(c, 'open'); c.root.rotation.z = 0; }
    aura.visible = pw > 0.02; aura.children.forEach((m, k) => { if (m.material) m.material.opacity = (k < 2 ? 0.09 : 0.5) * Math.min(1, pw); });
    aura.scale.set(0.9 + pw * 0.3, 0.9 + pw * 0.25 + 0.04 * Math.sin(t * 7), 0.9 + pw * 0.3); aura.rotation.y = t * 1.5;
    rings.forEach((r, k) => { const u = (t * 0.6 + k / 3) % 1; r.position.y = u * 2.6; r.scale.setScalar(0.8 + u * 0.6); r.material.opacity = 0.6 * (1 - u) * Math.min(1, pw); });
    sparks.userData.update(t, 1.2); sparks.visible = pw > 0.3;
    // pelo dorado y más largo tras la transformación
    const gold = L.smooth((t - tTrans) / 0.5);
    uniq.forEach(m => m.color.setRGB(L.lerp(0.10, 1.0, gold), L.lerp(0.094, 0.82, gold), L.lerp(0.19, 0.2, gold)));
    for (let i = 0; i < 9; i++) { const sp = c.parts['spike' + i]; if (sp) sp.scale.set(1, 1 + gold * 0.8, 1); }
    // rocas
    rocks.forEach(k => { const lev = Math.min(1, pw); k.position.y = 0.12 + lev * (0.3 + 0.6 * ((k.userData.p * 7) % 1)) + 0.1 * Math.sin(t * 2 + k.userData.p); k.rotation.set(t * 0.7 + k.userData.p, t * 0.5, 0); });
    // mareo
    dizzy.visible = t > t1 + 0.3 && t < t2 + 0.6; dizzy.children.forEach(s => { const a = t * 3 + s.userData.k * Math.PI / 2; s.position.set(Math.cos(a) * 0.45, 1.85, Math.sin(a) * 0.45); });
    bolts.forEach((b, k) => { b.visible = t > tTrans; b.material.opacity = 0.5 + 0.4 * Math.sin(t * 3 + k * 1.7); b.rotation.y = t * 0.4 + k; });
  }
  const keys = [
    [0.0, [0.0, 1.5, 3.0], [0, 1.4, 0]],
    [0.7, [1.2, 1.2, 5.2], [0, 1.6, 0]],
    [t1 - 0.05, [1.6, 1.3, 5.6], [0, 1.6, 0]],
    [t1 + 0.4, [-2.2, 2.6, 3.4], [0, 0.9, 0]],
    [t2 - 0.05, [-2.4, 2.8, 3.6], [0, 0.9, 0]],
    [t2 + 0.5, [0.3, 1.3, 3.3], [0, 1.3, 0]],
    [tTrans, [0.2, 1.2, 3.6], [0, 1.4, 0]],
    [tTrans + 0.5, [0.0, 0.6, 5.0], [0, 1.9, 0]],
    [t3 + 0.3, [2.5, 1.5, 5.0], [0, 1.4, 0]],
  ];
  const orbit = (dt, k) => { const a = Math.atan2(k[1][2], k[1][0]) + dt * 0.15, r = Math.hypot(k[1][0], k[1][2]); return [[Math.cos(a) * r, k[1][1], Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit, shake: t => (t < 0.5 ? 0.05 * (1 - t / 0.5) : 0) + ((t > tTrans && t < tTrans + 0.6) ? 0.04 * (1 - (t - tTrans) / 0.6) : 0)};
});
