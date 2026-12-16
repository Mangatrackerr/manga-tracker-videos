// Tetris de neón con los 7 días de la semana: encajar anime en tu semana.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = L.grad([[0, '#06021a'], [0.6, '#1a0640'], [1, '#3a0a5a']]);
  scene.fog = new T3.Fog(0x14062e, 14, 45);
  scene.add(new T3.HemisphereLight(0x8a7aff, 0x200a30, 0.9));
  const key = new T3.DirectionalLight(0xffffff, 1.5); key.position.set(4, 12, 10); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); Object.assign(key.shadow.camera, {left: -8, right: 8, top: 10, bottom: -2}); scene.add(key);
  // suelo de rejilla de neón
  const gt = L.tex(512, 512, (g, w, h) => { g.fillStyle = '#0a0420'; g.fillRect(0, 0, w, h); g.strokeStyle = '#d040ff'; g.lineWidth = 4; for (let i = 0; i <= w; i += 64) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, h); g.stroke(); g.beginPath(); g.moveTo(0, i); g.lineTo(w, i); g.stroke(); } });
  gt.wrapS = gt.wrapT = T3.RepeatWrapping; gt.repeat.set(20, 20);
  L.mesh(scene, new T3.PlaneGeometry(100, 100), L.mat(0xffffff, {map: gt, emissive: 0xffffff, emissiveMap: gt, emissiveIntensity: 0.35, roughness: 0.5})).rotation.x = -Math.PI / 2;
  // sol retro al fondo
  L.mesh(scene, new T3.CircleGeometry(9, 48), new T3.MeshBasicMaterial({map: L.tex(256, 256, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#ffe04a'); gr.addColorStop(1, '#ff3a8a'); g.fillStyle = gr; g.beginPath(); g.arc(128, 128, 126, 0, 7); g.fill(); g.fillStyle = '#1a0640'; for (let y = 150; y < 256; y += 22) g.fillRect(0, y, 256, 6 + (y - 150) / 10); }), transparent: true, fog: false}), 0, 6, -30, false);
  const D = ['L', 'M', 'X', 'J', 'V', 'S', 'D'], CW = 1.05, colX = i => (i - 3) * CW;
  // pozo con paredes de cristal
  const wallM = new T3.MeshStandardMaterial({color: 0x9ad8ff, transparent: true, opacity: 0.08, depthWrite: false});
  L.mesh(scene, new T3.BoxGeometry(7 * CW + 0.1, 8.5, 0.05), wallM, 0, 4.25, -0.55, false);
  for (const x of [-3.5 * CW - 0.05, 3.5 * CW + 0.05]) L.mesh(scene, new T3.BoxGeometry(0.08, 8.5, 1.1), new T3.MeshBasicMaterial({color: 0x40e0ff}), x, 4.25, 0, false);
  D.forEach((d, i) => L.mesh(scene, new T3.PlaneGeometry(0.9, 0.5), new T3.MeshBasicMaterial({map: L.label(d, {w: 200, h: 110, bg: '#40e0ff', fg: '#0a0420', font: 'bold 90px Arial', radius: 20})}), colX(i), 0.02, 0.85, false).rotation.x = -Math.PI / 2);
  // bloques
  const COLS = [0xff4f7a, 0x4fd8ff, 0x9a6aff, 0x5fe08a, 0xff9a3d], GOLD = 0xffd24a;
  const geo = new T3.BoxGeometry(CW * 0.94, 0.94, 0.94);
  const labM = {EST: L.label('ESTRENO', {w: 256, h: 256, bg: '#ffd24a', fg: '#7a2a00', font: 'bold 52px Arial', radius: 10}), MAR: L.label('MARATÓN', {w: 256, h: 256, bg: '#ff4f7a', fg: '#ffffff', font: 'bold 52px Arial', radius: 10}), EP: L.label('EP.', {w: 256, h: 256, bg: '#4fd8ff', fg: '#0a0420', font: 'bold 110px Arial', radius: 10})};
  const s0 = S[0], s1 = S[1], s2 = S[2]; const q1 = f => s1.line + f * s1.ldur, q2 = f => s2.line + f * s2.ldur;
  const drops = []; const H = new Array(7).fill(0);
  const add = (t, c, col, lab) => { drops.push({t, c, row: H[c]++, col, lab}); };
  // gancho y relleno inicial
  [[-0.05, 3, 0], [0.35, 1, 1], [0.7, 5, 2], [1.0, 0, 3], [1.3, 4, 4], [1.6, 2, 1], [1.9, 6, 0], [2.2, 3, 2]].forEach(([t, c, k]) => add(t, c, COLS[k]));
  add(q1(0.05), 0, COLS[1], 'EP'); add(q1(0.12), 0, COLS[1], 'EP');
  add(q1(0.38), 2, GOLD, 'EST');
  [0, 0.05, 0.1, 0.15].forEach(d => add(q1(0.7) + d * 2, 5, COLS[0], 'MAR'));
  // completa dos filas (brillan) y luego cae otro estreno
  for (let c = 0; c < 7; c++) while (H[c] < 2) add(s2.s0 + 0.1 + c * 0.12 + H[c] * 0.05, c, COLS[(c + H[c]) % 5]);
  const tGlow = Math.max(...drops.map(d => d.t)) + 0.4; const tNew = q2(0.55);
  drops.forEach(d => { const m = new T3.Mesh(geo, d.lab ? [L.mat(d.col), L.mat(d.col), L.mat(d.col), L.mat(d.col), new T3.MeshStandardMaterial({map: labM[d.lab], emissive: 0xffffff, emissiveMap: labM[d.lab], emissiveIntensity: 0.25}), L.mat(d.col)] : L.mat(d.col, {emissive: d.col, emissiveIntensity: 0.18, roughness: 0.35}));
    m.castShadow = m.receiveShadow = true; scene.add(m); d.m = m; });
  const big = new T3.Mesh(new T3.BoxGeometry(CW * 2.9, 1.9, 0.95), [L.mat(GOLD), L.mat(GOLD), L.mat(GOLD), L.mat(GOLD), new T3.MeshStandardMaterial({map: L.label('ESTRENO', {w: 512, h: 340, bg: '#ffd24a', fg: '#7a2a00', font: 'bold 110px Arial', radius: 10}), emissive: 0xffffff, emissiveMap: L.label('ESTRENO', {w: 512, h: 340, bg: '#ffd24a', fg: '#7a2a00', font: 'bold 110px Arial', radius: 10}), emissiveIntensity: 0.3}), L.mat(GOLD)]);
  big.castShadow = true; scene.add(big);
  const glowL = new T3.PointLight(0xffffff, 0, 10); glowL.position.set(0, 1, 2.5); scene.add(glowL);
  const topY = () => Math.max(...H) + 0.5;
  function update(t) {
    let impact = 0;
    drops.forEach(d => { const u = t - d.t; const yEnd = d.row + 0.5; if (u < -0.6) { d.m.visible = false; return; } d.m.visible = true;
      const y = u < 0 ? yEnd + (-u) * (-u) * 22 : yEnd; d.m.position.set(colX(d.c), Math.min(y, 14), 0); if (u > 0 && u < 0.2) impact = Math.max(impact, 1 - u / 0.2);
      if (d.row < 2 && t > tGlow) { const k = L.smooth((t - tGlow) / 0.6); if (!d.lab) d.m.material.emissiveIntensity = 0.18 + 0.7 * k * (0.75 + 0.25 * Math.sin(t * 2)); } });
    glowL.intensity = t > tGlow ? 6 * L.smooth((t - tGlow) / 0.6) : 0;
    const u = t - tNew, yb = Math.max(H[2], H[3], H[4]) + 0.95; big.visible = u > -0.7; const y = u < 0 ? yb + u * u * 20 : yb; big.position.set(colX(3), Math.min(y, 14), 0); big.rotation.z = u < 0 ? u * 0.4 : 0;
    impact = Math.max(impact, u > 0 && u < 0.25 ? 1.6 * (1 - u / 0.25) : 0); L._imp = impact;
  }
  const keys = [
    [0.0, [1.5, 1.8, 5.2], [0, 1.0, 0]],
    [S[1].s0 - 0.1, [2.5, 3.2, 10.5], [0, 2.0, 0]],
    [S[1].s0 + 0.2, [-2.0, 3.6, 14.5], [0, 2.8, 0]],
    [S[2].s0 - 0.05, [1.5, 3.8, 15.0], [0, 2.9, 0]],
    [S[2].s0 + 0.3, [0, 3.8, 15.0], [0, 3.0, 0]],
    [S[3].s0, [0, 4.0, 15.5], [0, 3.1, 0]],
    [S[3].s0 + 0.6, [6, 5, 14], [0, 3.0, 0]],
  ];
  const orbit = (dt, k) => { const a = Math.atan2(k[1][2], k[1][0]) + dt * 0.1, r = Math.hypot(k[1][0], k[1][2]); return [[Math.cos(a) * r, k[1][1], Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit, shake: t => 0.03 * (L._imp || 0)};
});
