// Cuarto de noche: chico en su silla frente a TRES pantallas flotantes (WEB 1/2/3), cada una con un capítulo distinto → se vuelven CAP. ? y él no sabe por cuál iba.
// Edit a ritmo: cortes secos de cámara en los pulsos y pantallas que laten con la música.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = new T3.Color(0x161028);
  L.toonLights(scene, {sky: 0x9a8aff, ground: 0x2a2040, sun: 0xd8d0ff, sunPos: [-3, 7, 5], hemi: 0.9, sunI: 1.0, rim: 0x40e0ff});
  L.tmesh(scene, new T3.BoxGeometry(14, 0.1, 12), 0x2e2648, 0, -0.05, 0, 0);
  L.tmesh(scene, new T3.BoxGeometry(14, 6, 0.2), 0x3a2f5e, 0, 3, -3.2, 0);
  // estantería con tomos de colores al fondo
  L.tmesh(scene, new T3.BoxGeometry(2.4, 2.6, 0.5), 0x4a3a2a, 2.6, 1.3, -2.8, 0.03);
  const cols = [0xff6a8a, 0x5ab0ff, 0xffd24a, 0x7be08a, 0xb07bff];
  for (let r = 0; r < 3; r++) for (let i = 0; i < 9; i++) L.tmesh(scene, new T3.BoxGeometry(0.18, 0.55, 0.35), cols[(i + r) % 5], 1.65 + i * 0.235, 0.45 + r * 0.8, -2.65, 0.015);
  // LEDs morados en la pared
  const led = new T3.Mesh(new T3.BoxGeometry(10, 0.06, 0.05), new T3.MeshBasicMaterial({color: 0xb07bff})); led.position.set(0, 4.2, -3.05); scene.add(led);
  // mesa + silla
  L.tmesh(scene, new T3.BoxGeometry(2.6, 0.08, 1.0), 0x6a4a3a, 0, 0.78, -0.2, 0.03);
  for (const sx of [-1.2, 1.2]) L.tmesh(scene, new T3.BoxGeometry(0.08, 0.78, 0.9), 0x4a3426, sx, 0.39, -0.2, 0.02);
  L.tmesh(scene, new T3.BoxGeometry(0.4, 0.04, 0.3), 0x2a2a34, 0.0, 0.83, 0.05, 0.015); // teclado
  const chair = new T3.Group(); chair.position.set(0, 0, 0.75); scene.add(chair);
  L.tmesh(chair, new T3.BoxGeometry(0.7, 0.12, 0.6), 0xe23b4e, 0, 0.5, 0, 0.03);
  L.tmesh(chair, new T3.BoxGeometry(0.7, 0.4, 0.12), 0xe23b4e, 0, 0.72, 0.3, 0.03);
  L.tmesh(chair, new T3.CylinderGeometry(0.05, 0.05, 0.45, 10), 0x222222, 0, 0.23, 0, 0.02);
  // chico (de espaldas a la cámara del plano general, mirando a las pantallas)
  const c = L.chibi(scene, {hairStyle: 'spiky', hair: 0x2a7a5a, top: 0x3a9a6a, bottom: 0x2a2a4a, eyes: 0x1a4a3a, scale: 1.0});
  c.g.position.set(0, 0.32, 0.7); c.g.rotation.y = Math.PI;
  // tres pantallas flotantes
  const webs = [['WEB 1', '#ff5a7a', 'CAP. 47'], ['WEB 2', '#4aa8ff', 'CAP. 52'], ['WEB 3', '#3ad08a', 'CAP. 39']];
  const mk = (head, col, txt, q) => L.tex(512, 360, (g, w, h) => {
    g.fillStyle = '#141020'; g.beginPath(); g.roundRect(0, 0, w, h, 26); g.fill();
    g.fillStyle = col; g.beginPath(); g.roundRect(0, 0, w, 84, [26, 26, 0, 0]); g.fill();
    g.fillStyle = '#ffffff'; g.font = 'bold 54px Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(head, w / 2, 44);
    g.fillStyle = q ? '#ffe14d' : '#ffffff'; g.font = 'bold 118px Arial'; g.fillText(q ? 'CAP. ?' : txt, w / 2, 220);
  });
  const scr = webs.map((wb, i) => {
    const g = new T3.Group(); scene.add(g);
    const fr = L.tmesh(g, new T3.BoxGeometry(1.28, 0.92, 0.06), 0x0c0a14, 0, 0, -0.04, 0.03);
    const a = new T3.MeshBasicMaterial({map: mk(...wb, false)}), b = new T3.MeshBasicMaterial({map: mk(...wb, true)});
    const p = new T3.Mesh(new T3.PlaneGeometry(1.2, 0.84), a); g.add(p);
    const glow = new T3.PointLight(new T3.Color(wb[1]), 4, 3); glow.position.set(0, 0, 0.5); g.add(glow);
    g.userData = {i, p, a, b, glow}; return g;
  });
  const qs = []; for (let k = 0; k < 6; k++) qs.push(L.qmark(scene, 0, 0, 0, 0.45));
  const t1 = S[1].s0, t2 = S[2].s0, B = L.bt();
  function update(t) {
    scr.forEach(g => { const {i, p, a, b, glow} = g.userData;
      const u = t + 0.25 - i * 0.08, k = L.easeOut(u / 0.4);
      const ang = (i - 1) * 0.55, R = 1.9;
      g.position.set(Math.sin(ang) * R, 1.75 + (i === 1 ? 0.35 : 0) + 0.05 * Math.sin(t * 2 + i), 0.7 - Math.cos(ang) * R);
      g.lookAt(0, 1.6, 0.7); g.rotateY(Math.PI * 2 * (1 - k));
      g.scale.setScalar(Math.max(0.001, k) * (1 + 0.06 * L.pulse(t, 1, 0.1)));
      p.material = (t > t1 + L.bt() * (1 + i)) ? b : a; glow.intensity = 3 + 3 * L.pulse(t, 1, 0.12);
    });
    if (t < t1) { L.cpose(c, 'point', t, L.clamp((t - 0.6) / 0.3), 'idle'); L.cface(c, 'open'); }
    else if (t < t1 + 1.6) { L.cpose(c, 'shock', t, L.clamp((t - t1) / 0.25), 'point'); L.cface(c, 'open'); }
    else { L.cpose(c, 'shrug', t, L.clamp((t - t1 - 1.6) / 0.3), 'shock'); L.cface(c, 'frown'); }
    c.legs.forEach(l => { l.rotation.x = -1.4; }); c.root.position.y = -0.1;
    c.g.rotation.y = Math.PI - (t > t1 + 1.5 ? 1.0 * L.smooth((t - t1 - 1.5) / 0.3) + 0.12 * Math.sin((t - t1) * 5) : 0);
    qs.forEach((q, k) => { const u = t - t1 - 0.9 - k * B * 0.5; q.visible = u > 0;
      const a = k / 6 * Math.PI * 2 + t * 0.9; q.position.set(Math.cos(a) * 0.8, 2.2 + 0.25 * Math.sin(t * 3 + k), 0.7 + Math.sin(a) * 0.5);
      q.scale.setScalar(0.45 * L.easeOut(u / 0.3) * (1 + 0.15 * L.pulse(t, 1, 0.1))); });
  }
  const sn = L.snap;
  const keys = L.cutKeys([
    [0.0, [1.3, 3.0, 4.4], [0.0, 1.7, -0.5], [1.0, 2.8, 3.9], [0.0, 1.7, -0.5]],            // picado por detrás del chico: las 3 pantallas
    [sn(1.3), [-0.05, 1.95, 1.4], [-1.0, 1.75, -0.92], [-0.15, 1.9, 1.15], [-1.0, 1.75, -0.92]],  // pantalla WEB 1
    [sn(2.0), [0.05, 1.95, 1.4], [1.0, 1.75, -0.92], [0.15, 1.9, 1.15], [1.0, 1.75, -0.92]],      // pantalla WEB 3
    [sn(t1), [0.0, 1.45, -0.95], [0.0, 1.25, 0.7], [0.0, 1.4, -0.75], [0.0, 1.25, 0.7]],         // de frente: cara del chico
    [sn(t1 + 1.6), [2.2, 1.95, -0.1], [0.0, 1.5, 0.7], [2.4, 2.1, 0.0], [0.0, 1.5, 0.7]],         // lateral con los ? y las pantallas
    [sn(t2 - 0.2), [1.0, 2.8, 4.2], [0.0, 1.6, -0.6]],
  ], S[S.length - 1].s0 + 4);
  return {update, keys, shake: t => (t < 0.35 ? 0.03 * (1 - t / 0.35) : 0)};
});
