// Habitación de noche: la tele dice FIN DE TEMPORADA y se apaga → un tomo de manga gigante se abre soltando páginas → lee en la cama toda la noche (el reloj vuela).
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = new T3.Color(0x120e2a);
  L.toonLights(scene, {sky: 0x9aa0ff, ground: 0x3a2a4a, sun: 0xd0d8ff, sunPos: [-4, 7, 4], hemi: 1.3, sunI: 1.3, rim: 0xff7ad0});
  const lampL = new T3.PointLight(0xffc070, 0, 5); lampL.position.set(1.6, 1.4, -0.6); scene.add(lampL);
  // habitación
  L.tmesh(scene, new T3.BoxGeometry(10, 0.1, 8), 0x6a5a8a, 0, -0.05, 0, 0);
  L.tmesh(scene, new T3.BoxGeometry(10, 5, 0.2), 0x8a7ab8, 0, 2.5, -2.2, 0);
  L.tmesh(scene, new T3.BoxGeometry(0.2, 5, 8), 0x7a6aa8, 3.4, 2.5, 0, 0);
  L.tmesh(scene, new T3.CylinderGeometry(1.5, 1.5, 0.02, 32), 0xe8a0c8, -0.3, 0.01, 0.6, 0);   // alfombra
  // ventana con luna
  const win = new T3.Mesh(new T3.PlaneGeometry(1.4, 1.6), new T3.MeshBasicMaterial({map: L.grad([[0, '#05041a'], [1, '#2a2a6a']])})); win.position.set(-2.0, 2.4, -2.09); scene.add(win);
  L.mesh(scene, new T3.CircleGeometry(0.22, 24), new T3.MeshBasicMaterial({color: 0xfff4c0}), -1.7, 2.8, -2.08, false);
  for (const [w, h, x, y] of [[1.5, 0.08, -2.0, 3.22], [1.5, 0.08, -2.0, 1.58], [0.08, 1.7, -2.72, 2.4], [0.08, 1.7, -1.28, 2.4], [0.05, 1.6, -2.0, 2.4]]) L.tmesh(scene, new T3.BoxGeometry(w, h, 0.05), 0xf0e0ff, x, y, -2.03, 0.02);
  // tele en la pared
  L.tmesh(scene, new T3.BoxGeometry(1.9, 1.15, 0.1), 0x15121e, 0.6, 2.2, -2.06, 0.03);
  const scrOn = new T3.MeshBasicMaterial({map: L.label('FIN DE TEMPORADA', {w: 1024, h: 600, bg: '#1a3a8a', fg: '#ffffff', font: 'bold 92px Arial', radius: 8})});
  const scrOff = new T3.MeshBasicMaterial({color: 0x06060a});
  const scr = new T3.Mesh(new T3.PlaneGeometry(1.75, 1.0), scrOn); scr.position.set(0.6, 2.2, -2.0); scene.add(scr);
  // reloj de pared
  const clock = new T3.Group(); clock.position.set(2.2, 2.9, -2.08); scene.add(clock);
  L.tmesh(clock, new T3.CylinderGeometry(0.32, 0.32, 0.06, 32), 0xffffff, 0, 0, 0, 0.03).rotation.x = Math.PI / 2;
  const hh = L.mesh(clock, new T3.BoxGeometry(0.04, 0.18, 0.02), L.toon(0x1a1424), 0, 0.09, 0.05, false); hh.geometry.translate(0, 0, 0);
  const hGroup = new T3.Group(); clock.add(hGroup); hGroup.position.z = 0.05; hGroup.add(hh); hh.position.set(0, 0.09, 0);
  const mGroup = new T3.Group(); clock.add(mGroup); mGroup.position.z = 0.06; const mh = L.mesh(mGroup, new T3.BoxGeometry(0.025, 0.26, 0.02), L.toon(0xe23b4e), 0, 0.13, 0, false);
  // cama + mesilla con lámpara
  const bed = new T3.Group(); bed.position.set(1.4, 0, -1.0); scene.add(bed);
  L.tmesh(bed, new T3.BoxGeometry(1.4, 0.4, 2.1), 0x6a4a3a, 0, 0.2, 0, 0.03);
  L.tmesh(bed, new T3.BoxGeometry(1.35, 0.2, 2.0), 0xffffff, 0, 0.48, 0, 0.03);
  L.tmesh(bed, new T3.BoxGeometry(1.36, 0.22, 1.3), 0x5a8ae0, 0, 0.52, 0.35, 0.03);
  L.tmesh(bed, new T3.BoxGeometry(0.8, 0.18, 0.4), 0xffe0f0, 0, 0.66, -0.75, 0.03);
  L.tmesh(scene, new T3.BoxGeometry(0.5, 0.55, 0.45), 0x8a6a4a, 2.55, 0.28, -1.6, 0.03);
  L.tmesh(scene, new T3.CylinderGeometry(0.03, 0.03, 0.4), 0x2a2a2a, 2.55, 0.75, -1.6, 0.02);
  const shade = L.tmesh(scene, new T3.ConeGeometry(0.2, 0.25, 16, 1, true), 0xffd890, 2.55, 1.0, -1.6, 0.02);
  // tomo de manga gigante (portada que se abre + páginas que vuelan)
  const book = new T3.Group(); book.position.set(-0.5, 0, 0.7); book.rotation.y = 0.35; scene.add(book);
  const coverTex = L.label('MANGA', {w: 512, h: 700, bg: '#e23b4e', fg: '#ffffff', font: 'bold 150px Arial', radius: 6});
  L.tmesh(book, new T3.BoxGeometry(0.9, 0.12, 1.25), 0xf8f4ea, 0, 0.08, 0, 0.03);               // bloque de páginas
  L.tmesh(book, new T3.BoxGeometry(0.92, 0.02, 1.28), 0xc02a3a, 0, 0.01, 0, 0.02);             // contraportada
  const hinge = new T3.Group(); hinge.position.set(-0.46, 0.15, 0); book.add(hinge);
  const cov = L.tmesh(hinge, new T3.BoxGeometry(0.92, 0.02, 1.28), 0xe23b4e, 0.46, 0, 0, 0.02);
  const covTop = new T3.Mesh(new T3.PlaneGeometry(0.85, 1.2), new T3.MeshBasicMaterial({map: coverTex})); covTop.rotation.x = -Math.PI / 2; covTop.rotation.z = Math.PI / 2; covTop.position.set(0.46, 0.012, 0); hinge.add(covTop);
  const pages = [];
  const pTex = L.tex(128, 180, (g, w, h) => { g.fillStyle = '#fffdf6'; g.fillRect(0, 0, w, h); g.strokeStyle = '#1a1424'; g.lineWidth = 4; for (const [x, y, ww, hh] of [[8, 8, 112, 60], [8, 76, 52, 96], [68, 76, 52, 96]]) g.strokeRect(x, y, ww, hh); });
  for (let i = 0; i < 16; i++) { const p = new T3.Mesh(new T3.PlaneGeometry(0.35, 0.5), new T3.MeshBasicMaterial({map: pTex, side: T3.DoubleSide})); p.userData = {a: L.rnd() * 6.28, r: 0.4 + L.rnd() * 1.1, s: 0.6 + L.rnd() * 0.8, d: L.rnd() * 0.6}; book.add(p); pages.push(p); }
  // chica chibi
  const c = L.chibi(scene, {hairStyle: 'long', hair: 0x5a2a7a, top: 0x3aa0a0, bottom: 0x2a2a4a, eyes: 0x6a3aa0, girl: true, scale: 1.15});
  const tvOff = S[0].line + 0.75 * S[0].ldur, tOpen = S[1].line + 0.55 * S[1].ldur, t2 = S[2].s0, t3 = S[3].s0;
  const handBook = L.tmesh(c.arms[1], new T3.BoxGeometry(0.3, 0.06, 0.38), 0xe23b4e, 0.1, -0.32, 0.1, 0.015); handBook.visible = false; handBook.rotation.x = 0.3;
  function update(t) {
    scr.material = t < tvOff ? scrOn : scrOff;
    // portada que se abre y páginas que salen volando en espiral
    const op = L.easeOut((t - tOpen) / 0.6); hinge.rotation.z = -op * 2.6;
    pages.forEach(p => { const u = t - tOpen - p.userData.d; p.visible = u > 0 && t < t2 + 0.4;
      if (u > 0) { const a = p.userData.a + u * 2.2 * p.userData.s, r = p.userData.r * Math.min(1, u * 1.5); p.position.set(Math.cos(a) * r, 0.2 + u * 0.9 * p.userData.s, Math.sin(a) * r); p.rotation.set(u * 2 + p.userData.a, u * 3, u); } });
    // la chica: decepcionada mirando la tele → salta de alegría con el manga → en la cama leyendo
    if (t < S[1].s0) { c.g.position.set(-0.3, 0, 0.3); c.g.rotation.y = 0.3; L.cpose(c, t < tvOff ? 'present' : 'shrug', t, L.clamp((t - (t < tvOff ? 0 : tvOff)) / 0.35), t < tvOff ? 'idle' : 'present'); L.cface(c, t < tvOff ? 'smile' : 'frown'); handBook.visible = false; }
    else if (t < t2) { c.g.position.set(-1.3, Math.max(0, Math.sin((t - tOpen) * 6)) * 0.15 * (t > tOpen ? 1 : 0), 0.9); c.g.rotation.y = 0.9; L.cpose(c, t > tOpen ? 'cheer' : 'think', t, L.clamp((t - (t > tOpen ? tOpen : S[1].s0)) / 0.3), t > tOpen ? 'think' : 'shrug'); L.cface(c, t > tOpen ? 'open' : 'smile'); }
    else { c.g.position.set(1.4, 0.58, -1.2); c.g.rotation.y = 0.1; L.cpose(c, 'sit', t, 1, 'sit'); c.arms[1].rotation.set(-1.4, 0, 0.4); c.arms[0].rotation.set(-1.4, 0, -0.4); handBook.visible = true; L.cface(c, 'smile'); c.head.rotation.x = 0.2; }
    // el reloj: 23:00 → 04:00 durante la escena 2
    const hrs = 23 + 5 * L.smooth((t - t2) / (S[2].d * 0.9)); hGroup.rotation.z = -(hrs % 12) / 12 * Math.PI * 2; mGroup.rotation.z = -(hrs % 1) * Math.PI * 2;
    lampL.intensity = t > t2 - 0.2 ? 3 : 0;
    book.visible = t < t2 + 0.4;
  }
  const keys = [
    [0.0, [-0.3, 1.5, 3.2], [0.2, 1.6, -1.0]],
    [0.6, [-0.6, 1.6, 4.2], [0.3, 1.7, -1.4]],
    [S[1].s0 - 0.05, [-0.8, 1.7, 4.4], [0.3, 1.7, -1.4]],
    [S[1].s0 + 0.35, [1.0, 1.7, 3.8], [-0.8, 0.7, 0.8]],
    [t2 - 0.05, [1.2, 1.8, 4.0], [-0.8, 0.7, 0.8]],
    [t2 + 0.45, [0.2, 1.7, 1.6], [1.6, 1.0, -1.4]],
    [t3 - 0.05, [0.0, 1.8, 1.8], [1.7, 1.2, -1.6]],
    [t3 + 0.5, [-0.8, 2.0, 3.4], [0.8, 1.2, -1.0]],
  ];
  const orbit = (dt, k) => { const a = Math.atan2(k[1][2], k[1][0]) - dt * 0.07, r = Math.hypot(k[1][0], k[1][2]); return [[Math.cos(a) * r, k[1][1], Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit, shake: t => (t < 0.45 ? 0.04 * (1 - t / 0.45) : 0)};
});
