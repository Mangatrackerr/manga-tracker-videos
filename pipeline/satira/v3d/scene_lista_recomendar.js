// Dos plataformas flotantes de noche (estilo retro VHS, lote 2027-01-01o): la chica (izquierda) manda una lluvia de bocadillos de chat
// con títulos sueltos y capturas a su amigo (derecha), que acaba enterrado bajo los mensajes y se duerme ("NO VE NINGUNO").
V3D.run(L => {
  const {scene, S} = L, T3 = THREE;
  scene.background = L.grad([[0, '#140c2a'], [0.55, '#3a1a5a'], [1, '#ff7a8a']]);
  L.toonLights(scene, {sky: 0xb0a0ff, ground: 0x2a1a3a, sun: 0xffd0e0, sunPos: [2, 8, 6], hemi: 0.9, sunI: 1.3, rim: 0xff6ad0});
  // estrellas
  const stars = L.particles(scene, 140, {color: 0xffffff, size: 0.04, box: [16, 8, 3], y0: 1.5}); stars.position.z = -6;
  // plataformas
  const plat = (x, col) => { L.tmesh(scene, new T3.CylinderGeometry(1.1, 0.7, 0.35, 24), col, x, -0.18, 0, 0.03); L.tmesh(scene, new T3.ConeGeometry(0.7, 0.9, 20), 0x5a3a2a, x, -0.8, 0, 0.03).rotation.x = Math.PI; };
  plat(-1.5, 0x6ad08a); plat(1.5, 0x7ab0ff);
  // cojín / puf en cada plataforma
  L.tmesh(scene, new T3.SphereGeometry(0.35, 18, 12), 0xff8ab0, -1.75, 0.15, -0.3, 0.03).scale.set(1.2, 0.6, 1.0);
  L.tmesh(scene, new T3.SphereGeometry(0.35, 18, 12), 0xffd24a, 1.8, 0.15, -0.3, 0.03).scale.set(1.2, 0.6, 1.0);
  const girl = L.chibi(scene, {hairStyle: 'long', hair: 0x3a2a5a, top: 0xff6a8a, bottom: 0x2a2a4a, eyes: 0x6a3a9a, girl: true});
  girl.g.position.set(-1.4, 0, 0.2); girl.g.rotation.y = 0.6;
  const boy = L.chibi(scene, {hairStyle: 'short', hair: 0x2a2a2a, top: 0x3a8ad0, bottom: 0x3a3a3a, eyes: 0x2a2a5a});
  boy.g.position.set(1.4, 0, 0.2); boy.g.rotation.y = -0.6;
  // bocadillos de chat
  const words = ['¡MÍRATE ESTE!', 'Y ESTE', 'CAPTURA', '¿EL DE LOS PIRATAS?', 'TEMPORADA 3', '¡ESTE TAMBIÉN!', 'CAPTURA', '¿Y ESTE?', '¡OBLIGATORIO!', 'EL DEL ROBOT', '+1', '¡VELO YA!', 'CAPTURA', 'Y EL MANHWA…', '¿LO VISTE?', '¡ESTE!', 'CAPTURA', 'Y ESTE OTRO', '20 DE 20', '¿?'];
  const bubbles = words.map((w, i) => { const t = L.label(w, {w: 512, h: 160, bg: i % 2 ? '#ffffff' : '#7be08a', fg: '#1a1030', font: 'bold 56px Arial', radius: 60}); const sp = L.sprite(scene, t, 0.72, 0.225, 0, 0, 0); sp.userData = {i, r1: L.rnd(), r2: L.rnd(), r3: L.rnd()}; return sp; });
  // contador 3D
  const cntCv = document.createElement('canvas'); cntCv.width = 256; cntCv.height = 128; const cx = cntCv.getContext('2d'); const cntT = new T3.CanvasTexture(cntCv); cntT.colorSpace = T3.SRGBColorSpace;
  const cnt = L.sprite(scene, cntT, 0.9, 0.45, -0.75, 1.35, 0.3); let lastC = -1;
  const zz = ['Z', 'Z', 'Z'].map((z, i) => L.sprite(scene, L.label(z, {w: 128, h: 128, fg: '#ffffff', font: 'bold 110px Arial', stroke: '#1a1030'}), 0.25, 0.25, 0, 0, 0));
  const t1 = S[1].s0, t2 = S[2].s0, l0 = S[0].line;
  const tSend = i => l0 + 0.15 + i * ((t1 + 1.6 - l0) / 20);
  function update(t) {
    stars.userData.update(t, 0.02);
    let sent = 0;
    bubbles.forEach(b => { const {i, r1, r2, r3} = b.userData, u = t - tSend(i); b.visible = u > 0; if (!b.visible) return; sent++;
      const k = L.smooth(u / 0.6), pile = [1.4 + (r1 - 0.5) * 1.1, 0.15 + Math.floor(i / 4) * 0.15 + r2 * 0.08, 0.75 + (r3 - 0.5) * 0.3];
      const arc = Math.sin(Math.PI * k) * 0.9;
      b.position.set(L.lerp(-1.2, pile[0], k), L.lerp(1.2, pile[1], k) + arc, L.lerp(0.4, pile[2], k)); b.material.rotation = L.lerp(0, (r1 - 0.5) * 0.6, k); });
    if (sent !== lastC) { lastC = sent; cx.clearRect(0, 0, 256, 128); cx.fillStyle = '#e04a3a'; cx.beginPath(); cx.roundRect(8, 8, 240, 112, 50); cx.fill(); cx.fillStyle = '#fff'; cx.font = 'bold 76px Arial'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText(String(sent), 128, 68); cntT.needsUpdate = true; }
    cnt.visible = sent > 0; cnt.scale.set(0.9 * (1 + 0.1 * L.pulse(t, 1, 0.1)), 0.45, 1);
    // chica tecleando sin parar → orgullosa; chico sorprendido → enterrado → dormido
    if (t < t1 + 1.6) { L.cpose(girl, 'phone', t, 1, 'phone'); L.cface(girl, 'happy'); girl.g.position.y = 0.03 * Math.abs(Math.sin(t * 12)); }
    else { L.cpose(girl, 'present', t, L.clamp((t - t1 - 1.6) / 0.3), 'phone'); L.cface(girl, 'smile'); girl.g.position.y = 0; }
    if (t < t1) { L.cpose(boy, t < l0 + 1.2 ? 'wave' : 'shock', t, L.clamp((t - l0 - 1.2) / 0.2), 'wave'); L.cface(boy, t < l0 + 1.2 ? 'smile' : 'open'); }
    else if (t < t1 + 2.0) { L.cpose(boy, 'shrug', t, L.clamp((t - t1) / 0.3), 'shock'); L.cface(boy, 'frown'); }
    else { L.cpose(boy, 'sit', t, L.clamp((t - t1 - 2.0) / 0.4), 'shrug'); L.cface(boy, 'happy'); boy.head.rotation.z = 0.35; }
    zz.forEach((z, i) => { const u = t - t1 - 2.2 - i * 0.35; z.visible = u > 0; const ph = (u % 1.2) / 1.2; z.position.set(1.7 + 0.3 * ph + i * 0.05, 1.45 + 0.7 * ph, 0.5); z.material.opacity = 1 - ph; });
  }
  const E = S[S.length - 1].s0 + 4;
  const keys = [
    [0.0, [-0.6, 1.2, 2.6], [-1.3, 1.0, 0.2]], [1.5, [-0.4, 1.3, 3.2], [-0.8, 1.1, 0.2], 'cut'],     // la chica con el móvil, empiezan los mensajes
    [1.55, [0.0, 1.5, 8.0], [0.0, 1.05, 0.2]], [t1 - 0.05, [0.3, 1.6, 8.4], [0.1, 1.05, 0.2], 'cut'],  // plano general: lluvia de mensajes
    [t1, [2.5, 1.6, 4.6], [1.4, 0.85, 0.3]], [t2 - 0.05, [2.2, 1.5, 4.0], [1.4, 0.85, 0.3], 'cut'],      // el chico enterrado y dormido
    [t2, [0.0, 1.5, 8.0], [0.0, 1.05, 0.2]], [E, [0.4, 1.6, 8.6], [0.0, 1.05, 0.2]],
  ];
  return {update, keys, shake: t => (t < 0.35 ? 0.03 * (1 - t / 0.35) : 0)};
});
