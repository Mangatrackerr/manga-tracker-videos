// Personajes 3D estilo CHIBI con sombreado toon + contorno (30/12/2026, Xavi: "fondo 3D y personajes 3D").
// Estilo que imita el 3D anime/cel-shading de los vídeos que se viralizan (cabeza grande, ojos enormes, colores planos, borde negro).
// Uso: const c = L.chibi(scene, {skin, hair, hairStyle:'spiky'|'bob'|'buns'|'long'|'short', top, bottom, shoe, eyes, girl});
//      L.cpose(c, 'idle'|'wave'|'point'|'cheer'|'shock'|'think'|'phone'|'sit', t, k)  (k = mezcla 0..1 con la pose anterior)
//      L.cface(c, 'smile'|'open'|'frown'|'happy'|'blush')
(() => {
  const L = V3D.L, T3 = THREE;
  // rampa de 3 tonos para el sombreado toon
  const ramp = (() => { const d = new Uint8Array([90, 90, 90, 255, 180, 180, 180, 255, 255, 255, 255, 255]); const t = new T3.DataTexture(d, 3, 1, T3.RGBAFormat); t.minFilter = t.magFilter = T3.NearestFilter; t.needsUpdate = true; return t; })();
  L.toon = (c, o = {}) => new T3.MeshToonMaterial(Object.assign({color: c, gradientMap: ramp}, o));
  const OUT = new T3.MeshBasicMaterial({color: 0x120c18, side: T3.BackSide});
  // malla toon + contorno (casco invertido un poco más grande)
  L.tmesh = (parent, geo, c, x = 0, y = 0, z = 0, line = 0.035, mat = null) => {
    const g = new T3.Group(); g.position.set(x, y, z); parent.add(g);
    const m = new T3.Mesh(geo, mat || L.toon(c)); m.castShadow = true; m.receiveShadow = true; g.add(m);
    if (line > 0) { const o = new T3.Mesh(geo, OUT); const bb = new T3.Box3().setFromObject(m), s = bb.getSize(new T3.Vector3()); o.scale.set(1 + line / Math.max(0.05, s.x), 1 + line / Math.max(0.05, s.y), 1 + line / Math.max(0.05, s.z)); g.add(o); }
    g.userData.m = m; return g;
  };
  // luces "anime": hemisférica + sol con sombra + contraluz de color
  L.toonLights = (scene, {sky = 0xbfd4ff, ground = 0x40304a, sun = 0xfff1dd, rim = 0x9a7aff, sunPos = [4, 9, 6], hemi = 1.0, sunI = 1.7} = {}) => {
    if (L.R) { L.R.toneMapping = T3.NoToneMapping; }
    scene.add(new T3.HemisphereLight(sky, ground, hemi));
    const d = new T3.DirectionalLight(sun, sunI); d.position.set(...sunPos); d.castShadow = true; d.shadow.mapSize.set(2048, 2048);
    const sc = d.shadow.camera; sc.left = sc.bottom = -8; sc.right = sc.top = 8; sc.near = 0.5; sc.far = 40; d.shadow.bias = -0.0005; scene.add(d);
    const r = new T3.DirectionalLight(rim, 1.4); r.position.set(-5, 4, -6); scene.add(r); return d;
  };

  L.chibi = (parent, o = {}) => {
    const {skin = 0xf2c09a, hair = 0x2a1f3a, hairStyle = 'short', top = 0x7b3fe4, bottom = 0x2c3a66, shoe = 0xffffff, eyes = 0x3a2a7a, girl = false, scale = 1, acc = null} = o;
    const c = {g: new T3.Group(), parts: {}}; c.g.scale.setScalar(scale); parent.add(c.g);
    const root = new T3.Group(); c.g.add(root); c.root = root;
    // piernas cortas
    c.legs = [-0.1, 0.1].map(sx => { const lg = new T3.Group(); lg.position.set(sx, 0.36, 0); root.add(lg);
      L.tmesh(lg, new T3.CapsuleGeometry(0.075, 0.18, 6, 12), bottom, 0, -0.14, 0, 0.03);
      L.tmesh(lg, new T3.SphereGeometry(0.095, 14, 10, 0, Math.PI * 2, 0, Math.PI / 2), shoe, 0, -0.3, 0.03, 0.03).scale.set(1, 0.8, 1.35); return lg; });
    // cuerpo (jersey/uniforme) + falda opcional
    const body = new T3.Group(); body.position.y = 0.5; root.add(body); c.body = body;
    L.tmesh(body, new T3.CapsuleGeometry(0.17, 0.16, 8, 16), top, 0, 0.02, 0);
    if (girl) L.tmesh(body, new T3.ConeGeometry(0.25, 0.2, 16, 1, true), bottom, 0, -0.12, 0, 0.03);
    // brazos
    c.arms = [-1, 1].map(sx => { const a = new T3.Group(); a.position.set(sx * 0.19, 0.12, 0); body.add(a);
      L.tmesh(a, new T3.CapsuleGeometry(0.055, 0.16, 6, 10), top, 0, -0.12, 0, 0.03);
      L.tmesh(a, new T3.SphereGeometry(0.06, 12, 10), skin, 0, -0.25, 0, 0.03); return a; });
    // móvil en la mano derecha (oculto)
    const ph = L.tmesh(c.arms[1], new T3.BoxGeometry(0.09, 0.16, 0.015), 0x1a1424, 0.0, -0.29, 0.05, 0.02); ph.visible = false; c.phone = ph;
    const scr = new T3.Mesh(new T3.PlaneGeometry(0.075, 0.14), new T3.MeshBasicMaterial({color: 0x9fd0ff})); scr.position.set(0, 0, 0.009); ph.add(scr);
    // cabeza grande
    const head = new T3.Group(); head.position.y = 0.95; root.add(head); c.head = head;
    L.tmesh(head, new T3.SphereGeometry(0.36, 32, 24), skin, 0, 0, 0, 0.04).scale.set(1.05, 0.95, 0.95);
    // ojos grandes (blanco + iris + brillo) pegados a la cara
    c.eyes = [-0.13, 0.13].map(sx => { const e = new T3.Group(); e.position.set(sx, -0.02, 0.325); e.rotation.y = sx * 0.9; head.add(e);
      const w = new T3.Mesh(new T3.CircleGeometry(0.085, 24), new T3.MeshBasicMaterial({color: 0xffffff})); w.scale.set(0.85, 1.15, 1); e.add(w);
      const ir = new T3.Mesh(new T3.CircleGeometry(0.066, 24), new T3.MeshBasicMaterial({color: eyes})); ir.position.z = 0.002; ir.scale.set(0.85, 1.15, 1); e.add(ir);
      const pu = new T3.Mesh(new T3.CircleGeometry(0.03, 16), new T3.MeshBasicMaterial({color: 0x0c0814})); pu.position.z = 0.004; e.add(pu);
      const hl = new T3.Mesh(new T3.CircleGeometry(0.022, 12), new T3.MeshBasicMaterial({color: 0xffffff})); hl.position.set(0.025, 0.04, 0.006); e.add(hl);
      const lid = new T3.Mesh(new T3.RingGeometry(0.06, 0.08, 20, 1, 0, Math.PI), new T3.MeshBasicMaterial({color: 0x120c18})); lid.position.set(0, 0.0, 0.008); lid.visible = false; e.add(lid);
      e.userData = {w, ir, pu, hl, lid}; return e; });
    // boca: varias formas, se enseña una
    const mouthG = new T3.Group(); mouthG.position.set(0, -0.17, 0.335); head.add(mouthG); const mk = new T3.MeshBasicMaterial({color: 0x5a1a2a});
    c.mouths = {
      smile: new T3.Mesh(new T3.TorusGeometry(0.045, 0.011, 6, 16, Math.PI), mk),
      open: new T3.Mesh(new T3.CircleGeometry(0.045, 20), mk),
      frown: new T3.Mesh(new T3.TorusGeometry(0.04, 0.011, 6, 16, Math.PI), mk),
    };
    c.mouths.smile.rotation.z = Math.PI; c.mouths.open.scale.set(0.9, 1.2, 1); c.mouths.frown.position.y = -0.03;
    Object.values(c.mouths).forEach(m => { m.visible = false; mouthG.add(m); }); c.mouths.smile.visible = true;
    // coloretes
    c.blush = [-0.2, 0.2].map(sx => { const b = new T3.Mesh(new T3.CircleGeometry(0.05, 16), new T3.MeshBasicMaterial({color: 0xff7a9a, transparent: true, opacity: 0.55})); b.position.set(sx, -0.13, 0.3); b.rotation.y = sx * 1.6; b.scale.set(1.3, 0.7, 1); head.add(b); return b; });
    // pelo
    const hm = L.toon(hair), cap = new T3.SphereGeometry(0.385, 32, 24, 0, Math.PI * 2, 0, Math.PI * 0.52);
    L.tmesh(head, cap, hair, 0, 0.07, -0.03, 0.04, hm).rotation.x = -0.5;
    if (hairStyle === 'spiky') {
      for (let i = 0; i < 9; i++) { const a = -1.2 + i * 0.3, sp = L.tmesh(head, new T3.ConeGeometry(0.11, 0.34, 8), hair, Math.sin(a) * 0.3, 0.3 + Math.cos(a * 1.4) * 0.05, Math.cos(a) * 0.12 - 0.05, 0.03, hm); sp.rotation.z = -a * 0.7; sp.rotation.x = -0.4; c.parts['spike' + i] = sp; }
      for (let i = 0; i < 4; i++) { const sp = L.tmesh(head, new T3.ConeGeometry(0.07, 0.2, 6), hair, -0.18 + i * 0.12, 0.22, 0.28, 0.025, hm); sp.rotation.x = 2.3; sp.rotation.z = (i - 1.5) * 0.25; }
    } else {
      for (let i = 0; i < 5; i++) { const f = L.tmesh(head, new T3.SphereGeometry(0.1, 12, 10), hair, -0.22 + i * 0.11, 0.2 - Math.abs(i - 2) * 0.02, 0.27, 0.025, hm); f.scale.set(0.9, 0.7, 0.6); }
      if (hairStyle === 'bob' || hairStyle === 'long') for (const sx of [-1, 1]) { const s = L.tmesh(head, new T3.CapsuleGeometry(0.1, hairStyle === 'long' ? 0.55 : 0.22, 6, 12), hair, sx * 0.33, hairStyle === 'long' ? -0.3 : -0.12, -0.02, 0.03, hm); }
      if (hairStyle === 'long') L.tmesh(head, new T3.CapsuleGeometry(0.28, 0.4, 8, 16), hair, 0, -0.35, -0.18, 0.03, hm).scale.set(1, 1, 0.5);
      if (hairStyle === 'buns') for (const sx of [-1, 1]) L.tmesh(head, new T3.SphereGeometry(0.15, 16, 12), hair, sx * 0.3, 0.3, -0.05, 0.03, hm);
    }
    if (acc === 'headband') L.tmesh(head, new T3.TorusGeometry(0.37, 0.03, 8, 32), 0xe23b4e, 0, 0.12, 0, 0.02).rotation.x = Math.PI / 2 - 0.25;
    if (acc === 'apron') L.tmesh(body, new T3.BoxGeometry(0.28, 0.3, 0.03), 0x4aa070, 0, -0.04, 0.16, 0.02);
    c.pose = 'idle'; c.face = 'smile'; return c;
  };

  const POSES = { // [brazoIzq rot (x,z), brazoDer rot (x,z)]
    idle: [[0, -0.2], [0, 0.2]], wave: [[0, -0.2], [0, 2.6]], point: [[0, -0.2], [-1.5, 0.3]], cheer: [[0, -2.7], [0, 2.7]],
    shock: [[-0.6, -2.2], [-0.6, 2.2]], think: [[0, -0.2], [-2.3, 0.9]], phone: [[0, -0.2], [-1.3, 0.5]], sit: [[-0.6, -0.2], [-0.6, 0.2]],
    present: [[-0.9, -0.9], [-0.9, 0.9]], shrug: [[-0.3, -1.3], [-0.3, 1.3]],
  };
  L.cpose = (c, name, t = 0, k = 1, prev = 'idle') => {
    const A = POSES[prev] || POSES.idle, B = POSES[name] || POSES.idle, m = (a, b) => a + (b - a) * L.smooth(k);
    c.arms[0].rotation.set(m(A[0][0], B[0][0]), 0, m(A[0][1], B[0][1])); c.arms[1].rotation.set(m(A[1][0], B[1][0]), 0, m(A[1][1], B[1][1]));
    if (name === 'wave') c.arms[1].rotation.z += Math.sin(t * 9) * 0.35 * L.smooth(k);
    if (name === 'cheer') { c.arms[0].rotation.z += Math.sin(t * 10) * 0.15; c.arms[1].rotation.z -= Math.sin(t * 10) * 0.15; }
    c.phone.visible = (name === 'phone' && k > 0.5) || (prev === 'phone' && k < 0.5);
    const sit = name === 'sit' ? L.smooth(k) : (prev === 'sit' ? 1 - L.smooth(k) : 0);
    c.legs.forEach(l => { l.rotation.x = -1.4 * sit; }); c.root.position.y = -0.18 * sit;
    // respiración / rebote "anime"
    const bob = name === 'cheer' ? Math.abs(Math.sin(t * 10)) * 0.08 : (name === 'shock' ? 0 : Math.sin(t * 3) * 0.012);
    c.body.position.y = 0.5 + bob; c.head.position.y = 0.95 + bob * 1.2; c.head.rotation.z = name === 'think' ? 0.18 : Math.sin(t * 1.7) * 0.04;
    c.head.rotation.x = name === 'phone' ? 0.25 : 0;
    // parpadeo
    const bl = ((t + c.g.id * 0.37) % 3.1) < 0.1; c.eyes.forEach(e => { e.scale.y = bl ? 0.1 : (c.face === 'happy' ? 0.15 : 1); });
  };
  L.cface = (c, f) => {
    c.face = f; Object.entries(c.mouths).forEach(([k, m]) => { m.visible = (k === (f === 'happy' || f === 'blush' ? 'smile' : f)); });
    c.eyes.forEach(e => { e.userData.lid.visible = f === 'happy'; e.userData.ir.visible = e.userData.pu.visible = e.userData.hl.visible = e.userData.w.visible = f !== 'happy'; });
    c.blush.forEach(b => { b.material.opacity = f === 'blush' ? 0.95 : 0.45; b.scale.set(f === 'blush' ? 1.7 : 1.3, f === 'blush' ? 1.0 : 0.7, 1); });
  };
  // cartel 3D con texto (doble plano para que no salga en espejo por detrás)
  L.sign = (parent, txt, {w = 2, h = 0.8, bg = '#ffd24a', fg = '#1a1030', font = 'bold 150px Arial', x = 0, y = 0, z = 0, tw = 768, th = 300} = {}) => {
    const g = new T3.Group(); g.position.set(x, y, z); parent.add(g);
    const t = L.label(txt, {w: tw, h: th, bg, fg, font});
    const a = new T3.Mesh(new T3.PlaneGeometry(w, h), new T3.MeshBasicMaterial({map: t, transparent: true})); g.add(a);
    const b = a.clone(); b.rotation.y = Math.PI; g.add(b); return g;
  };
  // partículas simples (puntos que suben / caen)
  L.particles = (parent, n, {color = 0xffffff, size = 0.05, box = [6, 4, 6], y0 = 0} = {}) => {
    const pos = new Float32Array(n * 3), seed = [];
    for (let i = 0; i < n; i++) { seed.push([L.rnd() * box[0] - box[0] / 2, L.rnd() * box[1] + y0, L.rnd() * box[2] - box[2] / 2, L.rnd()]); }
    const geo = new T3.BufferGeometry(); geo.setAttribute('position', new T3.BufferAttribute(pos, 3));
    const pts = new T3.Points(geo, new T3.PointsMaterial({color, size, transparent: true, opacity: 0.9, depthWrite: false})); parent.add(pts);
    pts.userData.update = (t, vy = 0.3) => { for (let i = 0; i < n; i++) { const s = seed[i]; pos[i * 3] = s[0] + Math.sin(t + s[3] * 6) * 0.1; pos[i * 3 + 1] = y0 + ((s[1] - y0 + t * vy * (0.5 + s[3])) % box[1] + box[1]) % box[1]; pos[i * 3 + 2] = s[2]; } geo.attributes.position.needsUpdate = true; };
    return pts;
  };
})();
