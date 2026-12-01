// Edificio en sección (casa de muñecas) con un ascensor de cristal: cada planta, un género.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = L.grad([[0, '#0e1a3a'], [0.6, '#1f3a6a'], [1, '#3a5a8a']]);
  scene.fog = new T3.Fog(0x1a2a4a, 25, 80);
  scene.add(new T3.HemisphereLight(0xb0c8ff, 0x302830, 0.8));
  const key = new T3.DirectionalLight(0xffffff, 1.6); key.position.set(6, 20, 14); key.castShadow = true; key.shadow.mapSize.set(2048, 2048);
  Object.assign(key.shadow.camera, {left: -12, right: 12, top: 22, bottom: -4, near: 1, far: 80}); scene.add(key);
  const FH = 4, X0 = -0.8, X1 = 4.8, Z0 = -2.5, Z1 = 2.5;
  L.mesh(scene, new T3.PlaneGeometry(120, 120), L.mat(0x2a2a34)).rotation.x = -Math.PI / 2;
  const floors = [
    {name: 'LOBBY', wall: 0x8a8f9e, floor: 0x5a5e6a},
    {name: '1', wall: 0x7fd0a0, floor: 0x5aa860},
    {name: '2', wall: 0xffb0cf, floor: 0xe890b0},
    {name: '3', wall: 0x3a1418, floor: 0x24100f},
    {name: '4', wall: 0x8a8f9e, floor: 0x5a5e6a}];
  const rooms = floors.map((f, i) => { const g = new T3.Group(); g.position.y = i * FH; scene.add(g);
    L.mesh(g, new T3.BoxGeometry(X1 - X0, 0.25, Z1 - Z0), L.mat(f.floor), (X0 + X1) / 2, 0.12, 0);
    L.mesh(g, new T3.BoxGeometry(X1 - X0, FH, 0.2), L.mat(f.wall), (X0 + X1) / 2, FH / 2, Z0);
    L.mesh(g, new T3.BoxGeometry(0.2, FH, Z1 - Z0), L.mat(f.wall), X1, FH / 2, 0);
    if (i > 0 && i < 4) L.mesh(g, new T3.PlaneGeometry(1.4, 1.4), new T3.MeshBasicMaterial({map: L.label(f.name, {w: 256, h: 256, bg: '#ffffff', fg: '#2a1a40', font: 'bold 200px Arial', radius: 128})}), X1 - 1.2, FH - 1.1, Z0 + 0.12, false);
    return g; });
  L.mesh(scene, new T3.BoxGeometry(X1 - X0 + 0.4, 0.4, Z1 - Z0 + 0.4), L.mat(0x6a6e7a), (X0 + X1) / 2, 5 * FH, 0);
  // hueco y cabina de cristal
  const SX = -1.95; L.mesh(scene, new T3.BoxGeometry(0.15, 5 * FH, 0.15), L.mat(0xb0b8c8, {metalness: 0.6}), SX - 1.1, 2.5 * FH, -1.1);
  L.mesh(scene, new T3.BoxGeometry(0.15, 5 * FH, 0.15), L.mat(0xb0b8c8, {metalness: 0.6}), SX + 1.1, 2.5 * FH, -1.1);
  const cab = new T3.Group(); scene.add(cab);
  L.mesh(cab, new T3.BoxGeometry(2.2, 0.15, 2.2), L.mat(0xd0d4dc, {metalness: 0.5}), 0, 0, 0); L.mesh(cab, new T3.BoxGeometry(2.2, 0.15, 2.2), L.mat(0xd0d4dc, {metalness: 0.5}), 0, 2.7, 0);
  for (const [x, z] of [[-1.05, -1.05], [1.05, -1.05], [-1.05, 1.05], [1.05, 1.05]]) L.mesh(cab, new T3.BoxGeometry(0.08, 2.7, 0.08), L.mat(0xd0d4dc, {metalness: 0.5}), x, 1.35, z);
  L.mesh(cab, new T3.BoxGeometry(2.1, 2.6, 2.1), new T3.MeshStandardMaterial({color: 0xbfe6ff, transparent: true, opacity: 0.15, roughness: 0.05}), 0, 1.35, 0, false);
  const disp = L.mesh(cab, new T3.PlaneGeometry(0.9, 0.4), new T3.MeshBasicMaterial({color: 0xffffff}), 0, 3.05, 1.12, false);
  const dispTex = ['L', '1', '2', '3'].map(n => L.label(n, {w: 256, h: 112, bg: '#111', fg: '#ff5050', font: 'bold 96px Arial', radius: 10}));
  const P = L.person(cab, {hood: 0xf0a020, pants: 0x30364a}); P.g.position.set(0, 0.08, 0); P.g.scale.setScalar(0.95);
  // planta 1, isekai: portal que gira y cubos que flotan
  const portal = new T3.Group(); portal.position.set(2.2, FH + 1.9, -1.6); scene.add(portal);
  L.mesh(portal, new T3.TorusGeometry(1.3, 0.12, 12, 48), new T3.MeshBasicMaterial({color: 0x7af0ff}), 0, 0, 0, false);
  const swirl = L.mesh(portal, new T3.CircleGeometry(1.2, 48), new T3.MeshBasicMaterial({map: L.tex(256, 256, (g, w, h) => { const gr = g.createRadialGradient(128, 128, 10, 128, 128, 128); gr.addColorStop(0, '#ffffff'); gr.addColorStop(0.4, '#7af0ff'); gr.addColorStop(1, '#4030c0'); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(255,255,255,0.6)'; g.lineWidth = 6; for (let k = 0; k < 6; k++) { g.beginPath(); for (let a = 0; a < 6; a += 0.1) { const r = a * 18; g.lineTo(128 + r * Math.cos(a + k), 128 + r * Math.sin(a + k)); } g.stroke(); } }), transparent: true, opacity: 0.9}), 0, 0, 0.02, false);
  const pl1 = new T3.PointLight(0x7af0ff, 10, 7); pl1.position.set(2.2, FH + 1.9, 0); scene.add(pl1);
  const cubes = []; for (let i = 0; i < 8; i++) { const c = L.mesh(scene, new T3.BoxGeometry(0.3, 0.3, 0.3), L.mat([0x9af07a, 0xf0e07a, 0x7ac0f0][i % 3])); c.userData = {x: 0.2 + L.rnd() * 4, z: -1.5 + L.rnd() * 3, y: FH + 0.8 + L.rnd() * 2.2, p: L.rnd() * 6}; cubes.push(c); }
  // planta 2, romance: corazones que suben y pétalos
  const hs = new T3.Shape(); hs.moveTo(0, 0.25); hs.bezierCurveTo(0, 0.4, -0.35, 0.45, -0.35, 0.15); hs.bezierCurveTo(-0.35, -0.1, 0, -0.2, 0, -0.4); hs.bezierCurveTo(0, -0.2, 0.35, -0.1, 0.35, 0.15); hs.bezierCurveTo(0.35, 0.45, 0, 0.4, 0, 0.25);
  const hg = new T3.ExtrudeGeometry(hs, {depth: 0.12, bevelEnabled: true, bevelSize: 0.03, bevelThickness: 0.03, bevelSegments: 2});
  const hearts = []; for (let i = 0; i < 12; i++) { const h = L.mesh(scene, hg, L.mat([0xff4f7a, 0xff86a8, 0xffffff][i % 3], {emissive: 0xff2050, emissiveIntensity: 0.15})); h.userData = {x: 0.1 + L.rnd() * 4.2, z: -1.8 + L.rnd() * 3.5, p: L.rnd(), s: 0.6 + L.rnd() * 0.8}; hearts.push(h); }
  const pl2 = new T3.PointLight(0xff7aa8, 6, 8); pl2.position.set(2, 2 * FH + 2.5, 0.5); scene.add(pl2);
  // planta 3, terror: bombilla que se balancea despacio, ojos en la oscuridad, niebla
  const bulbG = new T3.Group(); bulbG.position.set(1.8, 4 * FH - 0.1, 0); scene.add(bulbG);
  L.mesh(bulbG, new T3.CylinderGeometry(0.01, 0.01, 1.4, 4), L.mat(0x222222), 0, -0.7, 0); L.mesh(bulbG, new T3.SphereGeometry(0.12, 12, 10), new T3.MeshBasicMaterial({color: 0xffd080}), 0, -1.45, 0, false);
  const pl3 = new T3.PointLight(0xffa060, 5, 6); bulbG.add(pl3); pl3.position.set(0, -1.5, 0);
  const eyes = []; for (let i = 0; i < 4; i++) { const g = new T3.Group(); g.position.set(0.4 + i * 1.1, 3 * FH + 1.2 + (i % 2) * 1.2, Z0 + 0.15); scene.add(g); for (const sx of [-0.12, 0.12]) L.mesh(g, new T3.SphereGeometry(0.06, 10, 8), new T3.MeshBasicMaterial({color: 0xff2a2a}), sx, 0, 0, false); eyes.push(g); }
  const fogs = []; for (let i = 0; i < 10; i++) { const f = L.mesh(scene, new T3.SphereGeometry(0.8 + L.rnd() * 0.6, 12, 8), new T3.MeshStandardMaterial({color: 0x604050, transparent: true, opacity: 0.25, depthWrite: false}), 0.2 + L.rnd() * 4.2, 3 * FH + 0.5, -1.8 + L.rnd() * 3.6, false); f.userData = {x: f.position.x, p: L.rnd() * 6}; fogs.push(f); }
  // ventanitas de la ciudad al fondo
  for (let i = 0; i < 30; i++) { const h = 6 + L.rnd() * 22, w = 3 + L.rnd() * 4; L.mesh(scene, new T3.BoxGeometry(w, h, w), L.mat(0x1a2440, {emissive: 0x101830}), -30 + L.rnd() * 60, h / 2, -25 - L.rnd() * 20, false); }
  const s1 = S[1], s2 = S[2];
  const tF2 = s1.line + 0.5 * s1.ldur - 0.5, tF3 = s2.s0 - 0.4, tDown = s2.line + 0.62 * s2.ldur;
  function cabY(t) {
    if (t < s1.s0) return FH * L.smooth((t + 0.6) / (s1.s0 + 0.4));
    if (t < tF2) return FH;
    if (t < tF3) return FH + FH * L.smooth((t - tF2) / 0.8);
    if (t < tDown) return 2 * FH + FH * L.smooth((t - tF3) / 0.8);
    return 3 * FH - FH * L.smooth((t - tDown) / 0.7);
  }
  function update(t) {
    const y = cabY(t); cab.position.set(SX, y + 0.1, 0); const fl = Math.round(y / FH); disp.material.map = dispTex[Math.min(3, fl)]; disp.material.needsUpdate = true;
    P.head.rotation.y = 0.6 + 0.2 * Math.sin(t); P.armR.rotation.z = (t > s2.s0 + 0.4 && t < tDown + 0.6) ? 2.4 : 0.12;
    portal.rotation.z = t * 0.3; swirl.rotation.z = -t * 1.5; pl1.intensity = 9 + 2 * Math.sin(t * 1.5);
    cubes.forEach(c => { const u = c.userData; c.position.set(u.x, u.y + 0.25 * Math.sin(t * 1.4 + u.p), u.z); c.rotation.set(t * 0.8 + u.p, t * 0.6, 0); });
    hearts.forEach(h => { const u = h.userData, k = (t * 0.18 + u.p) % 1; h.position.set(u.x + 0.2 * Math.sin(t * 2 + u.p * 6), 2 * FH + 0.4 + k * 3.3, u.z); h.rotation.set(0, t * 1.2 + u.p * 6, 0); h.scale.setScalar(u.s * Math.sin(k * Math.PI)); });
    bulbG.rotation.z = 0.25 * Math.sin(t * 1.1); pl3.intensity = 4 + 0.8 * Math.sin(t * 0.9);
    eyes.forEach((e, i) => { e.scale.y = Math.abs(Math.sin(t * 0.5 + i)) > 0.12 ? 1 : 0.2; });
    fogs.forEach(f => { f.position.x = f.userData.x + 0.4 * Math.sin(t * 0.4 + f.userData.p); });
  }
  const camF = (y, dz = 11.5) => [[0.35, y + 2.0, dz], [0.35, y + 1.6, 0]];
  const ck = (t, dz) => { const [p, g] = camF(cabY(t), dz); return [t, p, g]; };
  const keys = [];
  for (let t = 0; t <= s2.s0 + s2.d + 0.01; t += 0.25) keys.push(ck(t, t < s1.s0 ? 9.0 + t : 11.5));
  keys.push([S[3].s0 + 0.6, [6, 9, 22], [1, 8, 0]]);
  const orbit = (dt, k) => { const cx = 2, cz = 0; const a = Math.atan2(k[1][2] - cz, k[1][0] - cx) + dt * 0.1, r = Math.hypot(k[1][0] - cx, k[1][2] - cz); return [[cx + Math.cos(a) * r, k[1][1], cz + Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit, shake: t => t < 0.5 ? 0.05 * (1 - t / 0.5) : 0};
});
