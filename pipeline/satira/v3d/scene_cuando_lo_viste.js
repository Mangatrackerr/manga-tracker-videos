// Estudio con un CALENDARIO gigante que suelta hojas: remolino de meses alrededor de la chica que intenta recordar cuándo vio ese anime.
// Edit a ritmo: las hojas salen en cada pulso, cortes secos de cámara.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = new T3.Color(0x203a4a);
  L.toonLights(scene, {sky: 0xd0f0ff, ground: 0x3a4a5a, sun: 0xfff4e0, sunPos: [3, 8, 6], hemi: 1.1, sunI: 1.3, rim: 0xffb04a});
  L.tmesh(scene, new T3.BoxGeometry(14, 0.1, 12), 0x5a7a8a, 0, -0.05, 0, 0);
  L.tmesh(scene, new T3.BoxGeometry(14, 6, 0.2), 0x4a8aa0, 0, 3, -3.0, 0);
  // pósters de colores en la pared
  const pc = ['#ff6a8a', '#ffd24a', '#7be08a', '#b07bff'];
  pc.forEach((c, i) => { const p = new T3.Mesh(new T3.PlaneGeometry(0.7, 1.0), new T3.MeshBasicMaterial({map: L.tex(140, 200, (g, w, h) => { g.fillStyle = '#fff'; g.fillRect(0, 0, w, h); g.fillStyle = c; g.fillRect(10, 10, w - 20, h - 50); g.fillStyle = '#333'; g.fillRect(20, h - 30, w - 40, 10); })}));
    p.position.set(-3.2 + i * 0.9 + (i > 1 ? 4.6 : 0), 2.6 + (i % 2) * 0.25, -2.88); p.rotation.z = (i % 2 ? 0.06 : -0.05); scene.add(p); });
  // calendario gigante en caballete
  const cal = new T3.Group(); cal.position.set(0, 0, -1.6); scene.add(cal);
  for (const sx of [-0.7, 0.7]) L.tmesh(cal, new T3.BoxGeometry(0.08, 2.8, 0.08), 0x6a4a2a, sx, 1.4, 0, 0.02);
  L.tmesh(cal, new T3.BoxGeometry(1.9, 1.6, 0.06), 0xffffff, 0, 2.0, 0.05, 0.03);
  const calFace = new T3.Mesh(new T3.PlaneGeometry(1.8, 1.5), new T3.MeshBasicMaterial({map: L.tex(480, 400, (g, w, h) => {
    g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); g.fillStyle = '#e23b4e'; g.fillRect(0, 0, w, 110);
    g.fillStyle = '#fff'; g.font = 'bold 90px Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('¿AÑO?', w / 2, 58);
    g.fillStyle = '#ccc'; for (let r = 0; r < 4; r++) for (let k = 0; k < 7; k++) g.fillRect(24 + k * 64, 140 + r * 62, 50, 44);
    g.fillStyle = '#e23b4e'; g.font = 'bold 200px Arial'; g.fillText('?', w / 2, 270); })}));
  calFace.position.set(0, 2.0, 0.09); cal.add(calFace);
  // hojas que vuelan (meses)
  const meses = ['ENE', 'FEB', 'MAR', 'ABR', 'MAY', 'JUN', 'JUL', 'AGO', 'SEP', 'OCT', 'NOV', 'DIC'];
  const sheets = meses.map((m, i) => { const g = new T3.Group(); scene.add(g);
    const t = L.tex(200, 220, (gg, w, h) => { gg.fillStyle = '#fff'; gg.fillRect(0, 0, w, h); gg.fillStyle = i % 2 ? '#4aa8ff' : '#e23b4e'; gg.fillRect(0, 0, w, 64);
      gg.fillStyle = '#fff'; gg.font = 'bold 50px Arial'; gg.textAlign = 'center'; gg.textBaseline = 'middle'; gg.fillText(m, w / 2, 34);
      gg.fillStyle = '#1a1030'; gg.font = 'bold 110px Arial'; gg.fillText(String(1 + (i * 7) % 28), w / 2, 145); });
    const a = new T3.Mesh(new T3.PlaneGeometry(0.5, 0.55), new T3.MeshBasicMaterial({map: t, side: T3.DoubleSide})); g.add(a); g.userData.i = i; return g; });
  // chica
  const c = L.chibi(scene, {hairStyle: 'buns', hair: 0x2a1a4a, top: 0xb07bff, bottom: 0x3a3a6a, eyes: 0x5a3a8a, girl: true, scale: 1.05});
  c.g.position.set(0, 0, 0.6);
  const qs = []; for (let k = 0; k < 4; k++) qs.push(L.qmark(scene, 0, 0, 0, 0.45));
  const t1 = S[1].s0, t2 = S[2].s0, B = L.bt();
  function update(t) {
    sheets.forEach(g => { const i = g.userData.i, a = i / 12 * Math.PI * 2 + t * 1.3, r = 1.1 + 0.25 * Math.sin(t * 2 + i), u = t + 0.6 - (i % 6) * B * 0.25;
      g.visible = u > 0; const k = L.easeOut(u / 0.4);
      g.position.set(Math.cos(a) * r * k, 0.6 + ((i * 0.37 + t * 0.35) % 1.8), 0.6 + Math.sin(a) * r * k);
      g.rotation.set(t * 2 + i, t * 1.5 + i * 0.7, Math.sin(t + i) * 0.6); g.scale.setScalar(Math.max(0.001, k) * (1 + 0.12 * L.pulse(t, 1, 0.1))); });
    calFace.scale.setScalar(1 + 0.04 * L.pulse(t, 1, 0.12));
    if (t < t1) { L.cpose(c, 'shock', t, L.clamp(t / 0.2), 'idle'); L.cface(c, 'open'); c.g.position.y = L.hop(t, 0.08, 1); }
    else if (t < t1 + 2.2) { L.cpose(c, 'think', t, L.clamp((t - t1) / 0.3), 'shock'); L.cface(c, 'frown'); c.g.position.y = 0; }
    else { L.cpose(c, 'shrug', t, L.clamp((t - t1 - 2.2) / 0.25), 'think'); L.cface(c, 'open'); c.g.position.y = L.hop(t, 0.05, 2); }
    c.g.rotation.y = 0.15 * Math.sin(t * 1.3);
    qs.forEach((q, k) => { const u = t - t1 - 0.4 - k * B; q.visible = u > 0 && t < t2 + 6;
      q.position.set(-0.7 + k * 0.47, 1.85 + 0.12 * Math.sin(t * 3 + k) + (k % 2) * 0.2, 0.7); q.scale.setScalar(0.45 * L.easeOut(u / 0.3) * (1 + 0.15 * L.pulse(t, 1, 0.1))); });
  }
  const sn = L.snap;
  const keys = L.cutKeys([
    [0.0, [0.0, 1.5, 4.2], [0.0, 1.2, 0.3], [0.0, 1.45, 3.7], [0.0, 1.2, 0.3]],            // de frente: remolino de hojas
    [sn(1.5), [1.6, 2.5, 1.4], [0.0, 1.9, -1.5], [1.3, 2.4, 1.1], [0.0, 1.9, -1.5]],        // el calendario ¿AÑO?
    [sn(t1), [0.3, 1.45, 3.2], [0.0, 1.2, 0.6], [0.2, 1.4, 2.8], [0.0, 1.2, 0.6]],        // cara pensando
    [sn(t1 + 2.2), [-2.0, 2.2, 3.0], [0.0, 1.3, 0.0], [-1.7, 2.0, 3.3], [0.0, 1.3, 0.0]],   // general: ni idea
    [sn(t2 - 0.1), [0.8, 2.2, 4.4], [0.0, 1.3, -0.4]],
  ], S[S.length - 1].s0 + 4);
  return {update, keys, shake: t => (t < 0.35 ? 0.03 * (1 - t / 0.35) : 0)};
});
