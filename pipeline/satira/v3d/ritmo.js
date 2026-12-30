// "Edit a ritmo" (lote 2026-12-30n): ayudas para cortar la cámara y mover a los personajes al pulso de la música (TL.bpm, de lofi.py).
// L.snap(t) → pulso más cercano · L.pulse(t, cada, caída) → 1 en cada pulso y cae · L.hop(t, alto, cada) → saltito al ritmo
// L.cutKeys(planos, fin) → fotogramas clave con CORTE seco entre planos: planos = [[t0, pos, mira, pos2?, mira2?], ...] (cada plano se mueve suave de pos a pos2)
// L.firework(parent, x, y, z, color, t0, n) → fuegos artificiales (.update(t)) · L.qmark(parent, x, y, z, s) → signo ? flotante
(() => {
  const L = V3D.L, T3 = THREE;
  L.bpm = () => (window.TL && TL.bpm) || 100;
  L.bt = () => 60 / L.bpm();
  L.snap = t => Math.max(0, Math.round(t / L.bt()) * L.bt());
  L.pulse = (t, every = 1, decay = 0.12) => { const b = L.bt() * every; return Math.exp(-(t - Math.floor(t / b) * b) / decay); };
  L.hop = (t, h = 0.1, every = 2) => h * Math.abs(Math.sin(Math.PI * t / (L.bt() * every)));
  L.cutKeys = (shots, end) => {
    const K = [];
    shots.forEach((s, i) => { const t0 = s[0], t1 = i + 1 < shots.length ? shots[i + 1][0] : end;
      K.push([t0, s[1], s[2]]); K.push([Math.max(t0 + 0.01, t1 - 0.002), s[3] || s[1], s[4] || s[2], 'cut']); });
    return K;
  };
  L.firework = (parent, x, y, z, color, t0, n = 90, R = 1.6) => {
    const pos = new Float32Array(n * 3), dirs = [];
    for (let i = 0; i < n; i++) { const u = L.rnd() * 2 - 1, a = L.rnd() * Math.PI * 2, r = Math.sqrt(1 - u * u); dirs.push([r * Math.cos(a), u, r * Math.sin(a), 0.7 + L.rnd() * 0.3]); }
    const geo = new T3.BufferGeometry(); geo.setAttribute('position', new T3.BufferAttribute(pos, 3));
    const m = new T3.PointsMaterial({color, size: 0.17, transparent: true, opacity: 1, depthWrite: false, blending: T3.AdditiveBlending});
    const p = new T3.Points(geo, m); p.position.set(x, y, z); parent.add(p);
    p.userData.update = t => { const u = t - t0; p.visible = u > 0 && u < 2.2; if (!p.visible) return;
      const k = L.easeOut(u / 0.9); for (let i = 0; i < n; i++) { const d = dirs[i]; pos[i * 3] = d[0] * R * k * d[3]; pos[i * 3 + 1] = d[1] * R * k * d[3] - 0.35 * u * u; pos[i * 3 + 2] = d[2] * R * k * d[3]; }
      geo.attributes.position.needsUpdate = true; m.opacity = L.clamp(1 - (u - 1.0) / 1.2); };
    return p;
  };
  L.qmark = (parent, x, y, z, s = 0.5, col = '#ffe14d') => {
    const t = L.label('?', {w: 256, h: 256, fg: col, font: 'bold 220px Arial', stroke: '#1a1030'});
    return L.sprite(parent, t, s, s, x, y, z);
  };
})();
