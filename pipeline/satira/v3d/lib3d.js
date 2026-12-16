// Base común de los vídeos 3D (lote 2026-12-01 3D). three.js r160 (UMD), render determinista por instante.
// Cada escena (scene_<nombre>.js) llama a V3D.run(build) con build(L) → {update(t), keys:[[t,[pos],[target]],...], orbit?}
const V3D = (() => {
  const W = 1080, H = 1920;
  const L = {};
  let s = 7; L.rnd = () => (s = (s * 16807) % 2147483647) / 2147483647; L.reseed = v => { s = v; };
  L.clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  L.easeOut = x => 1 - Math.pow(1 - L.clamp(x), 3);
  L.smooth = x => { x = L.clamp(x); return x * x * (3 - 2 * x); };
  L.lerp = (a, b, k) => a + (b - a) * k;
  L.tex = (w, h, fn) => { const c = document.createElement('canvas'); c.width = w; c.height = h; fn(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
  L.grad = (stops) => L.tex(4, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); stops.forEach(([p, c]) => gr.addColorStop(p, c)); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  L.mat = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({color: c, roughness: 0.8}, o));
  L.mesh = (parent, geo, m, x = 0, y = 0, z = 0, shadow = true) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = shadow; parent.add(o); return o; };
  // texto dibujado en una textura (para carteles, números, etiquetas)
  L.label = (txt, {w = 512, h = 256, bg = null, fg = '#ffffff', font = 'bold 120px Arial', stroke = null, radius = 30} = {}) => L.tex(w, h, (g) => {
    if (bg) { g.fillStyle = bg; g.beginPath(); g.roundRect(4, 4, w - 8, h - 8, radius); g.fill(); }
    g.font = font; g.textAlign = 'center'; g.textBaseline = 'middle';
    if (stroke) { g.lineWidth = 14; g.strokeStyle = stroke; g.strokeText(txt, w / 2, h / 2 + 6); }
    g.fillStyle = fg; g.fillText(txt, w / 2, h / 2 + 6);
  });
  L.sprite = (parent, tex, sx, sy, x, y, z) => { const sp = new THREE.Sprite(new THREE.SpriteMaterial({map: tex, transparent: true, depthWrite: false})); sp.scale.set(sx, sy, 1); sp.position.set(x, y, z); parent.add(sp); return sp; };
  // persona low-poly (1,75 m) con colores configurables; devuelve {g, head, armL, armR}
  L.person = (parent, {hood = 0x7b3fe4, pants = 0x34436e, skin = 0xf0c6a0, hair = 0x2a1f2a, shoe = 0xf4f4f4, gloves = null} = {}) => {
    const g = new THREE.Group(), m = L.mat;
    const legs = [];
    for (const sx of [-0.09, 0.09]) { const lg = new THREE.Group(); lg.position.set(sx, 0.82, 0); g.add(lg); L.mesh(lg, new THREE.CapsuleGeometry(0.065, 0.66, 6, 12), m(pants), 0, -0.4, 0); L.mesh(lg, new THREE.BoxGeometry(0.11, 0.07, 0.24), m(shoe), 0, -0.785, 0.04); legs.push(lg); }
    L.mesh(g, new THREE.CapsuleGeometry(0.19, 0.42, 8, 16), m(hood), 0, 1.15, 0);
    const arms = [];
    for (const sx of [-1, 1]) { const a = new THREE.Group(); a.position.set(sx * 0.24, 1.38, 0); g.add(a); L.mesh(a, new THREE.CapsuleGeometry(0.055, 0.48, 6, 12), m(hood), 0, -0.27, 0); L.mesh(a, new THREE.SphereGeometry(gloves ? 0.09 : 0.055, 12, 10), m(gloves || skin), 0, -0.56, 0); a.rotation.z = sx * 0.12; arms.push(a); }
    const head = new THREE.Group(); head.position.set(0, 1.5, 0); g.add(head);
    L.mesh(head, new THREE.SphereGeometry(0.12, 24, 18), m(skin), 0, 0.12, 0);
    L.mesh(head, new THREE.SphereGeometry(0.128, 24, 18, 0, Math.PI * 2, 0, Math.PI * 0.55), m(hair), 0, 0.135, -0.01);
    for (const sx of [-0.042, 0.042]) L.mesh(head, new THREE.SphereGeometry(0.016, 10, 8), m(0x1a1420), sx, 0.13, 0.11);
    parent.add(g); return {g, head, armL: arms[0], armR: arms[1], legL: legs[0], legR: legs[1]};
  };
  // paso de andar (fase en radianes)
  L.walk = (p, ph, amp = 0.5) => { p.legL.rotation.x = Math.sin(ph) * amp; p.legR.rotation.x = -Math.sin(ph) * amp; p.armL.rotation.x = -Math.sin(ph) * amp * 0.8; p.armR.rotation.x = Math.sin(ph) * amp * 0.8; };

  function run(build) {
    const TL = window.TL; L.S = TL.scenes; L.TL = TL;
    const R = new THREE.WebGLRenderer({antialias: true, preserveDrawingBuffer: true});
    R.setSize(W, H); R.setPixelRatio(1); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
    R.outputColorSpace = THREE.SRGBColorSpace; R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.05;
    document.body.appendChild(R.domElement);
    const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(50, W / H, 0.02, 800);
    L.R = R; L.scene = scene; L.cam = cam;
    const B = build(L);
    const K = B.keys;
    function camAt(t) {
      if (t >= K[K.length - 1][0] && B.orbit) return B.orbit(t - K[K.length - 1][0], K[K.length - 1]);
      if (t >= K[K.length - 1][0]) return [K[K.length - 1][1], K[K.length - 1][2]];
      if (t <= K[0][0]) return [K[0][1], K[0][2]];
      let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++;
      const a = K[i], b = K[i + 1]; const k = (a[3] === 'cut') ? 0 : L.smooth((t - a[0]) / (b[0] - a[0]));
      return [a[1].map((v, j) => L.lerp(v, b[1][j], k)), a[2].map((v, j) => L.lerp(v, b[2][j], k))];
    }
    window.renderAt = (t) => {
      B.update(t);
      const [p, tg] = camAt(t); const sh = B.shake ? B.shake(t) : 0;
      cam.position.set(p[0] + sh * Math.sin(t * 91), p[1] + sh * Math.cos(t * 77), p[2] + sh * Math.sin(t * 57)); cam.lookAt(tg[0], tg[1], tg[2]);
      if (B.fov) { cam.fov = B.fov(t); cam.updateProjectionMatrix(); }
      R.render(scene, cam); return true;
    };
    window.READY = true;
  }
  return {L, run};
})();
