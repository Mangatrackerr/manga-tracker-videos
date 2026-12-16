// Máquina de cápsulas en una sala recreativa de neón: elegir anime al azar es una lotería.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = L.grad([[0, '#140a2a'], [0.6, '#2a1050'], [1, '#3a1a5a']]);
  scene.fog = new T3.Fog(0x1a0c34, 8, 30);
  scene.add(new T3.HemisphereLight(0x9a80ff, 0x201030, 0.7));
  const key = new T3.SpotLight(0xfff0e0, 60, 20, 0.6, 0.5); key.position.set(2.5, 6, 4); key.castShadow = true; key.shadow.mapSize.set(1024, 1024); scene.add(key); key.target.position.set(0, 1.2, 0); scene.add(key.target);
  const pinkL = new T3.PointLight(0xff4fc8, 8, 12); pinkL.position.set(-3, 2.5, 1); scene.add(pinkL);
  const cyanL = new T3.PointLight(0x40d8ff, 8, 12); cyanL.position.set(3, 2.5, -1); scene.add(cyanL);
  // suelo de baldosas oscuras brillantes
  const fl = L.tex(512, 512, (g, w, h) => { g.fillStyle = '#1c1430'; g.fillRect(0, 0, w, h); g.strokeStyle = '#2e2450'; g.lineWidth = 6; for (let i = 0; i <= w; i += 128) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, h); g.stroke(); g.beginPath(); g.moveTo(0, i); g.lineTo(w, i); g.stroke(); } });
  fl.wrapS = fl.wrapT = T3.RepeatWrapping; fl.repeat.set(10, 10);
  const floor = L.mesh(scene, new T3.PlaneGeometry(40, 40), L.mat(0xffffff, {map: fl, roughness: 0.25, metalness: 0.3})); floor.rotation.x = -Math.PI / 2;
  // paredes con tiras de neón
  const wallM = L.mat(0x241a40, {roughness: 0.9});
  const back = L.mesh(scene, new T3.PlaneGeometry(40, 12), wallM, 0, 6, -6);
  const neon = [];
  for (let i = 0; i < 4; i++) { const c = [0xff4fc8, 0x40d8ff, 0xffd24a, 0x8a5cff][i]; const n = L.mesh(scene, new T3.BoxGeometry(14, 0.08, 0.08), new T3.MeshBasicMaterial({color: c}), 0, 1.2 + i * 1.1, -5.9, false); neon.push(n); }
  // otras máquinas al fondo (recreativas genéricas)
  for (let i = 0; i < 6; i++) {
    const x = -6 + i * 2.4; if (Math.abs(x) < 1.5) continue; const g = new T3.Group(); g.position.set(x, 0, -4.2);
    L.mesh(g, new T3.BoxGeometry(1.1, 2.2, 0.9), L.mat([0x3a2a7a, 0x7a2a5a, 0x2a5a7a][i % 3]), 0, 1.1, 0);
    L.mesh(g, new T3.PlaneGeometry(0.8, 0.6), new T3.MeshBasicMaterial({color: [0x40d8ff, 0xff4fc8, 0xffd24a][i % 3]}), 0, 1.5, 0.46, false);
    scene.add(g);
  }
  // máquina de cápsulas
  const M = new T3.Group(); scene.add(M);
  L.mesh(M, new T3.BoxGeometry(1.3, 1.3, 1.3), L.mat(0xe23b4e, {roughness: 0.35, metalness: 0.1}), 0, 0.65, 0);
  L.mesh(M, new T3.CylinderGeometry(0.78, 0.82, 0.18, 40), L.mat(0xd8d8e0, {metalness: 0.6, roughness: 0.3}), 0, 1.39, 0);
  L.mesh(M, new T3.SphereGeometry(0.78, 40, 30), new T3.MeshStandardMaterial({color: 0xcfe8ff, transparent: true, opacity: 0.22, roughness: 0.05, metalness: 0.2}), 0, 2.0, 0, false);
  L.mesh(M, new T3.CylinderGeometry(0.2, 0.2, 0.18, 24), L.mat(0xd8d8e0, {metalness: 0.6, roughness: 0.3}), 0, 2.8, 0);
  const knob = new T3.Group(); knob.position.set(0, 0.85, 0.66); M.add(knob);
  L.mesh(knob, new T3.CylinderGeometry(0.2, 0.2, 0.08, 24), L.mat(0xf2f2f2, {metalness: 0.5, roughness: 0.3}), 0, 0, 0).rotation.x = Math.PI / 2;
  L.mesh(knob, new T3.BoxGeometry(0.34, 0.07, 0.07), L.mat(0xffd24a), 0, 0, 0.06);
  L.mesh(M, new T3.BoxGeometry(0.42, 0.32, 0.12), L.mat(0x111118), 0, 0.3, 0.62);   // boca de salida
  const sign = L.mesh(M, new T3.PlaneGeometry(1.0, 0.3), new T3.MeshBasicMaterial({map: L.label('?', {w: 256, h: 80, bg: '#ffd24a', fg: '#2a1a40', font: 'bold 70px Arial'})}), 0, 1.15, 0.66, false);
  // cápsulas
  const PAL = [0xff4f6a, 0x4fa8ff, 0xffd24a, 0x5fe08a, 0xb57cff, 0xff9a3d];
  function capsule(col, r = 0.13) {
    const g = new T3.Group(); const top = new T3.Group(); g.add(top);
    L.mesh(top, new T3.SphereGeometry(r, 20, 12, 0, Math.PI * 2, 0, Math.PI / 2), L.mat(col, {roughness: 0.25}), 0, 0, 0);
    L.mesh(g, new T3.SphereGeometry(r, 20, 12, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), L.mat(0xf6f6f6, {roughness: 0.25}), 0, 0, 0);
    g.userData.top = top; return g;
  }
  const inside = [];
  for (let i = 0; i < 34; i++) { const c = capsule(PAL[i % PAL.length], 0.12); const a = L.rnd() * 6.28, r = L.rnd() * 0.5, y = 1.55 + L.rnd() * 0.75; c.userData.p = [Math.cos(a) * r, y, Math.sin(a) * r]; c.userData.ph = L.rnd() * 6.28; c.rotation.set(L.rnd() * 3, L.rnd() * 3, 0); M.add(c); inside.push(c); }
  // cápsulas que salen: 0 = gancho (vuela hacia la cámara), 1 = 200 episodios, 2 = la que se abandona
  const outC = [capsule(0xffd24a, 0.16), capsule(0x4fa8ff, 0.16), capsule(0x9a9aa6, 0.16)]; outC.forEach(c => scene.add(c));
  const scroll = L.mesh(scene, new T3.PlaneGeometry(0.62, 0.4), new T3.MeshStandardMaterial({map: L.label('200 EP.', {w: 512, h: 330, bg: '#fff6dc', fg: '#d0303a', font: 'bold 150px Arial'}), side: T3.DoubleSide}), 0, 0, 0);
  const card = L.mesh(scene, new T3.PlaneGeometry(0.34, 0.24), new T3.MeshStandardMaterial({map: L.label('CAP. 2', {w: 340, h: 240, bg: '#ffffff', fg: '#333', font: 'bold 90px Arial'}), side: T3.DoubleSide}), 0, 0, 0);
  const bin = new T3.Group(); bin.position.set(1.25, 0, 0.9); scene.add(bin);
  L.mesh(bin, new T3.CylinderGeometry(0.32, 0.26, 0.6, 24, 1, true), L.mat(0x555566, {side: T3.DoubleSide, metalness: 0.4}), 0, 0.3, 0);
  L.mesh(bin, new T3.PlaneGeometry(0.5, 0.16), new T3.MeshBasicMaterial({map: L.label('ABANDONADO', {w: 512, h: 160, bg: '#e23b4e', fg: '#fff', font: 'bold 64px Arial'})}), 0, 0.42, 0.33, false);
  const s1 = S[1], s2 = S[2];
  const tOut1 = s1.line + 0.35 * s1.ldur, tOpen1 = s1.line + 0.6 * s1.ldur - 0.2;
  const tOut2 = s2.line + 0.15 * s2.ldur, tOpen2 = s2.line + 0.45 * s2.ldur;
  function eject(c, t, t0, endX, endZ) {   // sale por la boca y rueda hasta parar
    const u = t - t0; if (u < 0) { c.visible = false; return false; } c.visible = true;
    const k = L.easeOut(u / 0.9); c.position.set(L.lerp(0, endX, k), 0.16 + Math.abs(Math.sin(k * 7)) * 0.18 * (1 - k), L.lerp(0.75, endZ, k)); c.rotation.x = -k * 9; return true;
  }
  function openC(c, t, t0) { const k = L.easeOut((t - t0) / 0.35); c.userData.top.rotation.x = -2.0 * L.clamp(k); c.userData.top.position.set(0, 0.05 * k, -0.12 * k); return k; }
  function update(t) {
    for (const c of inside) { const [x, y, z] = c.userData.p; const j = (t < s2.s0 + 1.5) ? 0.04 : 0.015; c.position.set(x + Math.sin(t * 9 + c.userData.ph) * j, y + Math.abs(Math.sin(t * 7 + c.userData.ph)) * j, z + Math.cos(t * 8 + c.userData.ph) * j); }
    knob.rotation.z = -(t < tOut1 ? 0 : L.easeOut((t - tOut1 + 0.5) / 0.5) * 3.14) - (t < tOut2 ? 0 : L.easeOut((t - tOut2 + 0.5) / 0.5) * 3.14) - L.easeOut((t + 0.2) / 0.4) * 3.14;
    // gancho: cápsula disparada hacia la cámara
    const c0 = outC[0], u0 = t + 0.25; c0.visible = u0 < 1.3; const k0 = L.clamp(u0 / 1.1);
    c0.position.set(0.05 + 0.25 * k0, 0.3 + Math.sin(k0 * Math.PI) * 0.9, 0.75 + k0 * 2.6); c0.rotation.set(t * 8, t * 5, 0);
    eject(outC[1], t, tOut1, -0.25, 1.35);
    if (t > tOpen1) { const k = openC(outC[1], t, tOpen1); scroll.visible = true; const r = L.easeOut((t - tOpen1 - 0.1) / 0.5); scroll.position.set(-0.25, 0.35 + 0.35 * r, 1.4); scroll.scale.set(r + 0.01, r + 0.01, 1); scroll.rotation.y = 0.15 * Math.sin(t * 1.5); } else scroll.visible = false;
    outC[1].visible = outC[1].visible && t < s2.s0 + 0.2; if (t > s2.s0 + 0.2) scroll.visible = false;
    eject(outC[2], t, tOut2, 0.35, 1.25);
    if (t > tOpen2) { openC(outC[2], t, tOpen2); card.visible = true; const u = t - tOpen2; const k = L.clamp(u / 1.2);
      const fall = Math.max(0, u - 0.6); card.position.set(L.lerp(0.35, 1.25, L.smooth(k)), 0.45 + Math.sin(L.clamp(u / 1.2) * Math.PI) * 0.4 - fall * fall * 0.8, L.lerp(1.25, 0.9, L.smooth(k))); card.rotation.set(u * 2, u * 3, 0); if (card.position.y < 0.2) card.visible = false; } else card.visible = false;
    for (let i = 0; i < 4; i++) neon[i].material.color.setHSL(((i * 0.25 + t * 0.03) % 1), 0.9, 0.6);
    pinkL.intensity = 7 + 2 * Math.sin(t * 1.3); cyanL.intensity = 7 + 2 * Math.cos(t * 1.1);
  }
  const keys = [
    [0.0, [0.2, 0.5, 2.0], [0.05, 0.6, 0]],
    [1.0, [1.6, 1.6, 3.2], [0, 1.4, 0]],
    [S[1].s0 - 0.05, [1.9, 2.1, 3.6], [0, 1.5, 0]],
    [S[1].s0 + 0.3, [-0.6, 0.9, 2.6], [-0.15, 0.45, 0.8]],
    [S[2].s0 - 0.05, [-0.8, 1.0, 2.9], [-0.2, 0.5, 0.8]],
    [S[2].s0 + 0.3, [1.6, 1.3, 2.9], [0.7, 0.4, 0.8]],
    [S[3].s0, [1.9, 1.5, 3.2], [0.6, 0.6, 0.6]],
    [S[3].s0 + 0.6, [2.4, 2.4, 3.8], [0, 1.4, 0]],
  ];
  const orbit = (dt, k) => { const a = Math.atan2(k[1][2], k[1][0]) + dt * 0.15, r = Math.hypot(k[1][0], k[1][2]); return [[Math.cos(a) * r, k[1][1], Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit, shake: t => (t > -0.1 && t < 0.4) ? 0.03 * (1 - t / 0.4) : 0};
});
