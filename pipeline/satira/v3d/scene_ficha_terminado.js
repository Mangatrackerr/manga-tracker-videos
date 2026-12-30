// Salón de maratón: chica en un puf con palomitas delante de una tele que va pasando EP. 1 → EP. 12 → FIN… ¿HAY MÁS? (no sabe si hay más).
// Edit a ritmo: cortes en los pulsos, la chica bota con la música y los episodios saltan al ritmo.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = new T3.Color(0x3a2448);
  L.toonLights(scene, {sky: 0xffd8f0, ground: 0x5a3a4a, sun: 0xfff0e0, sunPos: [4, 8, 6], hemi: 1.1, sunI: 1.3, rim: 0xff7ad0});
  L.tmesh(scene, new T3.BoxGeometry(14, 0.1, 12), 0xc89a6a, 0, -0.05, 0, 0);
  L.tmesh(scene, new T3.BoxGeometry(14, 6, 0.2), 0xe08aa0, 0, 3, -3.0, 0);
  L.tmesh(scene, new T3.CylinderGeometry(2.0, 2.0, 0.02, 40), 0x7ad0c0, 0, 0.01, 0.4, 0); // alfombra
  // ventana con estrellas
  const win = new T3.Mesh(new T3.PlaneGeometry(1.6, 1.2), new T3.MeshBasicMaterial({map: L.tex(256, 192, (g, w, h) => { g.fillStyle = '#1a1a4a'; g.fillRect(0, 0, w, h); g.fillStyle = '#fff'; for (let i = 0; i < 30; i++) g.fillRect((i * 53) % w, (i * 37) % h, 3, 3); g.strokeStyle = '#f0e0d0'; g.lineWidth = 12; g.strokeRect(0, 0, w, h); g.beginPath(); g.moveTo(w / 2, 0); g.lineTo(w / 2, h); g.stroke(); })}));
  win.position.set(-2.6, 2.6, -2.88); scene.add(win);
  // planta + lámpara
  L.tmesh(scene, new T3.CylinderGeometry(0.25, 0.2, 0.4, 14), 0xd06a4a, 2.7, 0.2, -2.2, 0.02);
  L.tmesh(scene, new T3.SphereGeometry(0.45, 14, 12), 0x4aa070, 2.7, 0.75, -2.2, 0.03);
  // mueble + tele
  L.tmesh(scene, new T3.BoxGeometry(3.0, 0.5, 0.6), 0x6a4a6a, 0, 0.25, -2.2, 0.03);
  L.tmesh(scene, new T3.BoxGeometry(2.7, 1.6, 0.12), 0x121018, 0, 1.45, -2.3, 0.04);
  let last = ''; const cv = document.createElement('canvas'); cv.width = 640; cv.height = 360; const cg = cv.getContext('2d');
  const tvTex = new T3.CanvasTexture(cv); tvTex.colorSpace = T3.SRGBColorSpace;
  const draw = (txt, sub, bg1, bg2) => { const key = txt + sub + bg1; if (key === last) return; last = key;
    const gr = cg.createLinearGradient(0, 0, 0, 360); gr.addColorStop(0, bg1); gr.addColorStop(1, bg2); cg.fillStyle = gr; cg.fillRect(0, 0, 640, 360);
    cg.textAlign = 'center'; cg.textBaseline = 'middle'; cg.lineWidth = 16; cg.strokeStyle = '#1a1030';
    cg.font = 'bold 150px Arial'; cg.strokeText(txt, 320, sub ? 150 : 185); cg.fillStyle = '#ffffff'; cg.fillText(txt, 320, sub ? 150 : 185);
    if (sub) { cg.font = 'bold 76px Arial'; cg.strokeText(sub, 320, 285); cg.fillStyle = '#ffe14d'; cg.fillText(sub, 320, 285); }
    tvTex.needsUpdate = true; };
  const screen = new T3.Mesh(new T3.PlaneGeometry(2.5, 1.4), new T3.MeshBasicMaterial({map: tvTex})); screen.position.set(0, 1.45, -2.23); scene.add(screen);
  const tvGlow = new T3.PointLight(0xa0c0ff, 10, 6); tvGlow.position.set(0, 1.5, -1.4); scene.add(tvGlow);
  // rayos de luz que salen de la tele (fotograma 0)
  const rays = new T3.Group(); rays.position.set(0, 1.45, -2.15); scene.add(rays);
  for (let i = 0; i < 12; i++) { const r = new T3.Mesh(new T3.PlaneGeometry(0.12, 2.6), new T3.MeshBasicMaterial({color: 0xfff0a0, transparent: true, opacity: 0.5, blending: T3.AdditiveBlending, depthWrite: false})); r.position.y = 1.3; const pv = new T3.Group(); pv.rotation.z = i / 12 * Math.PI * 2; pv.add(r); rays.add(pv); }
  // puf + chica con palomitas
  L.tmesh(scene, new T3.SphereGeometry(0.6, 20, 14), 0x7b3fe4, 0, 0.32, 1.0, 0.04).scale.set(1.2, 0.55, 1.1);
  const c = L.chibi(scene, {hairStyle: 'bob', hair: 0xc8642a, top: 0xff7aa0, bottom: 0x4a4a8a, eyes: 0x3a6a2a, girl: true, scale: 1.05});
  c.g.position.set(0, 0.5, 1.05); c.g.rotation.y = Math.PI;
  const bowl = L.tmesh(scene, new T3.CylinderGeometry(0.2, 0.13, 0.16, 16), 0xe23b4e, 0.0, 0.85, 0.82, 0.02);
  const corn = []; for (let i = 0; i < 14; i++) corn.push(L.tmesh(scene, new T3.SphereGeometry(0.045, 8, 6), 0xfff4d0, 0, 0, 0, 0.012));
  const qs = []; for (let k = 0; k < 5; k++) qs.push(L.qmark(scene, 0, 0, 0, 0.5));
  const t1 = S[1].s0, t2 = S[2].s0, l1 = S[1].line, d1 = S[1].ldur, B = L.bt();
  const e0 = l1 + 0.05 * d1, e1 = l1 + 0.4 * d1;
  function update(t) {
    let ep = 1; if (t > e0) ep = Math.min(12, 1 + Math.floor((t - e0) / ((e1 - e0) / 11)));
    if (t < t1) draw('EP. 1', '¡EMPIEZA!', '#3a5ab0', '#7a3ab0');
    else if (t < e1 + 0.25) draw('EP. ' + ep, '', ep % 2 ? '#3a8ab0' : '#b04a7a', '#2a2a6a');
    else draw('FIN', '¿HAY MÁS?', '#2a2a3a', '#101018');
    tvGlow.intensity = 8 + 6 * L.pulse(t, 1, 0.12);
    rays.visible = t < t1; rays.rotation.z = t * 0.6; rays.scale.setScalar(0.8 + 0.3 * L.pulse(t, 1, 0.12));
    if (t < t1) { L.cpose(c, 'cheer', t, L.clamp(t / 0.2), 'sit'); L.cface(c, 'happy'); c.g.position.y = 0.5 + L.hop(t, 0.12, 1); }
    else if (t < e1 + 0.25) { L.cpose(c, 'sit', t, L.clamp((t - t1) / 0.25), 'cheer'); L.cface(c, 'smile'); c.g.position.y = 0.5 + L.hop(t, 0.05, 1); }
    else { L.cpose(c, 'shock', t, L.clamp((t - e1 - 0.25) / 0.2), 'sit'); L.cface(c, 'open'); c.g.position.y = 0.5; }
    c.legs.forEach(l => { l.rotation.x = -1.3; });
    corn.forEach((p, i) => { const u = ((t * 0.9 + i * 0.37) % 1.2); const fly = t > e1 + 0.25 && t < e1 + 1.6;
      if (fly) { const v = t - e1 - 0.25; p.position.set(Math.sin(i * 2.3) * (0.3 + v * 0.9), 0.95 + v * 2.2 - v * v * 3.2, 0.82 + Math.cos(i * 1.7) * v * 0.6); }
      else p.position.set(Math.sin(i * 2.3) * 0.12, 0.95 + (i % 3) * 0.03, 0.82 + Math.cos(i * 1.7) * 0.1); });
    qs.forEach((q, k) => { const u = t - e1 - 0.5 - k * B * 0.5; q.visible = u > 0;
      const a = k / 5 * Math.PI * 2 + t * 0.8; q.position.set(Math.cos(a) * 0.85, 2.3 + 0.2 * Math.sin(t * 3 + k), 1.0 + Math.sin(a) * 0.4);
      q.scale.setScalar(0.5 * L.easeOut(u / 0.3) * (1 + 0.15 * L.pulse(t, 1, 0.1))); });
  }
  const sn = L.snap;
  const keys = L.cutKeys([
    [0.0, [1.4, 2.0, 3.6], [0.0, 1.3, -1.0], [1.1, 1.9, 3.2], [0.0, 1.3, -1.0]],          // detrás de la chica: tele con rayos
    [sn(1.5), [0.0, 1.6, -1.5], [0.0, 1.3, 1.05], [0.0, 1.55, -1.2], [0.0, 1.3, 1.05]],  // de frente: chica feliz
    [sn(t1), [1.5, 1.8, 2.6], [0.0, 1.5, -2.2], [1.3, 1.75, 2.1], [0.0, 1.5, -2.2]],    // la tele pasando episodios
    [sn(e1 - 0.1), [0.0, 1.55, -1.1], [0.0, 1.35, 1.05], [0.0, 1.5, -0.85], [0.0, 1.35, 1.05]], // FIN: susto
    [sn(e1 + 1.3), [-1.7, 2.1, -1.4], [0.0, 1.5, 1.0], [-1.4, 2.0, -1.6], [0.0, 1.5, 1.0]],    // general con los ?
    [sn(t2 - 0.1), [1.3, 2.4, 4.0], [0.0, 1.4, -0.8]],
  ], S[S.length - 1].s0 + 4);
  return {update, keys, shake: t => (t < 0.35 ? 0.03 * (1 - t / 0.35) : 0)};
});
