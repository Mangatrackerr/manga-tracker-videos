// Dormitorio de noche: la chica pone "EP. 1" en el portátil y la tele explota en luz (fotograma 0).
// Escena 1 = PLANO POV (técnica nueva): vemos desde sus ojos, sus manos con el bol y el portátil, el reloj de la pared a las 23:00.
// Escena 2 = time-lapse a ritmo: el reloj gira, la ventana amanece y los episodios suben solos. Edit a ritmo con cortes secos.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  const bg = new T3.Color(0x1c1640); scene.background = bg;
  L.toonLights(scene, {sky: 0xa0b0ff, ground: 0x2a2040, sun: 0xd0d8ff, sunPos: [-3, 7, 4], hemi: 0.9, sunI: 1.0, rim: 0xff8ad0});
  L.tmesh(scene, new T3.BoxGeometry(14, 0.1, 12), 0x4a3a5a, 0, -0.05, 0, 0);
  L.tmesh(scene, new T3.BoxGeometry(14, 6, 0.2), 0x5a4a8a, 0, 3, -3.0, 0);
  L.tmesh(scene, new T3.BoxGeometry(0.2, 6, 12), 0x4a3a7a, -3.5, 3, 0, 0);
  // ventana que pasa de noche a amanecer
  const skyC = document.createElement('canvas'); skyC.width = 256; skyC.height = 200; const sg = skyC.getContext('2d'); const skyT = new T3.CanvasTexture(skyC); skyT.colorSpace = T3.SRGBColorSpace;
  let lastSky = -1; const drawSky = k => { const q = Math.round(k * 20); if (q === lastSky) return; lastSky = q; k = q / 20;
    const gr = sg.createLinearGradient(0, 0, 0, 200); gr.addColorStop(0, `rgb(${20 + 200 * k},${20 + 120 * k},${70 + 100 * k})`); gr.addColorStop(1, `rgb(${30 + 225 * k},${30 + 150 * k},${90 + 30 * k})`);
    sg.fillStyle = gr; sg.fillRect(0, 0, 256, 200); if (k < 0.5) { sg.fillStyle = `rgba(255,255,255,${1 - 2 * k})`; for (let i = 0; i < 25; i++) sg.fillRect((i * 53) % 256, (i * 37) % 130, 3, 3); }
    if (k > 0.4) { sg.fillStyle = '#ffd24a'; sg.beginPath(); sg.arc(180, 200 - 90 * k, 30, 0, 7); sg.fill(); }
    sg.strokeStyle = '#e0d0f0'; sg.lineWidth = 12; sg.strokeRect(0, 0, 256, 200); sg.beginPath(); sg.moveTo(128, 0); sg.lineTo(128, 200); sg.stroke(); skyT.needsUpdate = true; };
  const win = new T3.Mesh(new T3.PlaneGeometry(1.6, 1.25), new T3.MeshBasicMaterial({map: skyT})); win.position.set(-1.8, 2.5, -2.88); scene.add(win);
  // reloj de pared con agujas
  const clock = new T3.Group(); clock.position.set(1.4, 2.8, -2.86); scene.add(clock);
  L.tmesh(clock, new T3.CylinderGeometry(0.42, 0.42, 0.08, 32), 0xffffff, 0, 0, 0, 0.04).rotation.x = Math.PI / 2;
  const hH = new T3.Mesh(new T3.BoxGeometry(0.05, 0.22, 0.02), new T3.MeshBasicMaterial({color: 0x1a1030})); hH.geometry.translate(0, 0.1, 0); hH.position.z = 0.06; clock.add(hH);
  const hM = new T3.Mesh(new T3.BoxGeometry(0.03, 0.34, 0.02), new T3.MeshBasicMaterial({color: 0xe23b4e})); hM.geometry.translate(0, 0.15, 0); hM.position.z = 0.07; clock.add(hM);
  // tele grande en la pared
  L.tmesh(scene, new T3.BoxGeometry(2.2, 1.3, 0.1), 0x121018, 0, 1.6, -2.85, 0.04);
  let lastTv = ''; const tvC = document.createElement('canvas'); tvC.width = 640; tvC.height = 380; const tg = tvC.getContext('2d'); const tvT = new T3.CanvasTexture(tvC); tvT.colorSpace = T3.SRGBColorSpace;
  const drawTv = (txt, c1, c2) => { if (txt + c1 === lastTv) return; lastTv = txt + c1; const gr = tg.createLinearGradient(0, 0, 640, 380); gr.addColorStop(0, c1); gr.addColorStop(1, c2); tg.fillStyle = gr; tg.fillRect(0, 0, 640, 380);
    tg.textAlign = 'center'; tg.textBaseline = 'middle'; tg.font = 'bold 170px Arial'; tg.lineWidth = 18; tg.strokeStyle = '#1a1030'; tg.strokeText(txt, 320, 195); tg.fillStyle = '#fff'; tg.fillText(txt, 320, 195); tvT.needsUpdate = true; };
  const tv = new T3.Mesh(new T3.PlaneGeometry(2.05, 1.15), new T3.MeshBasicMaterial({map: tvT})); tv.position.set(0, 1.6, -2.79); scene.add(tv);
  const tvGlow = new T3.PointLight(0xffd0ff, 10, 7); tvGlow.position.set(0, 1.6, -2.0); scene.add(tvGlow);
  const rays = new T3.Group(); rays.position.set(0, 1.6, -2.75); scene.add(rays);
  for (let i = 0; i < 14; i++) { const r = new T3.Mesh(new T3.PlaneGeometry(0.1, 3.0), new T3.MeshBasicMaterial({color: 0xffe0ff, transparent: true, opacity: 0.45, blending: T3.AdditiveBlending, depthWrite: false})); r.position.y = 1.5; const pv = new T3.Group(); pv.rotation.z = i / 14 * Math.PI * 2; pv.add(r); rays.add(pv); }
  // cama con edredón
  const bed = new T3.Group(); bed.position.set(0, 0, 1.0); scene.add(bed);
  L.tmesh(bed, new T3.BoxGeometry(1.8, 0.45, 2.2), 0x8a6a4a, 0, 0.22, 0, 0.03);
  L.tmesh(bed, new T3.BoxGeometry(1.75, 0.15, 1.5), 0x4ac0d0, 0, 0.52, -0.3, 0.03);
  L.tmesh(bed, new T3.BoxGeometry(1.2, 0.25, 0.5), 0xffffff, 0, 0.6, 0.8, 0.03);   // almohada
  // chica sentada en la cama
  const c = L.chibi(scene, {hairStyle: 'long', hair: 0x6a3ab0, top: 0xffd24a, bottom: 0x4a4a8a, eyes: 0x6a2a8a, girl: true, scale: 1.0});
  c.g.position.set(0, 0.6, 1.4); c.g.rotation.y = Math.PI;
  const stars = []; for (let k = 0; k < 2; k++) { const s = L.label('★', {w: 128, h: 128, fg: '#ffe14d', font: 'bold 120px Arial'}); stars.push(L.sprite(c.head, s, 0.17, 0.17, k ? 0.13 : -0.13, -0.02, 0.37)); }
  // POV: manos + bol de palomitas (pegados a la cámara durante la escena 1)
  const pov = new T3.Group(); scene.add(pov);
  for (const sx of [-0.16, 0.16]) L.tmesh(pov, new T3.SphereGeometry(0.06, 12, 10), 0xf2c09a, sx, -0.02, 0, 0.02);
  L.tmesh(pov, new T3.CylinderGeometry(0.17, 0.11, 0.12, 18), 0xe23b4e, 0, 0.0, -0.02, 0.02);
  for (let i = 0; i < 10; i++) L.tmesh(pov, new T3.SphereGeometry(0.035, 8, 6), 0xfff4d0, Math.sin(i * 2.3) * 0.1, 0.07 + (i % 3) * 0.02, -0.02 + Math.cos(i * 1.7) * 0.06, 0.01);
  const t1 = S[1].s0, t2 = S[2].s0, t3 = S[3].s0, l2 = S[2].line, d2 = S[2].ldur;
  const e0 = l2 + 0.2 * d2, e1 = l2 + 0.9 * d2;
  function update(t) {
    const k = L.clamp((t - t2) / (t3 - t2));  // time-lapse 23:00 → 6:30
    drawSky(L.smooth(k));
    const hours = 23 + 7.5 * L.smooth(k) + (t < t2 ? (t / t2) * 0.08 : 0);
    hM.rotation.z = -(hours % 1) * Math.PI * 2; hH.rotation.z = -((hours % 12) / 12) * Math.PI * 2;
    let ep = 1; if (t > e0) ep = Math.min(12, 1 + Math.floor((t - e0) / ((e1 - e0) / 11)));
    drawTv('EP. ' + ep, ep % 2 ? '#ff5a9a' : '#5a7aff', ep % 2 ? '#7a3ab0' : '#2ab0a0');
    tvGlow.intensity = 8 + 8 * L.pulse(t, 1, 0.12); rays.visible = t < t1; rays.rotation.z = t * 0.5; rays.scale.setScalar(0.85 + 0.3 * L.pulse(t, 1, 0.12));
    const povOn = t >= t1 && t < t2; c.g.visible = !povOn; pov.visible = povOn;
    if (povOn) pov.position.set(0, 1.2 + 0.015 * Math.sin(t * 3), 0.72);
    stars.forEach(s => { s.visible = t < t1 || t > e1; });
    if (t < t1) { L.cpose(c, 'cheer', t, L.clamp(t / 0.15), 'sit'); L.cface(c, 'open'); c.g.position.y = 0.6 + L.hop(t, 0.1, 1); }
    else { L.cpose(c, t > e1 ? 'shock' : 'sit', t, 1, 'sit'); L.cface(c, t > e1 ? 'open' : 'smile'); c.g.position.y = 0.6 + L.hop(t, 0.04, 1); }
    c.legs.forEach(l => { l.rotation.x = -1.4; });
    c.head.rotation.z += (t > t2 && t < e1) ? 0.12 * Math.sin(t * 6) : 0;  // cabeceo a ritmo
  }
  const sn = L.snap;
  const keys = L.cutKeys([
    [0.0, [1.4, 1.9, 4.0], [0.0, 1.5, -1.2], [1.1, 1.85, 3.5], [0.0, 1.5, -1.2]],         // detrás de la chica: la tele explota en luz
    [sn(1.4), [0.0, 1.8, -1.0], [0.0, 1.45, 1.4], [0.0, 1.75, -0.75], [0.0, 1.45, 1.4]],   // de frente: cara enganchada
    [t1, [0.0, 1.45, 1.25], [0.0, 1.6, -2.8], [0.0, 1.45, 1.2], [0.15, 1.7, -2.8]],         // POV desde sus ojos
    [sn(t1 + 1.6), [0.0, 1.45, 1.2], [1.2, 2.7, -2.8], [0.0, 1.45, 1.2], [1.3, 2.75, -2.8]],// POV mira el reloj
    [t2, [2.4, 2.2, 3.2], [0.0, 1.4, 0.0], [2.2, 2.1, 3.0], [0.0, 1.4, 0.0]],               // time-lapse general
    [sn(t2 + 1.4), [-1.3, 2.5, -1.2], [1.3, 2.6, -2.86], [-1.2, 2.45, -1.0], [1.3, 2.6, -2.86]], // reloj volando
    [sn(t2 + 2.4), [0.0, 1.8, -0.9], [0.0, 1.45, 1.4], [0.0, 1.75, -0.7], [0.0, 1.45, 1.4]],  // cara al amanecer
    [sn(t3 - 0.1), [1.2, 2.2, 4.2], [0.0, 1.5, -1.0]],
  ], S[S.length - 1].s0 + 4);
  return {update, keys, shake: t => (t < 0.35 ? 0.03 * (1 - t / 0.35) : 0)};
});
