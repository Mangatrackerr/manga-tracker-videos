// Plató de concurso con focos (3d a ritmo, lote 2027-01-01o): dos amigos en sus atriles, marcador "VS" en medio; cada uno sube su cifra
// (500 / 1000) en carteles que saltan a los pulsos, cortes de cámara secos a ritmo, y un gran "?" porque nadie lo demuestra.
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = L.grad([[0, '#0a0620'], [0.6, '#2a0a4a'], [1, '#5a1a6a']]);
  L.toonLights(scene, {sky: 0x9a8aff, ground: 0x200a30, sun: 0xffffff, sunPos: [0, 9, 6], hemi: 0.8, sunI: 1.4, rim: 0x3affd0});
  // suelo brillante con baldosas
  const tile = L.tex(256, 256, (g, w, h) => { for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { g.fillStyle = (x + y) % 2 ? '#3a1a6a' : '#5a2a8a'; g.fillRect(x * 64, y * 64, 64, 64); } });
  tile.wrapS = tile.wrapT = T3.RepeatWrapping; tile.repeat.set(4, 4);
  const floor = new T3.Mesh(new T3.PlaneGeometry(12, 12), L.toon(0xffffff, {map: tile})); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
  // atriles
  const podium = (x, col, name) => { L.tmesh(scene, new T3.BoxGeometry(0.9, 0.7, 0.6), col, x, 0.35, 0.6, 0.03); L.sign(scene, name, {w: 0.8, h: 0.3, bg: '#ffffff', font: 'bold 130px Arial', x, y: 0.42, z: 0.91}); };
  podium(-0.85, 0xe04a6a, 'ÉL'); podium(0.85, 0x3a8ad0, 'TÚ');
  const a = L.chibi(scene, {hairStyle: 'spiky', hair: 0xf0a030, top: 0xe04a6a, bottom: 0x2a2a3a, eyes: 0x8a3a2a});
  a.g.position.set(-0.85, 0, 0.15); a.g.rotation.y = 0.35;
  const b = L.chibi(scene, {hairStyle: 'short', hair: 0x1a1a2a, top: 0x3a8ad0, bottom: 0x2a2a3a, eyes: 0x2a3a6a, acc: 'headband'});
  b.g.position.set(0.85, 0, 0.15); b.g.rotation.y = -0.35;
  // marcador VS al fondo
  L.tmesh(scene, new T3.BoxGeometry(3.6, 1.6, 0.2), 0x1a1030, 0, 2.5, -1.6, 0.04);
  const vs = L.sign(scene, 'VS', {w: 1.2, h: 0.9, bg: 'rgba(0,0,0,0)', fg: '#ffe14d', font: 'bold 250px Arial', x: 0, y: 2.55, z: -1.45});
  const qtxt = L.sign(scene, '¿QUIÉN HA VISTO MÁS?', {w: 3.3, h: 0.4, bg: '#ff3a6a', fg: '#ffffff', font: 'bold 86px Arial', tw: 1024, th: 130, x: 0, y: 3.55, z: -1.45});
  // focos que barren
  const cones = [-2.5, 2.5].map((x, i) => { const m = new T3.Mesh(new T3.ConeGeometry(0.9, 5, 24, 1, true), new T3.MeshBasicMaterial({color: i ? 0x3affd0 : 0xff6ad0, transparent: true, opacity: 0.08, depthWrite: false, blending: T3.AdditiveBlending, side: T3.DoubleSide})); m.position.set(x, 3.0, -0.5); scene.add(m); return m; });
  // carteles de cifras sobre cada uno
  const sA = L.sign(scene, '500', {w: 1.0, h: 0.5, bg: '#ffd24a', font: 'bold 200px Arial'}); const sB = L.sign(scene, '1000', {w: 1.2, h: 0.5, bg: '#7be08a', font: 'bold 200px Arial'});
  const q = L.qmark(scene, 0, 1.9, 0.6, 1.2);
  const conf = L.particles(scene, 80, {color: 0xffe14d, size: 0.06, box: [5, 4, 2], y0: 0});
  const t1 = S[1].s0, t2 = S[2].s0, l1 = S[1].line, d1 = S[1].ldur, sn = L.snap;
  const tA = sn(l1 + 0.05 * d1), tB = sn(l1 + 0.38 * d1), tQ = sn(l1 + 0.7 * d1);
  function update(t) {
    conf.userData.update(t, -0.6);
    cones.forEach((c, i) => { c.rotation.z = (i ? -1 : 1) * (0.35 + 0.25 * Math.sin(t * 2.4 + i)); });
    vs.scale.setScalar(1 + 0.15 * L.pulse(t, 1, 0.12)); qtxt.visible = false;
    const pop = (g, t0, x) => { const u = t - t0; g.visible = u > 0; g.position.set(x, 1.75 + 0.05 * L.pulse(t, 1, 0.12), 0.2); g.lookAt(L.cam.position); g.scale.setScalar(u > 0 ? L.easeOut(u / 0.2) * (1 + 0.12 * L.pulse(t, 1, 0.1)) : 0.01); };
    pop(sA, tA, -0.85); pop(sB, tB, 0.85);
    q.visible = t > tQ && t < t2 + 1; q.scale.setScalar(t > tQ ? 1.0 * L.easeOut((t - tQ) / 0.25) * (1 + 0.1 * L.pulse(t, 1, 0.1)) : 0.01); q.position.y = 2.0 + L.hop(t, 0.12, 2);
    if (t < t1) { L.cpose(a, 'point', t, L.clamp(t / 0.2), 'idle'); L.cface(a, 'smile'); L.cpose(b, 'shock', t, L.clamp(t / 0.2), 'idle'); L.cface(b, 'open'); }
    else if (t < tB) { L.cpose(a, 'cheer', t, L.clamp((t - tA) / 0.2), 'point'); L.cface(a, 'happy'); a.g.position.y = L.hop(t, 0.1, 1); L.cpose(b, 'think', t, 1, 'shock'); L.cface(b, 'frown'); }
    else if (t < tQ) { L.cpose(b, 'cheer', t, L.clamp((t - tB) / 0.2), 'think'); L.cface(b, 'happy'); b.g.position.y = L.hop(t, 0.1, 1); L.cpose(a, 'shock', t, 1, 'cheer'); L.cface(a, 'open'); a.g.position.y = 0; }
    else { L.cpose(a, 'shrug', t, L.clamp((t - tQ) / 0.2), 'shock'); L.cpose(b, 'shrug', t, L.clamp((t - tQ) / 0.2), 'cheer'); L.cface(a, 'frown'); L.cface(b, 'frown'); a.g.position.y = b.g.position.y = 0; }
  }
  const keys = L.cutKeys([
    [0.0, [0.0, 1.6, 6.2], [0.0, 1.6, 0.0], [0.0, 1.5, 5.6], [0.0, 1.6, 0.0]],           // plató completo: los dos + VS
    [sn(1.2), [-0.3, 1.2, 2.6], [-0.85, 1.0, 0.2], [-0.2, 1.2, 2.3], [-0.85, 1.05, 0.2]],  // él, señalando
    [tA - 0.002 > sn(1.2) ? tA : sn(1.3), [-0.2, 1.3, 3.0], [-0.85, 1.3, 0.2], [-0.5, 1.2, 2.7], [-0.85, 1.35, 0.2]],   // él: 500
    [tB, [0.3, 1.3, 3.0], [0.85, 1.3, 0.2], [0.5, 1.2, 2.7], [0.85, 1.35, 0.2]],             // tú: 1000
    [tQ, [0.0, 1.5, 5.6], [0.0, 1.5, 0.2], [0.0, 1.5, 5.0], [0.0, 1.6, 0.2]],             // los dos y el ?
    [t2 + 1.5, [0.0, 2.0, 6.5], [0.0, 1.8, -0.5]],
  ], S[S.length - 1].s0 + 4);
  return {update, keys, shake: t => (t < 0.3 ? 0.03 * (1 - t / 0.3) : 0)};
});
