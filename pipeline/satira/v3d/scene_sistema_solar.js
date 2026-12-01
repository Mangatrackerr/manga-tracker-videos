// Sistema solar de tu lista: tú en el centro, cada planeta un estado (viendo, completado, en pausa, planificado, abandonado).
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = L.tex(512, 1024, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#05030f'); gr.addColorStop(0.5, '#140a30'); gr.addColorStop(1, '#0a0418'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 6; i++) { const x = Math.random() * w, y = Math.random() * h, r = 120 + Math.random() * 200; const rg = g.createRadialGradient(x, y, 0, x, y, r); rg.addColorStop(0, ['rgba(140,60,220,0.25)', 'rgba(40,120,220,0.2)', 'rgba(220,60,140,0.18)'][i % 3]); rg.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = rg; g.fillRect(0, 0, w, h); } });
  scene.add(new T3.AmbientLight(0x8080c0, 1.1));
  const sunL = new T3.PointLight(0xffe2b0, 600, 0, 1.6); scene.add(sunL);
  const stG = new T3.BufferGeometry(); const sp = new Float32Array(4000 * 3); for (let i = 0; i < 4000; i++) { const a = L.rnd() * 6.28, b = Math.acos(2 * L.rnd() - 1), r = 120 + L.rnd() * 80; sp[i * 3] = r * Math.sin(b) * Math.cos(a); sp[i * 3 + 1] = r * Math.cos(b); sp[i * 3 + 2] = r * Math.sin(b) * Math.sin(a); }
  stG.setAttribute('position', new T3.BufferAttribute(sp, 3)); scene.add(new T3.Points(stG, new T3.PointsMaterial({color: 0xffffff, size: 0.5, sizeAttenuation: true})));
  // el sol (tú)
  L.mesh(scene, new T3.SphereGeometry(2.2, 48, 32), new T3.MeshBasicMaterial({color: 0xffd060}), 0, 0, 0, false);
  const glowT = L.tex(256, 256, (g) => { const rg = g.createRadialGradient(128, 128, 0, 128, 128, 128); rg.addColorStop(0, 'rgba(255,220,120,1)'); rg.addColorStop(0.35, 'rgba(255,170,60,0.5)'); rg.addColorStop(1, 'rgba(255,120,40,0)'); g.fillStyle = rg; g.fillRect(0, 0, 256, 256); });
  const glow = L.sprite(scene, glowT, 11, 11, 0, 0, 0); glow.material.blending = T3.AdditiveBlending;
  L.sprite(scene, L.label('TÚ', {w: 256, h: 128, fg: '#2a1a00', font: 'bold 110px Arial'}), 2.2, 1.1, 0, 3.0, 0);
  // planetas
  const lab = (txt, bg) => L.label(txt, {w: 640, h: 160, bg, fg: '#1a1030', font: 'bold 92px Arial', radius: 70});
  const P = [
    {txt: 'VIENDO', r: 5.2, v: 0.55, size: 0.8, col: 0x4fa8ff, bg: '#ffd24a', a: 0.5},
    {txt: 'COMPLETADO', r: 8.0, v: 0.32, size: 1.15, col: 0x5fe08a, bg: '#ffffff', a: 2.4},
    {txt: 'EN PAUSA', r: 11.5, v: 0.12, size: 1.0, col: 0xff9a3d, bg: '#ffffff', a: 4.2, ring: true},
    {txt: 'PLANIFICADO', r: 15, v: 0.09, size: 1.3, col: 0xb57cff, bg: '#ffffff', a: 1.2},
    {txt: 'ABANDONADO', r: 21, v: 0.03, size: 0.6, col: 0x8a8a96, bg: '#ff9a9a', a: 3.4, away: true}];
  P.forEach(p => { p.g = new T3.Group(); scene.add(p.g);
    p.m = L.mesh(p.g, new T3.SphereGeometry(p.size, 40, 28), L.mat(p.col, {roughness: 0.7, emissive: p.col, emissiveIntensity: 0.32}), 0, 0, 0, false);
    if (p.ring) { const rg = L.mesh(p.g, new T3.RingGeometry(p.size * 1.4, p.size * 2.1, 48), new T3.MeshStandardMaterial({color: 0xffd8a0, side: T3.DoubleSide, transparent: true, opacity: 0.75}), 0, 0, 0, false); rg.rotation.x = 1.2; }
    p.l = L.sprite(p.g, lab(p.txt, p.bg), 2.8, 0.7, 0, p.size + 0.8, 0);
    const orb = new T3.Mesh(new T3.RingGeometry(p.r - 0.03, p.r + 0.03, 128), new T3.MeshBasicMaterial({color: 0x8070c0, transparent: true, opacity: p.away ? 0.12 : 0.35, side: T3.DoubleSide})); orb.rotation.x = -Math.PI / 2; scene.add(orb); });
  // cometa del gancho
  const comet = new T3.Group(); scene.add(comet); L.mesh(comet, new T3.SphereGeometry(0.35, 16, 12), new T3.MeshBasicMaterial({color: 0xe0f4ff}), 0, 0, 0, false);
  const tail = L.sprite(comet, glowT, 3, 3, 0, 0, 0); tail.material.color = new T3.Color(0x80c8ff); tail.material.blending = T3.AdditiveBlending;
  const trail = []; for (let i = 0; i < 14; i++) { const s = L.sprite(scene, glowT, 1.6 - i * 0.09, 1.6 - i * 0.09, 0, 0, 0); s.material = s.material.clone(); s.material.color = new T3.Color(0x80c8ff); s.material.blending = T3.AdditiveBlending; s.material.opacity = 0.6 - i * 0.04; trail.push(s); }
  const cometPos = t => [L.lerp(-14, 22, t / 2.6), L.lerp(5, -2, t / 2.6), L.lerp(16, 4, t / 2.6)];
  const pos = (p, t) => { const a = p.a + t * p.v; const r = p.away ? p.r + Math.max(0, t - S[2].line - 0.5 * S[2].ldur) * 1.2 : p.r; return [Math.cos(a) * r, p.away ? 0.4 * Math.sin(t * 0.5) + Math.max(0, t - S[2].s0) * 0.15 : 0, Math.sin(a) * r]; };
  function update(t) {
    P.forEach(p => { const [x, y, z] = pos(p, t); p.g.position.set(x, y, z); p.m.rotation.y = t * 0.6; if (p.away) p.g.rotation.z = t * 0.3; });
    glow.scale.setScalar(11 + 0.6 * Math.sin(t * 1.5));
    const [cx, cy, cz] = cometPos(t); comet.position.set(cx, cy, cz); comet.visible = t < 2.8;
    trail.forEach((s, i) => { const [x, y, z] = cometPos(t - (i + 1) * 0.05); s.position.set(x, y, z); s.visible = t < 2.8; });
  }
  const pAt = (i, t) => pos(P[i], t);
  const keys = [
    [0.0, [-6, 6, 26], [4, 0, 4]],
    [S[1].s0 - 0.1, [2, 9, 26], [0, 0, 0]],
    [S[1].s0 + 0.25, [0, 4.0, 12.5], [0, 0, 0]],
    [S[2].s0 - 0.05, [1.5, 4.5, 13.5], [0, 0, 0]],
    [S[2].s0 + 0.35, (() => { const [x, y, z] = pAt(2, S[2].s0 + 0.35); return [x * 1.75, 4.0, z * 1.75]; })(), pAt(2, S[2].s0 + 0.35)],
    [S[2].line + 0.45 * S[2].ldur, (() => { const [x, y, z] = pAt(2, S[2].line + 0.45 * S[2].ldur); return [x * 1.75, 4.2, z * 1.75]; })(), pAt(2, S[2].line + 0.45 * S[2].ldur)],
    [S[2].line + 0.45 * S[2].ldur + 0.6, (() => { const [x, y, z] = pAt(4, S[3].s0); return [x * 0.55, 6, z * 0.55]; })(), pAt(4, S[3].s0)],
    [S[3].s0, (() => { const [x, y, z] = pAt(4, S[3].s0); return [x * 0.55, 6, z * 0.55]; })(), pAt(4, S[3].s0)],
    [S[3].s0 + 0.6, [8, 12, 21], [0, 0, 0]],
  ];
  const orbit = (dt, k) => { const a = Math.atan2(k[1][2], k[1][0]) + dt * 0.08, r = Math.hypot(k[1][0], k[1][2]); return [[Math.cos(a) * r, k[1][1], Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit};
});
