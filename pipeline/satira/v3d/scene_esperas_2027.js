// Azotea de noche sobre la ciudad: cartel de neón "2027", chica con telescopio buscando los estrenos del año;
// tarjetas (TEMPORADA 2 / SECUELA / ¿?) que orbitan, cuenta atrás 3-2-1 con números 3D en los pulsos y fuegos artificiales.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = L.grad([[0, '#0a0a2a'], [0.6, '#2a1a5a'], [1, '#6a3a8a']]);
  L.toonLights(scene, {sky: 0x8a9aff, ground: 0x2a2040, sun: 0xc0c8ff, sunPos: [-3, 8, 5], hemi: 0.9, sunI: 1.0, rim: 0xff6ad0});
  // azotea
  L.tmesh(scene, new T3.BoxGeometry(6, 0.3, 5), 0x5a5a7a, 0, -0.15, 0, 0);
  for (const [x, z, w, d] of [[0, -2.45, 6, 0.1], [-2.95, 0, 0.1, 5], [2.95, 0, 0.1, 5]]) L.tmesh(scene, new T3.BoxGeometry(w, 0.45, d), 0x7a7a9a, x, 0.22, z, 0.02);
  // depósito de agua y antena
  L.tmesh(scene, new T3.CylinderGeometry(0.45, 0.45, 0.9, 16), 0x8a6a5a, -2.2, 0.75, -1.6, 0.03);
  L.tmesh(scene, new T3.ConeGeometry(0.5, 0.3, 16), 0x6a4a4a, -2.2, 1.35, -1.6, 0.03);
  // ciudad: edificios con ventanas
  const winT = L.tex(128, 256, (g, w, h) => { g.fillStyle = '#2a2a4a'; g.fillRect(0, 0, w, h); for (let y = 8; y < h; y += 24) for (let x = 8; x < w; x += 24) { g.fillStyle = ((x * 7 + y * 3) % 5 < 2) ? '#ffd878' : '#3a3a6a'; g.fillRect(x, y, 12, 14); } });
  for (let i = 0; i < 26; i++) { const a = -1.3 + i * 0.1, r = 9 + (i % 4) * 2, h = 2 + ((i * 37) % 7);
    const b = new T3.Mesh(new T3.BoxGeometry(1.4, h, 1.4), new T3.MeshBasicMaterial({map: winT})); b.position.set(Math.sin(a) * r, h / 2 - 3, -Math.cos(a) * r); b.lookAt(0, h / 2 - 3, 0); scene.add(b); }
  // cartel de neón 2027
  const neon = L.sign(scene, '2027', {w: 2.6, h: 1.0, bg: 'rgba(0,0,0,0)', fg: '#ff6ad0', font: 'bold 230px Arial', tw: 768, th: 300, x: 0.6, y: 3.3, z: -2.4});
  const neonL = new T3.PointLight(0xff6ad0, 6, 6); neonL.position.set(0.6, 3.2, -1.8); scene.add(neonL);
  L.tmesh(scene, new T3.BoxGeometry(0.06, 2.0, 0.06), 0x4a4a5a, -0.5, 2.0, -2.45, 0.02); L.tmesh(scene, new T3.BoxGeometry(0.06, 2.0, 0.06), 0x4a4a5a, 1.7, 2.0, -2.45, 0.02);
  // guirnalda de luces
  const bulbs = []; for (let i = 0; i < 16; i++) { const x = -2.8 + i * 0.37, m = new T3.Mesh(new T3.SphereGeometry(0.05, 8, 6), new T3.MeshBasicMaterial({color: [0xffd24a, 0xff6a8a, 0x6ad0ff][i % 3]})); m.position.set(x, 1.6 - 0.25 * Math.sin((i / 15) * Math.PI), -2.3); scene.add(m); bulbs.push(m); }
  // telescopio
  const tel = new T3.Group(); tel.position.set(0.75, 0, 0.6); scene.add(tel);
  for (let k = 0; k < 3; k++) { const leg = L.tmesh(tel, new T3.CylinderGeometry(0.02, 0.02, 0.9, 6), 0x3a3a4a, Math.cos(k * 2.1) * 0.15, 0.42, Math.sin(k * 2.1) * 0.15, 0.015); leg.rotation.set(Math.sin(k * 2.1) * 0.3, 0, -Math.cos(k * 2.1) * 0.3); }
  const tube = L.tmesh(tel, new T3.CylinderGeometry(0.07, 0.1, 0.75, 14), 0xffffff, 0, 0.95, 0, 0.02); tube.rotation.set(-0.9, 0, 0.3);
  // chica con bufanda
  const c = L.chibi(scene, {hairStyle: 'long', hair: 0xf0c040, top: 0x3a6ad0, bottom: 0x2a2a4a, eyes: 0x2a4a8a, girl: true, scale: 1.0});
  c.g.position.set(0, 0, 0.9);
  L.tmesh(c.body, new T3.TorusGeometry(0.17, 0.05, 8, 20), 0xe23b4e, 0, 0.17, 0, 0.02).rotation.x = Math.PI / 2;
  // tarjetas que orbitan
  const cards = [['TEMPORADA 2', '#ffd24a'], ['SECUELA', '#7be08a'], ['¿?', '#ff7aa0']].map(([t, bg], i) => { const g = L.sign(scene, t, {w: 1.1, h: 0.45, bg, font: 'bold 110px Arial', tw: 768, th: 300}); g.userData.i = i; return g; });
  // números de la cuenta atrás
  const nums = ['3', '2', '1'].map(n => L.sign(scene, n, {w: 1.4, h: 1.4, bg: 'rgba(0,0,0,0)', fg: '#ffe14d', font: 'bold 260px Arial', tw: 300, th: 300}));
  const fw = [[-1.5, 4.2, -3.5, 0xff6a8a], [1.8, 4.6, -3.8, 0x6ad0ff], [0.2, 5.2, -4.2, 0xffe14d], [-2.4, 3.6, -3.0, 0x7be08a], [2.6, 3.9, -3.2, 0xb07bff]];
  const l2 = S[2].line, d2 = S[2].ldur, t1 = S[1].s0, t2 = S[2].s0, t3 = S[3].s0, B = L.bt();
  const tn = [l2 + 0.42 * d2, l2 + 0.62 * d2, l2 + 0.82 * d2].map(L.snap), tBoom = L.snap(l2 + d2 + 0.05);
  const fws = fw.map(([x, y, z, col], i) => L.firework(scene, x, y, z, col, i === 0 ? -0.3 : tBoom + i * B, 110, 1.4 + 0.3 * (i % 2)));
  const fw0 = [L.firework(scene, -1.8, 4.4, -3.6, 0xffe14d, -0.6, 90, 1.5), L.firework(scene, 2.0, 4.0, -3.4, 0x6ad0ff, -0.1, 90, 1.3)];
  function update(t) {
    fws.forEach(f => f.userData.update(t)); fw0.forEach(f => f.userData.update(t));
    neonL.intensity = 4 + 6 * L.pulse(t, 1, 0.15); neon.scale.setScalar(1 + 0.05 * L.pulse(t, 1, 0.12) + (t > tBoom ? 0.15 * L.pulse(t, 1, 0.2) : 0));
    bulbs.forEach((b, i) => { b.visible = ((Math.floor(t / B) + i) % 2) === 0; });
    if (t < t1) { L.cpose(c, 'point', t, L.clamp(t / 0.2), 'idle'); L.cface(c, 'open'); c.g.rotation.y = 0.5; c.g.position.y = 0; }
    else if (t < t2) { L.cpose(c, 'think', t, L.clamp((t - t1) / 0.3), 'point'); L.cface(c, 'smile'); c.g.rotation.y = -0.2; }
    else if (t < tBoom) { L.cpose(c, 'present', t, L.clamp((t - t2) / 0.3), 'think'); L.cface(c, 'open'); c.g.rotation.y = 0.0; }
    else { L.cpose(c, 'cheer', t, L.clamp((t - tBoom) / 0.15), 'present'); L.cface(c, 'happy'); c.g.position.y = L.hop(t, 0.16, 1); c.g.rotation.y = 0.2 * Math.sin(t * 2); }
    cards.forEach(g => { const i = g.userData.i, u = t - t1 - 0.1 - i * B * 2; g.visible = u > 0 && t < t2 + 0.2;
      const a = i * 2.1 + t * 0.9; g.position.set(Math.cos(a) * 1.2, 1.9 + 0.3 * i, 0.9 + Math.sin(a) * 0.6); g.lookAt(L.cam.position); g.scale.setScalar(L.easeOut(u / 0.3) * (1 + 0.1 * L.pulse(t, 1, 0.1))); });
    nums.forEach((n, i) => { const u = t - tn[i], next = i < 2 ? tn[i + 1] : tBoom; n.visible = u > 0 && t < next; n.position.set(0, 2.25, 0.9); n.lookAt(L.cam.position); n.scale.setScalar(1.4 - 0.4 * L.easeOut(u / 0.25)); });
  }
  const sn = L.snap;
  const keys = L.cutKeys([
    [0.0, [0.4, 1.3, 4.6], [0.3, 2.3, -1.5], [0.3, 1.35, 4.2], [0.3, 2.4, -1.5]],          // contrapicado: chica + neón 2027 + fuegos
    [sn(1.6), [1.7, 1.5, 3.0], [0.0, 1.25, 0.9], [1.5, 1.45, 2.7], [0.0, 1.25, 0.9]],       // cara señalando
    [sn(t1), [1.8, 2.3, 3.6], [0.0, 1.8, 0.6], [1.5, 2.2, 3.3], [0.0, 1.8, 0.6]],           // tarjetas que orbitan
    [sn(t1 + 2.0), [-2.0, 1.1, 3.9], [0.0, 1.9, 0.6], [-1.8, 1.15, 3.6], [0.0, 1.95, 0.6]],     // cenital
    [sn(t2), [0.0, 1.6, 4.0], [0.0, 1.8, 0.8], [0.0, 1.6, 3.6], [0.0, 1.85, 0.8]],          // cuenta atrás (números delante de ella)
    [tBoom, [0.8, 1.0, 5.0], [0.0, 3.0, -2.0], [0.6, 1.1, 4.4], [0.0, 3.2, -2.0]],          // ¡fuegos!
    [sn(t3 + 1.5), [-0.8, 1.6, 4.4], [0.0, 2.0, -0.8]],
  ], S[S.length - 1].s0 + 4);
  return {update, keys, shake: t => (t < 0.35 ? 0.03 * (1 - t / 0.35) : (t > tBoom && t < tBoom + 0.3 ? 0.04 : 0))};
});
