// Habitación de los 90 al atardecer (estilo retro VHS, lote 2027-01-01o): tele de tubo con la pantalla viva (barrido, colores),
// vídeo VHS, pila de cintas con etiquetas genéricas, chico chibi sentado en el suelo; cintas que saltan, calendario de 7 días.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = L.grad([[0, '#2a1a3a'], [0.5, '#7a3a4a'], [1, '#e08a5a']]);
  L.toonLights(scene, {sky: 0xffc8a0, ground: 0x3a2030, sun: 0xffb070, sunPos: [5, 6, 4], hemi: 0.95, sunI: 1.4, rim: 0x7a6aff});
  // suelo de tatami y paredes
  const tat = L.tex(256, 256, (g, w, h) => { g.fillStyle = '#c9b97a'; g.fillRect(0, 0, w, h); g.strokeStyle = '#8a7a4a'; g.lineWidth = 6; g.strokeRect(0, 0, w, h / 2); g.strokeRect(0, h / 2, w, h / 2); for (let y = 0; y < h; y += 8) { g.fillStyle = 'rgba(0,0,0,0.05)'; g.fillRect(0, y, w, 2); } });
  tat.wrapS = tat.wrapT = T3.RepeatWrapping; tat.repeat.set(3, 3);
  const floor = new T3.Mesh(new T3.PlaneGeometry(8, 8), L.toon(0xffffff, {map: tat})); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
  L.tmesh(scene, new T3.BoxGeometry(8, 4, 0.2), 0xe8d2b0, 0, 2, -2.6, 0);
  L.tmesh(scene, new T3.BoxGeometry(0.2, 4, 8), 0xdcc4a0, -3.2, 2, 0, 0);
  // ventana con el atardecer
  const win = new T3.Mesh(new T3.PlaneGeometry(1.8, 1.3), new T3.MeshBasicMaterial({map: L.grad([[0, '#5a3a8a'], [0.6, '#ff8a5a'], [1, '#ffd27a']])})); win.position.set(1.6, 2.3, -2.48); scene.add(win);
  L.tmesh(scene, new T3.BoxGeometry(1.95, 0.08, 0.08), 0x6a4a3a, 1.6, 2.98, -2.45, 0.02); L.tmesh(scene, new T3.BoxGeometry(1.95, 0.08, 0.08), 0x6a4a3a, 1.6, 1.62, -2.45, 0.02);
  L.tmesh(scene, new T3.BoxGeometry(0.06, 1.35, 0.06), 0x6a4a3a, 1.6, 2.3, -2.45, 0.02);
  // pósters genéricos (formas, sin personajes)
  const post = (cols, x, y) => { const t = L.tex(256, 360, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, cols[0]); gr.addColorStop(1, cols[1]); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.fillStyle = cols[2]; g.beginPath(); g.arc(w / 2, h * 0.42, 70, 0, 7); g.fill(); g.fillStyle = '#fff'; g.font = 'bold 44px Arial'; g.textAlign = 'center'; g.fillText('SUPER', w / 2, h - 70); g.fillText('ROBOT 97', w / 2, h - 24); });
    const m = new T3.Mesh(new T3.PlaneGeometry(0.75, 1.05), new T3.MeshBasicMaterial({map: t})); m.position.set(x, y, -2.48); scene.add(m); };
  post(['#2a4aa0', '#e04a6a', '#ffd24a'], -1.9, 2.5); post(['#1a6a5a', '#f0a040', '#ff6a8a'], -0.9, 2.7);
  // mueble + tele de tubo
  L.tmesh(scene, new T3.BoxGeometry(1.9, 0.55, 0.8), 0x7a5234, 0, 0.275, -1.9, 0.03);
  const tv = new T3.Group(); tv.position.set(0, 0.55, -1.9); scene.add(tv);
  L.tmesh(tv, new T3.BoxGeometry(1.3, 1.0, 0.95), 0x3a3a42, 0, 0.5, 0, 0.04);
  L.tmesh(tv, new T3.BoxGeometry(0.2, 0.05, 0.2), 0x2a2a30, -0.2, 1.03, 0.1, 0.02);
  for (const s of [-1, 1]) { const ant = L.tmesh(tv, new T3.CylinderGeometry(0.01, 0.01, 0.7, 6), 0x9a9aa0, -0.2 + s * 0.15, 1.35, 0.1, 0.01); ant.rotation.z = -s * 0.5; }
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 192; const ctx = cv.getContext('2d'); const scrT = new T3.CanvasTexture(cv); scrT.colorSpace = T3.SRGBColorSpace;
  const screen = new T3.Mesh(new T3.PlaneGeometry(1.0, 0.75), new T3.MeshBasicMaterial({map: scrT})); screen.position.set(-0.05, 0.52, 0.48); tv.add(screen);
  for (let i = 0; i < 2; i++) L.tmesh(tv, new T3.CylinderGeometry(0.035, 0.035, 0.03, 12), 0xd0d0d0, 0.56, 0.75 - i * 0.14, 0.48, 0.01).rotation.x = Math.PI / 2;
  const tvL = new T3.PointLight(0x8ac0ff, 30, 4); tvL.position.set(0, 1.1, -1.0); scene.add(tvL);
  function drawScreen(t) {
    const w = 256, h = 192, ph = Math.floor(t / 1.2) % 4;
    const bgs = [['#ff5a7a', '#ffd24a'], ['#3a6aff', '#7be0ff'], ['#ff8a3a', '#ff3a6a'], ['#7a3aff', '#ff7ad0']][ph];
    const gr = ctx.createLinearGradient(0, 0, w, h); gr.addColorStop(0, bgs[0]); gr.addColorStop(1, bgs[1]); ctx.fillStyle = gr; ctx.fillRect(0, 0, w, h);
    ctx.save(); ctx.translate(w / 2, h / 2); ctx.rotate(t * 1.5); ctx.fillStyle = 'rgba(255,255,255,0.35)';
    for (let i = 0; i < 12; i++) { ctx.rotate(Math.PI / 6); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(200, -18); ctx.lineTo(200, 18); ctx.fill(); } ctx.restore();
    ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(w / 2, h / 2, 34 + 6 * Math.sin(t * 6), 0, 7); ctx.fill();
    ctx.fillStyle = '#1a1030'; ctx.font = 'bold 30px Arial'; ctx.textAlign = 'center'; ctx.fillText(['OPENING', 'EP. 01', 'EP. 02', '♪ ♪ ♪'][ph], w / 2, h / 2 + 10);
    for (let y = 0; y < h; y += 3) { ctx.fillStyle = 'rgba(0,0,0,0.18)'; ctx.fillRect(0, y, w, 1); }
    const by = (t * 90) % (h + 20) - 10; ctx.fillStyle = 'rgba(255,255,255,0.15)'; ctx.fillRect(0, by, w, 10);
    scrT.needsUpdate = true;
  }
  // vídeo VHS bajo la tele (dentro del mueble) y pila de cintas
  L.tmesh(scene, new T3.BoxGeometry(0.9, 0.14, 0.5), 0x24242a, 0, 0.2, -1.62, 0.02);
  const led = new T3.Mesh(new T3.PlaneGeometry(0.12, 0.04), new T3.MeshBasicMaterial({color: 0x4aff7a})); led.position.set(0.3, 0.2, -1.36); scene.add(led);
  const tapeT = (txt, col) => L.tex(256, 64, (g, w, h) => { g.fillStyle = '#18181c'; g.fillRect(0, 0, w, h); g.fillStyle = col; g.fillRect(10, 10, w - 20, h - 20); g.fillStyle = '#1a1030'; g.font = 'bold 30px Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, w / 2, h / 2 + 2); });
  const labels = [['EP. 1-4', '#ffd24a'], ['OPENING', '#ff8aa0'], ['EP. 5-8', '#8ad0ff'], ['¿?', '#a0f0a0'], ['PELI', '#ffb070'], ['EP. 9-12', '#d0a0ff']];
  const tapes = labels.map(([txt, col], i) => { const g = new T3.Group(); scene.add(g);
    const mats = [0, 0, 0, 0, new T3.MeshBasicMaterial({map: tapeT(txt, col)}), 0].map(m => m || L.toon(0x18181c));
    const m = new T3.Mesh(new T3.BoxGeometry(0.62, 0.14, 0.36), mats); m.castShadow = true; g.add(m); g.userData.i = i; return g; });
  // chico chibi sentado
  const c = L.chibi(scene, {hairStyle: 'spiky', hair: 0x2a2a6a, top: 0xe04a3a, bottom: 0x2a3a6a, eyes: 0x2a3a8a, scale: 1.0});
  c.g.position.set(0.8, 0, 0.5); c.g.rotation.y = Math.PI;   // de espaldas mirando a la tele
  // calendario de 7 días (pared lateral)
  const calCv = document.createElement('canvas'); calCv.width = 256; calCv.height = 256; const cctx = calCv.getContext('2d'); const calT = new T3.CanvasTexture(calCv); calT.colorSpace = T3.SRGBColorSpace;
  const cal = new T3.Mesh(new T3.PlaneGeometry(0.9, 0.9), new T3.MeshBasicMaterial({map: calT})); cal.position.set(-3.08, 2.0, -0.6); cal.rotation.y = Math.PI / 2; scene.add(cal);
  function drawCal(n) { cctx.fillStyle = '#fff'; cctx.fillRect(0, 0, 256, 256); cctx.fillStyle = '#e04a3a'; cctx.fillRect(0, 0, 256, 50); cctx.fillStyle = '#fff'; cctx.font = 'bold 34px Arial'; cctx.textAlign = 'center'; cctx.fillText('SEMANA', 128, 38);
    for (let i = 0; i < 7; i++) { const x = 20 + (i % 4) * 56, y = 70 + Math.floor(i / 4) * 90; cctx.fillStyle = '#1a1030'; cctx.font = 'bold 40px Arial'; cctx.fillText(String(i + 1), x + 24, y + 50); if (i < n) { cctx.strokeStyle = '#e04a3a'; cctx.lineWidth = 7; cctx.beginPath(); cctx.moveTo(x + 4, y + 14); cctx.lineTo(x + 46, y + 62); cctx.moveTo(x + 46, y + 14); cctx.lineTo(x + 4, y + 62); cctx.stroke(); } }
    calT.needsUpdate = true; }
  const dust = L.particles(scene, 60, {color: 0xffe0b0, size: 0.03, box: [4, 3, 3], y0: 0.3});
  const t1 = S[1].s0, t2 = S[2].s0, t3 = S[3].s0, l2 = S[2].line, d2 = S[2].ldur;
  let lastN = -1;
  function update(t) {
    drawScreen(t); dust.userData.update(t, 0.05); tvL.intensity = 24 + 10 * Math.sin(t * 7);
    led.visible = (t % 1) < 0.7;
    const n = t < t2 ? 0 : Math.min(7, Math.floor(1 + 7 * L.clamp((t - l2 - 0.1 * d2) / (0.8 * d2)))); if (n !== lastN) { drawCal(n); lastN = n; }
    // cintas: apiladas junto al chico; en la línea 1 saltan una a una y giran en el aire
    tapes.forEach(g => { const i = g.userData.i, u = t - t1 - 0.25 - i * 0.35;
      const base = [-0.85, 0.07 + i * 0.145, 0.55];
      if (t > t1 && t < t2 + 0.5 && u > 0) { const k = L.easeOut(u / 0.5); g.position.set(L.lerp(base[0], -0.9 + (i % 3) * 0.9, k), L.lerp(base[1], 1.5 + Math.floor(i / 3) * 0.5 + 0.06 * Math.sin(t * 3 + i), k), L.lerp(base[2], 0.2, k)); g.rotation.set(0.25, L.lerp(0, -0.35 + 0.1 * Math.sin(t * 2 + i), k), 0.08 * Math.sin(t * 2 + i)); }
      else { g.position.set(...base); g.rotation.set(0, 0.15 * (i % 2 ? 1 : -1), 0); } });
    if (t < t1) { L.cpose(c, 'sit', t, 1, 'sit'); L.cface(c, 'open'); c.g.rotation.y = Math.PI; }
    else if (t < t2) { L.cpose(c, 'cheer', t, L.clamp((t - t1) / 0.3), 'sit'); L.cface(c, 'happy'); c.g.rotation.y = Math.PI * 0.2; c.g.position.y = 0.05 * Math.abs(Math.sin(t * 5)); }
    else if (t < t3) { L.cpose(c, 'think', t, L.clamp((t - t2) / 0.3), 'cheer'); L.cface(c, 'frown'); c.g.rotation.y = -0.9; c.g.position.y = 0; }
    else { L.cpose(c, 'phone', t, L.clamp((t - t3) / 0.3), 'think'); L.cface(c, 'smile'); c.g.rotation.y = 0.3; }
  }
  // cámara lenta, paneos suaves "de anime antiguo"
  const keys = [
    [0.0, [0.2, 1.1, 3.6], [0.0, 1.0, -1.9]],
    [t1 - 0.05, [-0.4, 1.05, 1.2], [-0.05, 1.05, -1.9]],                 // empuje lento hacia la tele
    [t1, [1.5, 1.4, 3.9], [0.0, 1.3, 0.3]], [t2 - 0.05, [-0.4, 1.5, 4.0], [0.1, 1.5, 0.3]],   // cintas en el aire
    [t2, [-0.8, 1.6, 1.6], [-3.0, 1.9, -0.6]], [t3 - 0.05, [-1.2, 1.7, 1.2], [-3.0, 2.0, -0.6]],   // calendario
    [t3, [2.0, 1.2, 2.8], [0.7, 0.75, 0.5]], [S[S.length - 1].s0 + 4, [1.4, 1.5, 3.6], [0.4, 1.0, -0.6]],
  ];
  for (let i = 1; i < keys.length - 1; i += 2) keys[i].push('cut');
  return {update, keys, shake: t => (t < 0.35 ? 0.03 * (1 - t / 0.35) : 0)};
});
