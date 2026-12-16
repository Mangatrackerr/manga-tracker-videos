// Laberinto infinito de estanterías al atardecer: hay tanto manga que te pierdes.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = L.grad([[0, '#ff9a6a'], [0.5, '#ffc49a'], [1, '#ffe2c0']]);
  scene.fog = new T3.Fog(0xffd2b0, 18, 70);
  scene.add(new T3.HemisphereLight(0xfff0dd, 0x806050, 1.0));
  const sun = new T3.DirectionalLight(0xffd6a0, 2.2); sun.position.set(-20, 30, 12); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, {left: -22, right: 22, top: 22, bottom: -22, near: 1, far: 90}); scene.add(sun);
  const floorT = L.tex(256, 256, (g, w, h) => { g.fillStyle = '#b98a5e'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 32) { g.fillStyle = y % 64 ? '#ad7f55' : '#c29468'; g.fillRect(0, y, w, 30); } });
  floorT.wrapS = floorT.wrapT = T3.RepeatWrapping; floorT.repeat.set(30, 30);
  L.mesh(scene, new T3.PlaneGeometry(200, 200), L.mat(0xffffff, {map: floorT, roughness: 0.9})).rotation.x = -Math.PI / 2;
  // laberinto (DFS determinista)
  const N = 12, G = 2 * N + 1, U = 1.25, HT = 2.8; const grid = []; for (let i = 0; i < G; i++) grid.push(new Array(G).fill(1));
  L.reseed(11); const st = [[0, 0]]; grid[1][1] = 0; const seen = new Set(['0,0']);
  while (st.length) { const [i, j] = st[st.length - 1]; const nb = [[1, 0], [-1, 0], [0, 1], [0, -1]].map(([a, b]) => [i + a, j + b]).filter(([a, b]) => a >= 0 && b >= 0 && a < N && b < N && !seen.has(a + ',' + b));
    if (!nb.length) { st.pop(); continue; } const [a, b] = nb[Math.floor(L.rnd() * nb.length)]; grid[2 * i + 1 + (a - i)][2 * j + 1 + (b - j)] = 0; grid[2 * a + 1][2 * b + 1] = 0; seen.add(a + ',' + b); st.push([a, b]); }
  const mid = N | 1; for (let c = 1; c < G - 1; c++) grid[mid][c] = 0;   // un pasillo largo por el que camina
  const spines = L.tex(512, 512, (g, w, h) => {
    g.fillStyle = '#6b4226'; g.fillRect(0, 0, w, h); const P = ['#e84a5f', '#f6c445', '#3f8fe0', '#52c27a', '#8a5cf0', '#ff8a3d', '#2d2d3a', '#f2f2f2', '#26b5b0', '#d84fa0'];
    for (let r = 0; r < 4; r++) { let x = 6; const y0 = r * 128 + 12; while (x < w - 10) { const bw = 10 + Math.floor(L.rnd() * 14), bh = 90 + Math.floor(L.rnd() * 22); g.fillStyle = P[Math.floor(L.rnd() * P.length)]; g.fillRect(x, y0 + 106 - bh, bw, bh); g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(x + 2, y0 + 106 - bh + 10, bw - 4, 6); x += bw + 2; } g.fillStyle = '#4a2c18'; g.fillRect(0, y0 + 106, w, 14); }
  });
  const walls = []; for (let i = 0; i < G; i++) for (let j = 0; j < G; j++) if (grid[i][j]) walls.push([i, j]);
  const shelf = new T3.InstancedMesh(new T3.BoxGeometry(U, HT, U), [L.mat(0xffffff, {map: spines}), L.mat(0xffffff, {map: spines}), L.mat(0x5a3820), L.mat(0x5a3820), L.mat(0xffffff, {map: spines}), L.mat(0xffffff, {map: spines})], walls.length);
  shelf.castShadow = shelf.receiveShadow = true; const m4 = new T3.Matrix4();
  const off = -(G - 1) / 2 * U;
  walls.forEach(([i, j], k) => { m4.makeTranslation(off + j * U, HT / 2, off + i * U); shelf.setMatrixAt(k, m4); }); scene.add(shelf);
  const zRow = off + mid * U;
  // carteles colgantes sobre el pasillo
  const signs = ['MANGA', 'MANHWA', 'MANHUA', 'NOVELAS'].map((s, k) => { const sp = L.mesh(scene, new T3.PlaneGeometry(1.5, 0.45), new T3.MeshBasicMaterial({map: L.label(s, {w: 512, h: 150, bg: ['#ffd24a', '#ffffff', '#ffd24a', '#ffffff'][k], fg: '#2a1a40', font: 'bold 90px Arial'}), side: T3.DoubleSide}), -2.5 + k * 3, 1.95 + k * 0.45, zRow + (k % 2 ? 0.32 : -0.32), false); sp.scale.setScalar(0.7); sp.rotation.y = -Math.PI / 2; return sp; });
  // persona que camina por el pasillo
  const P = L.person(scene, {hood: 0x2f9e8f, pants: 0x2b2b3a}); P.g.position.set(-9, 0, zRow); P.g.rotation.y = Math.PI / 2;
  // libros que salen volando de las estanterías (gancho)
  const fly = []; for (let i = 0; i < 26; i++) { const b = L.mesh(scene, new T3.BoxGeometry(0.12, 0.17, 0.03), L.mat([0xe84a5f, 0xf6c445, 0x3f8fe0, 0x52c27a, 0x8a5cf0][i % 5])); b.userData = {a: L.rnd() * 6.28, r: 0.8 + L.rnd() * 1.6, h: 0.6 + L.rnd() * 2.2, v: 0.6 + L.rnd() * 1.2}; fly.push(b); }
  // reloj gigante flotante (escena 3)
  const clock = new T3.Group(); scene.add(clock);
  L.mesh(clock, new T3.CylinderGeometry(1.6, 1.6, 0.25, 48), L.mat(0xfaf6ea), 0, 0, 0).rotation.x = Math.PI / 2;
  L.mesh(clock, new T3.TorusGeometry(1.6, 0.12, 12, 48), L.mat(0xe23b4e), 0, 0, 0);
  const hM = new T3.Group(), hH = new T3.Group(); clock.add(hM); clock.add(hH);
  L.mesh(hM, new T3.BoxGeometry(0.08, 1.25, 0.06), L.mat(0x222222), 0, 0.6, 0.16); L.mesh(hH, new T3.BoxGeometry(0.12, 0.8, 0.06), L.mat(0x222222), 0, 0.38, 0.2);
  const s1 = S[1], s2 = S[2];
  function update(t) {
    const x = -9 + Math.max(0, t) * 1.05; P.g.position.x = Math.min(x, 9); L.walk(P, t * 7, 0.55);
    P.head.rotation.y = Math.sin(t * 0.9) * 0.5;
    for (const b of fly) { const u = b.userData, a = u.a + t * u.v; b.position.set(P.g.position.x + Math.cos(a) * u.r, u.h + 0.25 * Math.sin(t * 2 + u.a), zRow + Math.sin(a) * u.r * 0.45); b.rotation.set(t * 2 + u.a, t * 3, 0); b.visible = t < s1.s0 + 0.2; }
    clock.position.set(P.g.position.x + 0.8, 4.6 + 0.15 * Math.sin(t * 1.4), zRow - 0.6); clock.lookAt(L.cam.position); clock.visible = t > s2.s0 - 0.3;
    const sp = t > s2.s0 ? (t - s2.s0) : 0; hM.rotation.z = -sp * 9; hH.rotation.z = -sp * 0.75;
    signs.forEach((s, k) => s.rotation.y = -Math.PI / 2 + 0.12 * Math.sin(t + k));
  }
  const px = t => Math.min(-9 + Math.max(0, t) * 1.05, 9);
  const keys = [
    [0.0, [px(0) - 1, 26, zRow + 1.5], [px(0), 0, zRow]],
    [S[1].s0 - 0.1, [px(S[1].s0) - 2.6, 2.0, zRow], [px(S[1].s0) + 2, 1.4, zRow]],
    [S[1].s0 + 0.2, [px(S[1].s0) - 3.0, 1.7, zRow], [px(S[1].s0) + 3, 1.7, zRow]],
    [S[2].s0 - 0.05, [px(S[2].s0) - 3.0, 1.7, zRow], [px(S[2].s0) + 3, 1.8, zRow]],
    [S[2].s0 + 0.3, [px(S[2].s0) + 4, 6, zRow + 7], [px(S[2].s0) + 0.8, 4.0, zRow - 1]],
    [S[3].s0, [px(S[3].s0) + 6, 16, zRow + 12], [px(S[3].s0), 1, zRow]],
  ];
  const orbit = (dt, k) => { const cx = k[2][0], cz = k[2][2]; const a = Math.atan2(k[1][2] - cz, k[1][0] - cx) + dt * 0.12, r = Math.hypot(k[1][0] - cx, k[1][2] - cz) + dt * 0.6; return [[cx + Math.cos(a) * r, k[1][1] + dt * 0.8, cz + Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit, fov: t => t < 0.9 ? 50 + 18 * (1 - L.easeOut(t / 0.9)) : 50};
});
