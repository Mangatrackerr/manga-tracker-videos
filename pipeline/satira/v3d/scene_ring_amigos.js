// Ring de boxeo: tu amigo dice que ha visto más anime que tú (200 contra 300, sin pruebas).
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = new T3.Color(0x07060c); scene.fog = new T3.Fog(0x07060c, 12, 40);
  scene.add(new T3.HemisphereLight(0x8080c0, 0x201828, 1.1));
  const spot = new T3.SpotLight(0xfff4e0, 700, 30, 0.6, 0.45); spot.position.set(0, 12, 2); spot.target.position.set(0, 1, 0); spot.castShadow = true; spot.shadow.mapSize.set(2048, 2048); scene.add(spot); scene.add(spot.target);
  const rimA = new T3.SpotLight(0x5aa0ff, 60, 25, 0.5, 0.6); rimA.position.set(-8, 7, -4); rimA.target.position.set(0, 1.5, 0); scene.add(rimA); scene.add(rimA.target);
  const rimB = new T3.SpotLight(0xff5a7a, 60, 25, 0.5, 0.6); rimB.position.set(8, 7, -4); rimB.target.position.set(0, 1.5, 0); scene.add(rimB); scene.add(rimB.target);
  L.mesh(scene, new T3.PlaneGeometry(80, 80), L.mat(0x15131c)).rotation.x = -Math.PI / 2;
  // ring
  const RS = 3.4; L.mesh(scene, new T3.BoxGeometry(RS * 2 + 0.6, 1.0, RS * 2 + 0.6), L.mat(0x222230), 0, 0.5, 0);
  L.mesh(scene, new T3.BoxGeometry(RS * 2, 0.06, RS * 2), L.mat(0x2d6fd0, {roughness: 0.9}), 0, 1.03, 0);
  for (const [x, z, c] of [[-RS, -RS, 0xe23b4e], [RS, RS, 0x3a7af0], [-RS, RS, 0xf2f2f2], [RS, -RS, 0xf2f2f2]]) { L.mesh(scene, new T3.CylinderGeometry(0.1, 0.1, 1.6, 12), L.mat(0xc0c0c8, {metalness: 0.7}), x, 1.8, z); L.mesh(scene, new T3.BoxGeometry(0.3, 1.2, 0.3), L.mat(c), x * 0.97, 1.7, z * 0.97); }
  for (let k = 0; k < 3; k++) { const y = 1.45 + k * 0.38; const rc = [0xe23b4e, 0xffffff, 0x3a7af0][k];
    for (const [ax, x, z] of [[1, 0, -RS], [1, 0, RS], [0, -RS, 0], [0, RS, 0]]) { const r = L.mesh(scene, new T3.CylinderGeometry(0.035, 0.035, RS * 2, 8), L.mat(rc), x, y, z); if (ax) r.rotation.z = Math.PI / 2; else r.rotation.x = Math.PI / 2; } }
  // público (siluetas que se mueven)
  const crowd = []; for (let i = 0; i < 70; i++) { const a = L.rnd() * Math.PI * 2, r = 6.5 + L.rnd() * 5; const g = new T3.Group(); g.position.set(Math.cos(a) * r, 0, Math.sin(a) * r); scene.add(g);
    L.mesh(g, new T3.CapsuleGeometry(0.25, 0.7, 4, 8), L.mat(0x0d0c14), 0, 0.7, 0, false); L.mesh(g, new T3.SphereGeometry(0.18, 8, 6), L.mat(0x0d0c14), 0, 1.4, 0, false); g.userData.p = L.rnd() * 6; crowd.push(g); }
  // marcador colgante
  const board = new T3.Group(); board.position.set(0, 6.4, 0); scene.add(board);
  L.mesh(board, new T3.BoxGeometry(4.6, 1.6, 4.6), L.mat(0x1a1a24, {metalness: 0.4}), 0, 0, 0, false);
  const scrOff = L.label('', {w: 512, h: 256, bg: '#0a0a12'});
  const scrA = L.label('200', {w: 512, h: 256, bg: '#0a0a12', fg: '#5ab0ff', font: 'bold 190px Arial'}), scrB = L.label('300', {w: 512, h: 256, bg: '#0a0a12', fg: '#ff6a8a', font: 'bold 190px Arial'});
  const screens = [];
  for (let k = 0; k < 4; k++) { const sm = new T3.MeshBasicMaterial({map: scrOff}); const s = L.mesh(board, new T3.PlaneGeometry(4.2, 1.3), sm, 0, 0, 0, false); const a = k * Math.PI / 2; s.position.set(Math.sin(a) * 2.31, 0, Math.cos(a) * 2.31); s.rotation.y = a; screens.push(s); }
  const roundT = L.label('ROUND 12', {w: 512, h: 160, bg: '#ffd24a', fg: '#1a1030', font: 'bold 96px Arial'});
  const roundS = L.mesh(scene, new T3.PlaneGeometry(2.2, 0.7), new T3.MeshBasicMaterial({map: roundT, transparent: true}), 0, 4.6, 0, false);
  // boxeadores
  const A = L.person(scene, {hood: 0x3a7af0, pants: 0x1a2a5a, gloves: 0x3a7af0, hair: 0x2a1f2a});
  const B = L.person(scene, {hood: 0xe23b4e, pants: 0x5a1a2a, gloves: 0xe23b4e, hair: 0x6a3a1a, skin: 0xd8a47a});
  A.g.position.set(-0.9, 1.06, 0); B.g.position.set(0.9, 1.06, 0); A.g.rotation.y = Math.PI / 2; B.g.rotation.y = -Math.PI / 2;
  const s1 = S[1]; const tScore = s1.line + 0.45 * s1.ldur;
  function guard(p, t, ph, punch) {
    p.g.position.y = 1.06 + Math.abs(Math.sin(t * 6 + ph)) * 0.08;
    p.armL.rotation.set(-1.2, 0, -0.3); p.armR.rotation.set(-1.2, 0, 0.3);
    if (punch > 0) { p.armR.rotation.set(-1.2 - punch * 0.4, 0, 0.3 - punch * 0.25); p.armR.position.z = punch * 0.25; } else p.armR.position.z = 0;
    p.legL.rotation.x = 0.2 * Math.sin(t * 6 + ph); p.legR.rotation.x = -0.2 * Math.sin(t * 6 + ph);
  }
  const punchAt = (t, period, off) => { const u = ((t + off) % period) / period; return u < 0.15 ? Math.sin(u / 0.15 * Math.PI) : 0; };
  function update(t) {
    const pa = t < 0.4 ? Math.sin(L.clamp((t + 0.15) / 0.5) * Math.PI) : punchAt(t, 1.3, 0.2), pb = punchAt(t, 1.3, 0.85);
    guard(A, t, 0, pa); guard(B, t, 1.5, pb);
    A.g.position.x = -0.9 + 0.15 * Math.sin(t * 1.3); B.g.position.x = 0.9 + 0.15 * Math.sin(t * 1.3 + 1);
    B.g.rotation.z = pa > 0.6 ? 0.08 : 0; A.g.rotation.z = pb > 0.6 ? -0.08 : 0;
    crowd.forEach(g => { g.position.y = Math.abs(Math.sin(t * 4 + g.userData.p)) * 0.15; });
    const on = t > tScore; screens.forEach((s, k) => { s.material.map = on ? (k % 2 ? scrB : scrA) : scrOff; s.material.needsUpdate = true; });
    board.rotation.y = t * 0.25; roundS.visible = t > S[2].line + 0.55 * S[2].ldur; roundS.lookAt(L.cam.position);
    rimA.intensity = 220 + 30 * Math.sin(t * 1.2); rimB.intensity = 220 + 30 * Math.cos(t * 1.1);
  }
  const keys = [
    [0.0, [0.3, 2.2, 1.6], [0.6, 2.2, 0]],
    [0.5, [0.6, 2.4, 2.6], [0.3, 2.1, 0]],
    [S[1].s0 - 0.1, [1.5, 2.8, 5.5], [0, 2.2, 0]],
    [S[1].s0 + 0.2, [0, 3.2, 10.0], [0, 5.0, 0]],
    [S[2].s0 - 0.05, [0.6, 3.4, 10.6], [0, 5.1, 0]],
    [S[2].s0 + 0.3, [-3.2, 2.5, 3.2], [0, 2.0, 0]],
    [S[3].s0, [-3.8, 2.8, 1.8], [0, 2.2, 0]],
    [S[3].s0 + 0.6, [5, 5, 8], [0, 2.5, 0]],
  ];
  const orbit = (dt, k) => { const a = Math.atan2(k[1][2], k[1][0]) + dt * 0.18, r = Math.hypot(k[1][0], k[1][2]); return [[Math.cos(a) * r, k[1][1], Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit, shake: t => (t > -0.05 && t < 0.45) ? 0.05 * (1 - t / 0.45) : 0};
});
