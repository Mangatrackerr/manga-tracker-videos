// Trend "exit" de fin de año (3d a ritmo, lote 2027-01-01o): pasillo con la puerta de salida y el cartel verde EXIT 2026;
// la chica, con su último anime (una cinta con corazón) bajo el brazo, espera las campanadas junto al reloj y sale por la puerta
// hacia la luz con fuegos artificiales de 2027; cortes a ritmo.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = new T3.Color(0x120a1e);
  L.toonLights(scene, {sky: 0xa0b0ff, ground: 0x201028, sun: 0xfff0e0, sunPos: [2, 7, 5], hemi: 0.85, sunI: 1.2, rim: 0xff8ad0});
  // pasillo
  const floorT = L.tex(256, 256, (g, w, h) => { g.fillStyle = '#3a2a4a'; g.fillRect(0, 0, w, h); g.fillStyle = '#4a3a5a'; for (let y = 0; y < h; y += 64) g.fillRect(0, y, w, 4); });
  floorT.wrapS = floorT.wrapT = T3.RepeatWrapping; floorT.repeat.set(2, 6);
  const floor = new T3.Mesh(new T3.PlaneGeometry(4, 14), L.toon(0xffffff, {map: floorT})); floor.rotation.x = -Math.PI / 2; floor.position.z = -2; floor.receiveShadow = true; scene.add(floor);
  for (const s of [-1, 1]) L.tmesh(scene, new T3.BoxGeometry(0.2, 3.2, 14), 0x5a4a7a, s * 2, 1.6, -2, 0);
  L.tmesh(scene, new T3.BoxGeometry(4, 0.2, 14), 0x4a3a6a, 0, 3.2, -2, 0);
  for (let i = 0; i < 5; i++) { const l = new T3.Mesh(new T3.BoxGeometry(1.2, 0.05, 0.3), new T3.MeshBasicMaterial({color: 0xfff4d0})); l.position.set(0, 3.08, 2 - i * 2.2); scene.add(l); }
  // pared del fondo con la puerta
  L.tmesh(scene, new T3.BoxGeometry(4, 3.2, 0.2), 0x5a4a7a, 0, 1.6, -6.5, 0);
  const glow = new T3.Mesh(new T3.PlaneGeometry(1.3, 2.3), new T3.MeshBasicMaterial({color: 0xfff6d8})); glow.position.set(0, 1.15, -6.38); scene.add(glow);
  const fwBack = new T3.Group(); fwBack.position.set(0, 0, -4.0); scene.add(fwBack);
  const door = new T3.Group(); door.position.set(-0.65, 0, -6.35); scene.add(door);
  L.tmesh(door, new T3.BoxGeometry(1.3, 2.3, 0.08), 0x2a8a5a, 0.65, 1.15, 0, 0.03);
  L.tmesh(door, new T3.BoxGeometry(0.9, 0.08, 0.1), 0xd0d0d0, 0.65, 1.1, 0.06, 0.01);
  // cartel EXIT 2026 (verde, parpadea a ritmo)
  const exitS = L.sign(scene, 'EXIT 2026', {w: 1.7, h: 0.5, bg: '#1acf6a', fg: '#ffffff', font: 'bold 150px Arial', tw: 900, th: 260, x: 0, y: 2.65, z: -6.35});
  const exitL = new T3.PointLight(0x3aff8a, 3, 4); exitL.position.set(0, 2.5, -5.6); scene.add(exitL);
  // reloj de pared
  const clkCv = document.createElement('canvas'); clkCv.width = clkCv.height = 256; const ck = clkCv.getContext('2d'); const clkT = new T3.CanvasTexture(clkCv); clkT.colorSpace = T3.SRGBColorSpace;
  const clk = new T3.Mesh(new T3.CircleGeometry(0.42, 32), new T3.MeshBasicMaterial({map: clkT})); clk.position.set(-1.88, 2.2, -2.2); clk.rotation.y = Math.PI / 2; scene.add(clk);
  L.tmesh(scene, new T3.TorusGeometry(0.43, 0.04, 8, 32), 0xffd24a, -1.87, 2.2, -2.2, 0.01).rotation.y = Math.PI / 2;
  function drawClk(sec) { ck.fillStyle = '#fffaf0'; ck.beginPath(); ck.arc(128, 128, 124, 0, 7); ck.fill(); ck.fillStyle = '#1a1030'; ck.font = 'bold 30px Arial'; ck.textAlign = 'center'; ck.textBaseline = 'middle';
    for (let i = 1; i <= 12; i++) { const a = i / 12 * Math.PI * 2 - Math.PI / 2; ck.fillText(String(i), 128 + Math.cos(a) * 95, 128 + Math.sin(a) * 95); }
    ck.strokeStyle = '#1a1030'; ck.lineWidth = 9; ck.beginPath(); ck.moveTo(128, 128); ck.lineTo(128, 52); ck.stroke(); ck.lineWidth = 7; ck.beginPath(); ck.moveTo(128, 128); ck.lineTo(128, 40); ck.stroke();
    const a = (60 - sec) / 60 * Math.PI * 2 - Math.PI / 2; ck.strokeStyle = '#e04a3a'; ck.lineWidth = 4; ck.beginPath(); ck.moveTo(128, 128); ck.lineTo(128 + Math.cos(a) * 100, 128 + Math.sin(a) * 100); ck.stroke(); clkT.needsUpdate = true; }
  // la chica con su último anime
  const c = L.chibi(scene, {hairStyle: 'bob', hair: 0xd04a8a, top: 0xffd24a, bottom: 0x3a3a6a, eyes: 0x8a2a6a, girl: true});
  c.g.position.set(0.3, 0, 0.6);
  const tape = new T3.Group(); c.arms[0].add(tape); tape.position.set(0.05, -0.25, 0.12);
  L.tmesh(tape, new T3.BoxGeometry(0.34, 0.08, 0.2), 0x1a1a22, 0, 0, 0, 0.015);
  const heart = L.sign(tape, '♥', {w: 0.16, h: 0.16, bg: 'rgba(0,0,0,0)', fg: '#ff4a7a', font: 'bold 220px Arial', tw: 256, th: 256, x: 0, y: 0, z: 0.105});
  const conf = L.particles(scene, 120, {color: 0xffe14d, size: 0.05, box: [3.6, 3, 8], y0: 0}); conf.position.z = -3;
  const t1 = S[1].s0, t2 = S[2].s0, t3 = S[3].s0, l1 = S[1].line, d1 = S[1].ldur, l2 = S[2].line, d2 = S[2].ldur, B = L.bt(), sn = L.snap;
  const tOpen = sn(l2 + 0.1 * d2), tWalk = tOpen + B;
  const fws = [[-0.8, 2.3, -0.5, 0xff6a8a], [0.9, 2.5, -1.0, 0x6ad0ff], [0.0, 2.7, -1.5, 0xffe14d], [-1.0, 2.0, 0.0, 0x7be08a]].map(([x, y, z, col], i) => L.firework(fwBack, x, y, z, col, tOpen + 0.2 + i * B, 100, 1.2));
  let lastSec = -1;
  function update(t) {
    fws.forEach(f => f.userData.update(t)); conf.userData.update(t, t > tOpen ? -0.8 : -0.15);
    exitS.scale.setScalar(1 + 0.08 * L.pulse(t, 1, 0.12)); exitL.intensity = 2 + 3 * L.pulse(t, 1, 0.15);
    const sec = t < t1 ? 15 : Math.max(0, Math.round(10 - 10 * L.clamp((t - l1 - 0.1 * d1) / (0.85 * d1)))); if (sec !== lastSec) { drawClk(sec); lastSec = sec; }
    door.rotation.y = t > tOpen ? -1.6 * L.easeOut((t - tOpen) / 0.4) : 0; fwBack.visible = t > tOpen;
    if (t < t1) { L.cpose(c, 'wave', t, L.clamp(t / 0.2), 'idle'); L.cface(c, 'smile'); c.g.rotation.y = 0.3; c.g.position.set(0.3, L.hop(t, 0.05, 1), 0.6); }
    else if (t < tWalk) { L.cpose(c, 'think', t, L.clamp((t - t1) / 0.2), 'wave'); L.cface(c, 'open'); c.g.rotation.y = 0.6; c.g.position.set(-0.6, 0, -1.6); }
    else { const k = L.clamp((t - tWalk) / 2.6); L.cpose(c, 'cheer', t, L.clamp((t - tWalk) / 0.2), 'think'); L.cface(c, 'happy');
      c.g.rotation.y = Math.PI; c.g.position.set(L.lerp(-0.2, 0.0, k), L.hop(t, 0.12, 1), L.lerp(-2.5, -6.1, L.smooth(k))); }
  }
  const E = S[S.length - 1].s0 + 4;
  const keys = L.cutKeys([
    [0.0, [0.0, 1.3, 3.6], [0.1, 1.2, -2.0], [0.0, 1.25, 3.2], [0.1, 1.3, -2.0]],                 // la chica + el EXIT 2026 al fondo
    [sn(1.8), [1.1, 1.0, 2.7], [0.3, 0.95, 0.6], [1.0, 1.05, 2.5], [0.3, 1.0, 0.6]],              // primer plano con su cinta
    [t1, [0.6, 1.6, -0.2], [-1.9, 2.1, -2.2], [0.4, 1.6, -0.4], [-1.9, 2.15, -2.2]],               // el reloj
    [sn(t1 + 1.6), [0.8, 1.1, 0.5], [-0.6, 1.0, -1.6], [0.7, 1.1, 0.3], [-0.6, 1.05, -1.6]],      // ella esperando
    [tOpen, [0.0, 1.2, 1.5], [0.0, 1.5, -6.4], [0.0, 1.3, 0.5], [0.0, 1.6, -6.4]],                 // la puerta se abre: sale por la puerta grande
    [t3 + 0.5, [0.0, 1.5, 0.0], [0.0, 1.6, -6.4]],
  ], E);
  return {update, keys, shake: t => (t < 0.3 ? 0.03 * (1 - t / 0.3) : (t > tOpen && t < tOpen + 0.3 ? 0.04 : 0))};
});
