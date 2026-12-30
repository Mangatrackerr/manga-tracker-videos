// Habitación árabe de noche: lámpara mágica sobre un cojín → sale un GENIO chibi azul con humo y chispas; el chico flipa.
// Tarjetas de deseos que giran (¿TEMPORADA 2? / ¿BORRAR MEMORIA?) y portal de luz "¡CONCEDIDO!". Edit a ritmo (pulsos, cortes y saltos).
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = new T3.Color(0x1a1238);
  L.toonLights(scene, {sky: 0xb0a0ff, ground: 0x3a2040, sun: 0xffe0b0, sunPos: [3, 8, 5], hemi: 1.0, sunI: 1.2, rim: 0x5ad0ff});
  L.tmesh(scene, new T3.BoxGeometry(14, 0.1, 12), 0x6a3a5a, 0, -0.05, 0, 0);
  L.tmesh(scene, new T3.BoxGeometry(14, 6, 0.2), 0x3a2a6a, 0, 3, -3.2, 0);
  L.tmesh(scene, new T3.CylinderGeometry(2.2, 2.2, 0.02, 8), 0xc04a4a, 0, 0.01, 0, 0);   // alfombra
  // ventana en arco con luna
  const moon = new T3.Mesh(new T3.CircleGeometry(0.35, 32), new T3.MeshBasicMaterial({color: 0xfff4c0})); moon.position.set(-2.2, 3.1, -3.05); scene.add(moon);
  // cojines de colores
  [[1.8, 0xffd24a], [-1.9, 0x4ac0a0], [2.4, 0xb07bff]].forEach(([x, col], i) => L.tmesh(scene, new T3.SphereGeometry(0.4, 16, 12), col, x, 0.2, -1.6 + i * 0.4, 0.03).scale.set(1.2, 0.5, 1));
  // cojín + lámpara
  L.tmesh(scene, new T3.BoxGeometry(0.9, 0.2, 0.9), 0x7b3fe4, 0, 0.1, -0.6, 0.03);
  const lamp = new T3.Group(); lamp.position.set(0, 0.25, -0.6); scene.add(lamp);
  L.tmesh(lamp, new T3.SphereGeometry(0.2, 18, 12), 0xffc23a, 0, 0.12, 0, 0.025).scale.set(1.4, 0.7, 1);
  L.tmesh(lamp, new T3.CylinderGeometry(0.03, 0.07, 0.3, 10), 0xffc23a, 0.32, 0.17, 0, 0.02).rotation.z = -1.1;
  L.tmesh(lamp, new T3.TorusGeometry(0.08, 0.025, 8, 16), 0xffc23a, -0.3, 0.15, 0, 0.02);
  L.tmesh(lamp, new T3.ConeGeometry(0.07, 0.12, 10), 0xffc23a, 0, 0.3, 0, 0.02);
  // humo + genio
  const smoke = []; for (let i = 0; i < 7; i++) { const m = L.tmesh(scene, new T3.SphereGeometry(0.16 + i * 0.04, 14, 10), 0x6ac0ff, 0, 0, 0, 0.02); smoke.push(m); }
  const gen = L.chibi(scene, {hairStyle: 'short', hair: 0x101828, top: 0x3a8aff, bottom: 0x3a8aff, skin: 0x5ab0ff, eyes: 0x2a1a5a, scale: 1.5});
  gen.legs.forEach(l => { l.visible = false; });
  L.tmesh(gen.head, new T3.ConeGeometry(0.1, 0.35, 10), 0x101828, 0, 0.48, -0.05, 0.03);                // moño
  L.tmesh(gen.body, new T3.TorusGeometry(0.17, 0.03, 8, 20), 0xffc23a, 0, -0.12, 0, 0.02).rotation.x = Math.PI / 2; // cinturón dorado
  const tail = L.tmesh(gen.body, new T3.ConeGeometry(0.17, 0.6, 14), 0x6ac0ff, 0, -0.42, 0, 0.03); tail.rotation.x = Math.PI;
  const glow = new T3.PointLight(0x7ad0ff, 0, 5); scene.add(glow);
  const spark = L.particles(scene, 90, {color: 0xffe14d, size: 0.06, box: [2.4, 2.6, 2.0], y0: 0.4}); spark.position.z = -0.6;
  // chico
  const c = L.chibi(scene, {hairStyle: 'spiky', hair: 0xff8a2a, top: 0xe23b4e, bottom: 0x2a2a4a, eyes: 0x2a5ab0, scale: 1.0});
  c.g.position.set(0.0, 0, 1.0); c.g.rotation.y = Math.PI;
  // tarjetas de deseos
  const cards = [['¿TEMPORADA 2?', '#ffd24a'], ['¿BORRAR MEMORIA?', '#ff7aa0'], ['¿ISEKAI?', '#7be08a']].map(([t, bg], i) => {
    const g = L.sign(scene, t, {w: 1.3, h: 0.45, bg, font: 'bold 82px Arial', tw: 768, th: 260}); g.userData.i = i; return g; });
  // portal de luz (escena 2)
  const portal = new T3.Group(); portal.position.set(0, 1.5, -0.6); scene.add(portal);
  const ring = L.tmesh(portal, new T3.TorusGeometry(0.9, 0.08, 12, 48), 0xffe14d, 0, 0, 0, 0.03);
  const disc = new T3.Mesh(new T3.CircleGeometry(0.86, 48), new T3.MeshBasicMaterial({map: L.grad([[0, '#ffffff'], [0.5, '#b07bff'], [1, '#3a2a8a']]), transparent: true, opacity: 0.85})); portal.add(disc);
  const t1 = S[1].s0, t2 = S[2].s0, t3 = S[3].s0, B = L.bt();
  function update(t) {
    const out = L.easeOut((t + 0.35) / 0.6);  // el genio ya está saliendo en el fotograma 0
    smoke.forEach((m, i) => { const k = i / 6; m.position.set(0.3 + Math.sin(t * 3 + i) * 0.08 * k, 0.55 + k * 1.0 * out, -0.6 + Math.cos(t * 2 + i) * 0.05); m.scale.setScalar(out * (0.8 + 0.2 * Math.sin(t * 5 + i))); });
    gen.g.position.set(0.25, 1.15 * out + 0.6 + 0.08 * Math.sin(t * 2.2), -0.65); gen.g.scale.setScalar(1.5 * out);
    glow.position.set(0.2, 1.8, -0.2); glow.intensity = 6 + 10 * L.pulse(t, 1, 0.15);
    spark.userData.update(t, 0.5);
    if (t < t1) { L.cpose(gen, 'cheer', t, 1, 'cheer'); L.cface(gen, 'happy'); }
    else if (t < t2) { L.cpose(gen, 'present', t, L.clamp((t - t1) / 0.3), 'cheer'); L.cface(gen, 'smile'); }
    else { L.cpose(gen, 'point', t, L.clamp((t - t2) / 0.3), 'present'); L.cface(gen, 'open'); }
    if (t < t1) { L.cpose(c, 'shock', t, L.clamp(t / 0.15), 'idle'); L.cface(c, 'open'); c.g.position.y = 0; }
    else if (t < t2) { L.cpose(c, 'think', t, L.clamp((t - t1) / 0.3), 'shock'); L.cface(c, 'smile'); c.g.position.y = 0; }
    else { L.cpose(c, 'cheer', t, L.clamp((t - t2) / 0.2), 'think'); L.cface(c, 'happy'); c.g.position.y = L.hop(t, 0.18, 1); }
    cards.forEach(g => { const i = g.userData.i, u = t - t1 - i * B * 2; g.visible = u > 0 && t < t2 + 0.2;
      const a = i * 2.1 + t * 0.8; g.position.set(0.25 + Math.cos(a) * 1.2, 2.3 + 0.35 * i + 0.08 * Math.sin(t * 3 + i), -0.65 + Math.sin(a) * 0.6);
      g.lookAt(L.cam.position); g.scale.setScalar(L.easeOut(u / 0.3) * (1 + 0.1 * L.pulse(t, 1, 0.1))); });
    const pk = L.easeOut((t - t2 - 0.6) / 0.5); portal.visible = t > t2 + 0.6; portal.scale.setScalar(Math.max(0.001, pk) * (1 + 0.06 * L.pulse(t, 1, 0.12)));
    portal.position.set(-1.3, 1.5, -0.4); portal.lookAt(L.cam.position); disc.rotation.z = t * 2; ring.rotation.z = -t;
  }
  const sn = L.snap;
  const keys = L.cutKeys([
    [0.0, [1.7, 2.0, 4.8], [0.1, 1.7, -0.6], [1.5, 2.0, 4.3], [0.1, 1.8, -0.6]],            // detrás del chico: el genio sale de la lámpara
    [sn(1.5), [2.3, 1.0, 2.0], [0.25, 2.3, -0.65], [2.1, 0.95, 1.8], [0.25, 2.4, -0.65]],   // contrapicado del genio
    [sn(t1), [-1.3, 1.45, -1.6], [0.0, 1.2, 1.0], [-1.15, 1.45, -1.4], [0.0, 1.2, 1.0]],        // de frente: el chico pensando
    [sn(t1 + 1.8), [2.6, 2.6, 3.0], [0.2, 2.0, -0.6], [2.3, 2.5, 3.3], [0.2, 2.0, -0.6]],    // general con las tarjetas
    [sn(t2), [-1.6, 1.8, 4.6], [-0.5, 1.3, 0.3], [-1.4, 1.7, 4.3], [-0.5, 1.3, 0.3]],      // portal + salto
    [sn(t3 - 0.1), [1.0, 2.4, 4.6], [0.0, 1.5, -0.5]],
  ], S[S.length - 1].s0 + 4);
  return {update, keys, shake: t => (t < 0.4 ? 0.04 * (1 - t / 0.4) : 0)};
});
