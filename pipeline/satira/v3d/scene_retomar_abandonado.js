// Desván con haz de luz (estilo retro VHS, lote 2027-01-01o): la cinta del anime ABANDONADO llena de polvo y telarañas en una estantería;
// la chica la mira, se encoge de hombros (un año), la coge y sopla el polvo (nube de partículas); guirnalda "2027" que se enciende.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = new T3.Color(0x1a1420);
  L.toonLights(scene, {sky: 0xd0b8a0, ground: 0x2a1a20, sun: 0xffd8a0, sunPos: [3, 7, 2], hemi: 0.75, sunI: 1.5, rim: 0x8a7aff});
  const wood = L.tex(256, 256, (g, w, h) => { g.fillStyle = '#8a6040'; g.fillRect(0, 0, w, h); for (let x = 0; x < w; x += 42) { g.fillStyle = '#6a4630'; g.fillRect(x, 0, 3, h); } for (let i = 0; i < 40; i++) { g.fillStyle = 'rgba(60,30,10,0.15)'; g.fillRect((i * 53) % w, (i * 97) % h, 30, 2); } });
  wood.wrapS = wood.wrapT = T3.RepeatWrapping; wood.repeat.set(3, 3);
  const floor = new T3.Mesh(new T3.PlaneGeometry(8, 8), L.toon(0xffffff, {map: wood})); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
  L.tmesh(scene, new T3.BoxGeometry(8, 4, 0.2), 0x7a5a44, 0, 2, -2.2, 0);
  // tejado inclinado con vigas
  for (const s of [-1, 1]) { const r = L.tmesh(scene, new T3.BoxGeometry(0.2, 5.5, 6), 0x5a3e2c, s * 2.2, 2.8, 0, 0); r.rotation.z = s * 0.75; }
  for (let i = 0; i < 4; i++) { const b = L.tmesh(scene, new T3.BoxGeometry(5, 0.18, 0.18), 0x4a3222, 0, 3.4, -1.8 + i * 1.2, 0.02); }
  // ventanuco redondo + haz de luz
  const wn = new T3.Mesh(new T3.CircleGeometry(0.45, 24), new T3.MeshBasicMaterial({color: 0xffe8b0})); wn.position.set(1.3, 2.9, -2.08); scene.add(wn);
  const beam = new T3.Mesh(new T3.CylinderGeometry(0.4, 1.0, 4.2, 20, 1, true), new T3.MeshBasicMaterial({color: 0xffe0a0, transparent: true, opacity: 0.09, depthWrite: false, blending: T3.AdditiveBlending, side: T3.DoubleSide}));
  beam.position.set(0.5, 1.6, -0.6); beam.rotation.set(0.75, 0, 0.35); scene.add(beam);
  // estantería con cajas y cintas
  const sh = new T3.Group(); sh.position.set(-0.9, 0, -1.8); scene.add(sh);
  for (const y of [0.6, 1.3, 2.0]) L.tmesh(sh, new T3.BoxGeometry(2.2, 0.06, 0.5), 0x6a4630, 0, y, 0, 0.02);
  for (const x of [-1.1, 1.1]) L.tmesh(sh, new T3.BoxGeometry(0.06, 2.3, 0.5), 0x5a3a26, x, 1.15, 0, 0.02);
  [[-0.6, 0.85, 0xb08a5a], [0.5, 0.85, 0xa07a4a], [-0.5, 2.22, 0xc09a6a], [0.6, 1.5, 0x9a7a5a]].forEach(([x, y, col]) => L.tmesh(sh, new T3.BoxGeometry(0.55, 0.45, 0.4), col, x, y, 0, 0.02));
  const tapeT = (txt, col) => L.tex(512, 116, (g, w, h) => { g.fillStyle = '#18181c'; g.fillRect(0, 0, w, h); g.fillStyle = col; g.fillRect(10, 14, w - 20, h - 28); g.fillStyle = '#1a1030'; g.font = 'bold 40px Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, w / 2, h / 2 + 2); });
  for (let i = 0; i < 4; i++) { const m = new T3.Mesh(new T3.BoxGeometry(0.14, 0.34, 0.32), L.toon([0x2a2a30, 0x3a2a3a, 0x2a3040, 0x30302a][i])); m.position.set(-0.95 + i * 0.16, 1.5, 0); sh.add(m); }
  // LA cinta: abandonada, con polvo y telaraña
  const tape = new T3.Group(); scene.add(tape);
  const mats = [0, 0, 0, 0, new T3.MeshBasicMaterial({map: tapeT('ABANDONADO · CAP. 3', '#e8c070')}), 0].map(m => m || L.toon(0x202024));
  const tm = new T3.Mesh(new T3.BoxGeometry(0.62, 0.14, 0.36), mats); tm.castShadow = true; tape.add(tm);
  const dustCoat = new T3.Mesh(new T3.BoxGeometry(0.63, 0.02, 0.37), new T3.MeshBasicMaterial({color: 0xcfc6b8, transparent: true, opacity: 0.85})); dustCoat.position.y = 0.08; tape.add(dustCoat);
  const webT = L.tex(256, 256, (g, w, h) => { g.strokeStyle = 'rgba(240,240,240,0.9)'; g.lineWidth = 2; for (let a = 0; a <= 90; a += 15) { const r = a * Math.PI / 180; g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.cos(r) * 256, Math.sin(r) * 256); g.stroke(); } for (let rr = 40; rr < 256; rr += 45) { g.beginPath(); for (let a = 0; a <= 90; a += 15) { const r = a * Math.PI / 180; g.lineTo(Math.cos(r) * rr, Math.sin(r) * rr); } g.stroke(); } });
  const web = new T3.Mesh(new T3.PlaneGeometry(0.55, 0.55), new T3.MeshBasicMaterial({map: webT, transparent: true, depthWrite: false})); web.position.set(-0.25, 0.9, -1.6); scene.add(web);
  const TAPE0 = [0.0, 0.9, -1.75];
  // guirnalda 2027 en la pared
  const bulbs = []; for (let i = 0; i < 14; i++) { const m = new T3.Mesh(new T3.SphereGeometry(0.05, 8, 6), new T3.MeshBasicMaterial({color: 0x554433})); m.position.set(-1.9 + i * 0.29, 2.7 - 0.2 * Math.sin(i / 13 * Math.PI), -2.08); scene.add(m); bulbs.push(m); }
  const y27 = L.sign(scene, '2027', {w: 1.4, h: 0.55, bg: 'rgba(0,0,0,0)', fg: '#ffd24a', font: 'bold 230px Arial', x: 0.2, y: 2.35, z: -2.05});
  // chica chibi
  const c = L.chibi(scene, {hairStyle: 'buns', hair: 0x7a3a2a, top: 0x4aa070, bottom: 0x3a3a5a, eyes: 0x3a6a4a, girl: true});
  c.g.position.set(0.9, 0, 0.2);
  const dust = L.particles(scene, 50, {color: 0xffe8c0, size: 0.025, box: [3, 3, 3], y0: 0.2});
  // nube de polvo al soplar
  const N = 120, pos = new Float32Array(N * 3), dirs = []; for (let i = 0; i < N; i++) dirs.push([L.rnd() - 0.2, L.rnd() * 0.6, L.rnd() - 0.5, 0.5 + L.rnd()]);
  const pg = new T3.BufferGeometry(); pg.setAttribute('position', new T3.BufferAttribute(pos, 3));
  const puffM = new T3.PointsMaterial({color: 0xe0d6c4, size: 0.07, transparent: true, opacity: 0.9, depthWrite: false}); const puff = new T3.Points(pg, puffM); scene.add(puff);
  const t1 = S[1].s0, t2 = S[2].s0, t3 = S[3].s0, l2 = S[2].line, d2 = S[2].ldur;
  const tGrab = l2 + 0.15 * d2, tBlow = l2 + 0.55 * d2;
  function update(t) {
    dust.userData.update(t, 0.04);
    // cinta: en la estantería → en las manos de la chica → levantada
    if (t < tGrab) { tape.position.set(...TAPE0); tape.rotation.set(0, 0.2, 0); }
    else { const k = L.smooth((t - tGrab) / 0.5); const hand = [c.g.position.x, 0.55, c.g.position.z + 0.3]; tape.position.set(L.lerp(TAPE0[0], hand[0], k), L.lerp(TAPE0[1], hand[1], k) + (t > tBlow + 0.6 ? 1.3 * L.smooth((t - tBlow - 0.6) / 0.4) : 0), L.lerp(TAPE0[2], hand[2], k)); tape.rotation.set(L.lerp(0, 1.2, k), L.lerp(0.2, 0, k), 0); }
    dustCoat.material.opacity = t < tBlow ? 0.85 : 0.85 * (1 - L.clamp((t - tBlow) / 0.4));
    web.visible = t < tGrab + 0.2;
    const u = t - tBlow; puff.visible = u > 0 && u < 2; if (puff.visible) { const k = L.easeOut(u / 1.2); for (let i = 0; i < N; i++) { const d = dirs[i]; pos[i * 3] = tape.position.x + d[0] * 1.4 * k * d[3]; pos[i * 3 + 1] = tape.position.y + 0.1 + d[1] * 0.8 * k; pos[i * 3 + 2] = tape.position.z + d[2] * 1.2 * k; } pg.attributes.position.needsUpdate = true; puffM.opacity = 0.9 * (1 - L.clamp((u - 0.8) / 1.0)); }
    const lit = t > tBlow + 0.3; bulbs.forEach((b, i) => b.material.color.setHex(lit ? [0xffd24a, 0xff6a8a, 0x6ad0ff][(i + Math.floor(t * 3)) % 3] : 0x554433));
    y27.visible = lit; y27.scale.setScalar(lit ? L.easeOut((t - tBlow - 0.3) / 0.3) * (1 + 0.04 * Math.sin(t * 5)) : 0.01);
    if (t < t1) { L.cpose(c, 'point', t, L.clamp(t / 0.3), 'idle'); L.cface(c, 'open'); c.g.rotation.y = -0.7; }
    else if (t < t2) { L.cpose(c, 'shrug', t, L.clamp((t - t1) / 0.3), 'point'); L.cface(c, 'frown'); c.g.rotation.y = 0.0; }
    else if (t < tBlow) { L.cpose(c, 'present', t, L.clamp((t - t2) / 0.3), 'shrug'); L.cface(c, 'open'); c.g.rotation.y = -0.2; }
    else if (t < tBlow + 0.6) { L.cpose(c, 'present', t, 1, 'present'); L.cface(c, 'open'); }
    else { L.cpose(c, 'cheer', t, L.clamp((t - tBlow - 0.6) / 0.2), 'present'); L.cface(c, 'happy'); c.g.position.y = 0.04 * Math.abs(Math.sin(t * 6)); }
  }
  const E = S[S.length - 1].s0 + 4;
  const keys = [
    [0.0, [2.0, 1.0, 3.2], [0.1, 1.1, -1.6]], [t1 - 0.05, [1.5, 1.1, 2.4], [0.2, 1.0, -1.6], 'cut'],   // la chica mira la estantería
    [t1, [0.3, 1.2, 0.35], [0.0, 0.92, -1.75]], [t2 - 0.05, [0.2, 1.12, 0.0], [0.0, 0.92, -1.75], 'cut'],   // primer plano de la cinta con polvo
    [t2, [0.4, 1.4, 3.2], [0.6, 1.3, -0.6]], [t3 - 0.05, [0.9, 1.3, 2.8], [0.8, 1.2, 0.0], 'cut'],                 // coger y soplar
    [t3, [-0.2, 1.5, 3.4], [0.6, 1.4, -0.4]], [E, [0.5, 1.6, 3.9], [0.6, 1.4, -0.4]],
  ];
  return {update, keys, shake: t => (t < 0.35 ? 0.03 * (1 - t / 0.35) : 0)};
});
