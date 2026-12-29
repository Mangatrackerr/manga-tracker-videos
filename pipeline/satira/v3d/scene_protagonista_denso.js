// Konbini: ella le da su pan de melón cada día con corazones que le rebotan en la cabeza… y él, con un "?" encima, ni se entera.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = new T3.Color(0xf6f0e6);
  L.toonLights(scene, {sky: 0xffffff, ground: 0x8090a0, sun: 0xffffff, sunPos: [2, 8, 6], hemi: 1.2, sunI: 1.3, rim: 0x7ad0ff});
  // suelo de baldosas
  const tiles = L.tex(256, 256, (g, w, h) => { for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { g.fillStyle = (i + j) % 2 ? '#eef2f6' : '#d8e0ea'; g.fillRect(i * 64, j * 64, 64, 64); } });
  tiles.wrapS = tiles.wrapT = T3.RepeatWrapping; tiles.repeat.set(6, 5);
  const fl = new T3.Mesh(new T3.PlaneGeometry(12, 10), L.toon(0xffffff, {map: tiles})); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; scene.add(fl);
  L.tmesh(scene, new T3.BoxGeometry(12, 5, 0.2), 0xf6f0e6, 0, 2.5, -3, 0); L.tmesh(scene, new T3.BoxGeometry(0.2, 5, 10), 0xeae2d6, 5.0, 2.5, 0, 0); L.tmesh(scene, new T3.BoxGeometry(0.2, 5, 10), 0xeae2d6, -5.0, 2.5, 0, 0);
  // estanterías con cajitas de colores
  const cols = [0xff5a6a, 0x5ab0ff, 0xffd24a, 0x6ad08a, 0xb07aff, 0xff9a3a];
  for (const sx of [-3.1, 3.1]) { const sh = new T3.Group(); sh.position.set(sx, 0, -2.4); scene.add(sh);
    L.tmesh(sh, new T3.BoxGeometry(2.2, 2.2, 0.6), 0xffffff, 0, 1.1, 0, 0.03);
    for (let r = 0; r < 4; r++) for (let k = 0; k < 6; k++) L.tmesh(sh, new T3.BoxGeometry(0.28, 0.32, 0.3), cols[(r * 2 + k) % 6], -0.85 + k * 0.34, 0.35 + r * 0.5, 0.2, 0.015); }
  // nevera con luz
  for (let k = 0; k < 3; k++) { L.tmesh(scene, new T3.BoxGeometry(0.9, 2.3, 0.6), 0xdde6f0, -1.0 + k * 0.95, 1.15, -2.65, 0.03);
    L.mesh(scene, new T3.PlaneGeometry(0.75, 1.9), new T3.MeshBasicMaterial({color: 0xbfe8ff}), -1.0 + k * 0.95, 1.2, -2.34, false); }
  // mostrador + caja registradora
  L.tmesh(scene, new T3.BoxGeometry(3.0, 1.0, 0.8), 0x3a7af0, 0.4, 0.5, -0.6, 0.04);
  L.tmesh(scene, new T3.BoxGeometry(3.1, 0.08, 0.9), 0xffffff, 0.4, 1.04, -0.6, 0.03);
  L.tmesh(scene, new T3.BoxGeometry(0.5, 0.35, 0.4), 0x2a2a3a, -0.8, 1.25, -0.7, 0.03);
  // calendario de pared (las hojas pasan en la escena 1)
  const cal = new T3.Group(); cal.position.set(1.9, 2.6, -2.88); scene.add(cal);
  L.tmesh(cal, new T3.BoxGeometry(0.8, 0.9, 0.04), 0xffffff, 0, 0, 0, 0.02);
  const dayTex = []; for (let d = 1; d <= 30; d++) dayTex.push(L.label(String(d), {w: 256, h: 256, bg: '#ffffff', fg: '#e23b4e', font: 'bold 170px Arial'}));
  const day = new T3.Mesh(new T3.PlaneGeometry(0.7, 0.7), new T3.MeshBasicMaterial({map: dayTex[0]})); day.position.set(0, -0.05, 0.03); cal.add(day);
  // personajes: él (dependiente, detrás del mostrador) y ella (clienta)
  const him = L.chibi(scene, {hairStyle: 'spiky', hair: 0x2a2030, top: 0xffffff, bottom: 0x2a3050, eyes: 0x3a3030, acc: 'apron', scale: 1.15}); him.g.position.set(0.3, 0.35, -1.25); him.g.rotation.y = 0.9;
  const her = L.chibi(scene, {hairStyle: 'bob', hair: 0xe0a040, top: 0xff8ab0, bottom: 0x5a3a7a, eyes: 0x3a7a5a, girl: true, scale: 1.05}); her.g.position.set(0.3, 0, 0.55); her.g.rotation.y = Math.PI - 0.9;
  const bread = L.tmesh(her.arms[1], new T3.SphereGeometry(0.11, 16, 10), 0xffd060, 0, -0.32, 0.05, 0.02); bread.scale.set(1, 0.6, 1);
  // "?" encima de él y corazones que le rebotan
  const qm = L.sign(scene, '?', {w: 0.6, h: 0.6, bg: null, fg: '#ffffff', font: 'bold 230px Arial', tw: 256, th: 256}); qm.position.set(0.3, 2.35, -1.25);
  const hearts = []; const hTex = L.label('♥', {w: 256, h: 256, bg: null, fg: '#ff4a7a', font: 'bold 230px Arial'});
  for (let k = 0; k < 7; k++) { const s = L.sprite(scene, hTex, 0.35, 0.35, 0, 0, 0); s.userData.d = k * 0.45; hearts.push(s); }
  const steam = L.particles(scene, 20, {color: 0xff8aa0, size: 0.06, box: [0.5, 0.6, 0.3], y0: 1.5});
  const t1 = S[1].s0, t2 = S[2].s0, t3 = S[3].s0;
  function update(t) {
    // él: siempre sonriente y despistado (mira a todas partes)
    L.cpose(him, t > S[2].line + 0.5 * S[2].ldur && t < t3 ? 'think' : 'idle', t, 1, 'idle'); L.cface(him, t > S[2].line + 0.5 * S[2].ldur && t < t3 ? 'open' : 'smile');
    him.head.rotation.y = 0.25 * Math.sin(t * 1.3);
    // ella: le da el pan (pose point) y se pone roja
    const blush = t > t2;
    L.cpose(her, 'point', t, 1, 'idle'); L.cface(her, blush ? 'blush' : 'happy');
    her.g.position.y = t > t1 && t < t2 ? Math.abs(Math.sin((t - t1) * 5)) * 0.08 : 0;   // da saltitos (vuelve cada día)
    steam.visible = blush; steam.userData.update(t, 0.8); steam.position.set(0.3, 0, 0.55);
    // corazones: salen de ella hacia él, rebotan en su cabeza y caen
    hearts.forEach(h => { const per = 3.2, u = ((t - h.userData.d) % per + per) % per / per; h.visible = t > h.userData.d * 0.3;
      const a = [0.3, 1.5, 0.55], b = [0.3, 2.0, -1.25]; let x, y, z;
      if (u < 0.4) { const k = u / 0.4; x = L.lerp(a[0], b[0], k) + Math.sin(k * 6 + h.userData.d) * 0.2; y = L.lerp(a[1], b[1], k) + Math.sin(k * Math.PI) * 0.4; z = L.lerp(a[2], b[2], k); }
      else { const k = (u - 0.4) / 0.6; x = b[0] + (h.userData.d % 0.9 - 0.45) * k * 2.5; y = b[1] + Math.sin(k * Math.PI) * 0.5 - k * k * 2.0; z = b[2] + k * 0.8; }
      h.position.set(x, y, z); h.material.opacity = u > 0.85 ? (1 - u) / 0.15 : 1; h.material.transparent = true; });
    qm.position.y = 2.35 + 0.06 * Math.sin(t * 3); qm.rotation.y = 0.3 * Math.sin(t * 1.5); qm.scale.setScalar(t > S[2].line + 0.5 * S[2].ldur ? 1.4 : 1);
    // calendario: día 1 → 30 en la escena 1
    const d = t < t1 ? 0 : Math.min(29, Math.floor(30 * L.clamp((t - S[1].line - 0.1 * S[1].ldur) / (0.8 * S[1].ldur)))); day.material.map = dayTex[d]; day.material.needsUpdate = true;
  }
  const keys = [
    [0.0, [3.5, 1.7, 1.2], [0.3, 1.45, -0.4]],
    [0.6, [4.2, 1.9, 1.4], [0.3, 1.4, -0.4]],
    [t1 - 0.05, [4.4, 2.0, 1.5], [0.3, 1.4, -0.4]],
    [t1 + 0.35, [-0.4, 1.9, 2.0], [1.2, 1.9, -1.6]],
    [t2 - 0.05, [-0.5, 2.0, 2.2], [1.2, 1.9, -1.6]],
    [t2 + 0.4, [2.1, 1.4, -0.3], [0.3, 1.25, 0.55]],
    [t2 + 0.5 * S[2].d, [2.0, 1.5, -0.2], [0.3, 1.25, 0.55]],
    [t2 + 0.65 * S[2].d, [1.9, 1.75, 0.3], [0.3, 1.7, -1.25]],
    [t3 + 0.4, [4.4, 2.0, 1.5], [0.3, 1.35, -0.4]],
  ];
  const orbit = (dt, k) => { const a = Math.atan2(k[1][2], k[1][0]) + dt * 0.08, r = Math.hypot(k[1][0], k[1][2]); return [[Math.cos(a) * r, k[1][1], Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit, shake: t => (t < 0.45 ? 0.04 * (1 - t / 0.45) : 0)};
});
