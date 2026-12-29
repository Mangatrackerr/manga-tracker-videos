// Kotatsu de Año Nuevo: chica chibi bajo la manta, mandarinas, fuegos artificiales por la ventana, tele con EP. 1 y caja "PARA LUEGO".
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = new T3.Color(0x0d0b22);
  L.toonLights(scene, {sky: 0xb0b8ff, ground: 0x4a3040, sun: 0xffe2c0, sunPos: [3, 6, 5], hemi: 1.0, sunI: 1.5, rim: 0xff9a5a});
  const lamp = new T3.PointLight(0xffb070, 30, 6); lamp.position.set(0, 1.6, 0.6); scene.add(lamp);
  // habitación
  L.tmesh(scene, new T3.BoxGeometry(10, 0.1, 8), 0xc9b47a, 0, -0.05, 0, 0);                 // tatami
  for (let i = -4; i <= 4; i += 1.6) L.mesh(scene, new T3.BoxGeometry(0.03, 0.002, 8), L.mat(0x8a7a50), i, 0.001, 0, false);
  L.tmesh(scene, new T3.BoxGeometry(10, 5, 0.2), 0xe8dcc0, 0, 2.5, -2.2, 0);                // pared del fondo
  L.tmesh(scene, new T3.BoxGeometry(0.2, 5, 8), 0xdccfae, -3.6, 2.5, 0, 0);                 // pared izq
  // ventana con cielo de noche
  const sky = L.grad([[0, '#05041a'], [0.6, '#1a1450'], [1, '#3a2a7a']]);
  const win = new T3.Mesh(new T3.PlaneGeometry(3.2, 2.0), new T3.MeshBasicMaterial({map: sky})); win.position.set(0.6, 2.2, -2.09); scene.add(win);
  for (const [w, h, x, y] of [[3.4, 0.12, 0.6, 3.25], [3.4, 0.12, 0.6, 1.15], [0.12, 2.2, -1.05, 2.2], [0.12, 2.2, 2.25, 2.2], [0.06, 2.0, 0.6, 2.2], [3.2, 0.06, 0.6, 2.2]])
    L.tmesh(scene, new T3.BoxGeometry(w, h, 0.05), 0x7a5a3a, x, y, -2.02, 0.02);
  // estrellas + fuegos artificiales detrás del cristal
  for (let i = 0; i < 40; i++) L.mesh(scene, new T3.SphereGeometry(0.012, 6, 4), new T3.MeshBasicMaterial({color: 0xffffff}), -0.9 + L.rnd() * 3, 1.3 + L.rnd() * 1.8, -2.075, false);
  const fw = [];
  const fcol = [0xffd24a, 0xff5a8a, 0x5ad0ff, 0x9aff6a, 0xff9a3a];
  for (let k = 0; k < 5; k++) {
    const n = 36, pos = new Float32Array(n * 3), geo = new T3.BufferGeometry(); geo.setAttribute('position', new T3.BufferAttribute(pos, 3));
    const p = new T3.Points(geo, new T3.PointsMaterial({color: fcol[k], size: 0.07, transparent: true})); scene.add(p);
    fw.push({p, pos, n, c: [-0.5 + (k * 0.71) % 2.4, 2.2 + (k % 3) * 0.3, -2.06], t0: k * 0.55, per: 2.6});
  }
  // calendario 1 ENE en la pared
  L.tmesh(scene, new T3.BoxGeometry(0.7, 0.85, 0.04), 0xffffff, -2.3, 2.3, -2.1, 0.02);
  L.sign(scene, '1 ENE', {w: 0.6, h: 0.5, bg: '#ffffff', fg: '#e23b4e', font: 'bold 150px Arial', x: -2.3, y: 2.2, z: -2.07});
  L.tmesh(scene, new T3.BoxGeometry(0.7, 0.18, 0.05), 0xe23b4e, -2.3, 2.65, -2.08, 0.02);
  // kotatsu
  const kot = new T3.Group(); kot.position.set(0, 0, 0.75); scene.add(kot);
  L.tmesh(kot, new T3.BoxGeometry(1.9, 0.22, 1.5), 0xd04a5a, 0, 0.12, 0, 0.04).userData.m.geometry.translate(0, 0, 0); // manta
  L.tmesh(kot, new T3.BoxGeometry(2.1, 0.06, 1.7), 0xb07a4a, 0, 0.26, 0, 0.03);            // tablero
  for (let i = 0; i < 6; i++) L.mesh(kot, new T3.BoxGeometry(1.92, 0.012, 0.05), L.mat(0xf2e2b0), 0, 0.12 + (i % 2) * 0.05, -0.7 + i * 0.28, false);
  // bol de mandarinas
  L.tmesh(kot, new T3.SphereGeometry(0.28, 20, 12, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), 0x3a6ad0, 0.45, 0.5, 0.1, 0.03);
  const mand = [];
  for (const [x, y, z] of [[0.38, 0.43, 0.05], [0.55, 0.43, 0.15], [0.45, 0.56, 0.12], [0.33, 0.44, 0.2]]) {
    const m = L.tmesh(kot, new T3.SphereGeometry(0.1, 16, 12), 0xff8a1a, x, y, z, 0.025); m.scale.set(1, 0.85, 1);
    L.tmesh(m, new T3.ConeGeometry(0.03, 0.06, 5), 0x3aa04a, 0, 0.09, 0, 0.01); mand.push(m);
  }
  // taza humeante
  L.tmesh(kot, new T3.CylinderGeometry(0.09, 0.08, 0.16, 16), 0xffffff, -0.5, 0.37, 0.2, 0.025);
  const steam = L.particles(kot, 14, {color: 0xffffff, size: 0.04, box: [0.12, 0.5, 0.12], y0: 0.47}); steam.position.set(-0.5, 0, 0.2);
  // chica chibi (sentada detrás del kotatsu)
  const c = L.chibi(scene, {hairStyle: 'buns', hair: 0x2a140a, top: 0xd8344a, bottom: 0x2a2a44, eyes: 0x6a3a2a, girl: true, scale: 1.15});
  c.g.position.set(0, 0.08, -0.15);
  // tele + caja PARA LUEGO a la derecha
  const tv = new T3.Group(); tv.position.set(2.3, 0, -0.6); tv.rotation.y = -0.6; scene.add(tv);
  L.tmesh(tv, new T3.BoxGeometry(0.9, 0.5, 0.5), 0x6a4a30, 0, 0.25, 0, 0.03);
  L.tmesh(tv, new T3.BoxGeometry(1.3, 0.85, 0.12), 0x1a1a24, 0, 0.95, 0, 0.03);
  const scrOff = new T3.MeshBasicMaterial({color: 0x0a0a14}); const scrOn = new T3.MeshBasicMaterial({map: L.label('EP. 1', {w: 512, h: 320, bg: '#2a6af0', fg: '#ffffff', font: 'bold 170px Arial', radius: 10})});
  const scr = new T3.Mesh(new T3.PlaneGeometry(1.15, 0.7), scrOff); scr.position.set(0, 0.95, 0.065); tv.add(scr);
  const box = new T3.Group(); box.position.set(1.6, 0, 0.6); box.rotation.y = -0.3; scene.add(box);
  L.tmesh(box, new T3.BoxGeometry(0.75, 0.55, 0.55), 0xc49a5a, 0, 0.28, 0, 0.03);
  L.sign(box, 'PARA LUEGO', {w: 0.66, h: 0.2, bg: '#f4e4c0', fg: '#3a2a1a', font: 'bold 70px Arial', x: 0, y: 0.32, z: 0.28, tw: 512, th: 150});
  const web = new T3.Group(); web.position.set(0.37, 0.55, 0.28); box.add(web);
  for (let a = 0; a < 5; a++) { const r = new T3.Mesh(new T3.CylinderGeometry(0.004, 0.004, 0.35), new T3.MeshBasicMaterial({color: 0xeeeeee})); r.rotation.z = Math.PI / 2 + a * 0.32; r.position.set(-Math.cos(a * 0.32) * 0.12, -Math.sin(a * 0.32) * 0.12, 0); web.add(r); }

  const t1 = S[1].s0, t2 = S[2].s0, t3 = S[3].s0;
  function update(t) {
    // fuegos: explosión que crece y cae
    fw.forEach(f => { const u = ((t + 10 - f.t0) % f.per) / f.per, r = 0.05 + L.easeOut(u / 0.5) * 0.55;
      for (let i = 0; i < f.n; i++) { const a = i / f.n * Math.PI * 2, b = (i % 3) * 0.4; f.pos[i * 3] = f.c[0] + Math.cos(a) * r * Math.cos(b); f.pos[i * 3 + 1] = f.c[1] + Math.sin(a) * r - u * u * 0.4; f.pos[i * 3 + 2] = f.c[2]; }
      f.p.geometry.attributes.position.needsUpdate = true; f.p.material.opacity = u < 0.7 ? 1 : 1 - (u - 0.7) / 0.3; f.p.visible = u > 0.04; });
    steam.userData.update(t, 0.25);
    // chica: saluda con los brazos arriba (gancho) → feliz con la manta → señala la tele → coge el móvil
    if (t < t1) { L.cpose(c, 'cheer', t, L.clamp(t / 0.3), 'sit'); L.cface(c, 'open'); }
    else if (t < t2) { L.cpose(c, 'present', t, L.clamp((t - t1) / 0.4), 'cheer'); L.cface(c, 'happy'); }
    else if (t < t3) { L.cpose(c, 'point', t, L.clamp((t - t2) / 0.4), 'present'); L.cface(c, 'smile'); c.g.rotation.y = -0.5 * L.smooth((t - t2) / 0.5); }
    else { L.cpose(c, 'phone', t, L.clamp((t - t3) / 0.4), 'point'); L.cface(c, 'smile'); c.g.rotation.y = -0.5 * (1 - L.smooth((t - t3) / 0.5)); }
    c.root.position.y = 0.0; c.legs.forEach(l => { l.visible = false; });
    // mandarinas que botan al nombrarlas
    mand.forEach((m, i) => { const u = t - (S[1].line + 0.45 * S[1].ldur) - i * 0.12; m.position.y = [0.43, 0.43, 0.56, 0.44][i] + (u > 0 && u < 0.5 ? Math.sin(u / 0.5 * Math.PI) * 0.25 : 0); });
    scr.material = t > S[2].line + 0.35 * S[2].ldur ? scrOn : scrOff;
    lamp.intensity = 26 + 4 * Math.sin(t * 2);
  }
  const keys = [
    [0.0, [0.2, 1.4, 3.0], [0.3, 1.5, -0.6]],
    [0.6, [0.0, 1.7, 4.6], [0.3, 1.5, -0.8]],
    [t1 - 0.05, [-0.4, 1.8, 4.9], [0.3, 1.5, -0.8]],
    [t1 + 0.35, [1.0, 1.4, 3.2], [0.2, 0.8, 0.2]],
    [t2 - 0.05, [1.2, 1.5, 3.0], [0.2, 0.8, 0.2]],
    [t2 + 0.4, [-0.2, 1.6, 3.8], [1.8, 0.8, -0.2]],
    [t3 - 0.05, [0.0, 1.7, 3.9], [1.8, 0.8, -0.2]],
    [t3 + 0.5, [-0.8, 1.9, 4.6], [0.2, 1.1, 0]],
  ];
  const orbit = (dt, k) => { const a = Math.atan2(k[1][2], k[1][0]) - dt * 0.08, r = Math.hypot(k[1][0], k[1][2]); return [[Math.cos(a) * r, k[1][1], Math.sin(a) * r], k[2]]; };
  return {update, keys, orbit, shake: t => (t < 0.45) ? 0.04 * (1 - t / 0.45) : 0};
});
