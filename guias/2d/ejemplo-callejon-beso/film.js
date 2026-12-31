(function () {
  const U = globalThis.U, G = globalThis.G, Ch = globalThis.Ch, S = globalThis.SCORE, Studio = globalThis.Studio, Shots = globalThis.Shots;
  const { clamp, lerp, ease } = U; const ev = S.ev; const W = G.W, H = G.H; const s = ev.s;
  // paleta de suspenso nocturno: luna azul, faroles ámbar
  const DEEP = '#1E2152', MOON = '#FFF4D6', WARM = '#FFD98A', GOLD = '#F2C14E', ROSE = '#E0506A', IRON = '#14141E';
  const SERIF = '"DejaVu Serif", "Liberation Serif", serif';
  const FLOOR = 1330;
  const pop = (t, t0, d = 0.35) => ease.outBack(clamp((t - t0) / d), 2.0);
  const flick = (t, k = 0) => 0.82 + 0.1 * Math.sin(t * 13 + k) + 0.08 * Math.sin(t * 29 + k * 3);
  function glow(ctx, x, y, r, col, a = 1) {
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha *= a;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, col); g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); ctx.restore();
  }
  function sky(ctx, t, mx = 540, my = 360) {
    const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#070B22'); g.addColorStop(0.55, DEEP); g.addColorStop(1, '#2E2450');
    ctx.fillStyle = g; ctx.fillRect(-200, -200, W + 400, H + 400);
    for (let k = 0; k < 60; k++) { const x = U.hash(k, 1) * W, y = U.hash(k, 2) * 1000; const a = 0.4 + 0.6 * Math.abs(Math.sin(t * (1 + U.hash(k, 3) * 2) + k));
      ctx.fillStyle = `rgba(255,248,224,${a})`; ctx.beginPath(); ctx.arc(x, y, 1.5 + U.hash(k, 4) * 2.5, 0, 7); ctx.fill(); }
    glow(ctx, mx, my, 330, 'rgba(160,190,255,0.45)');
    G.ellipse(ctx, mx, my, 105, 105, { fill: MOON, seed: 5 });
    G.ellipse(ctx, mx - 30, my - 20, 18, 14, { fill: '#EDE0BC', lw: 0, seed: 6 }); G.ellipse(ctx, mx + 35, my + 30, 24, 18, { fill: '#EDE0BC', lw: 0, seed: 7 });
  }
  function fog(ctx, t, y0 = 1250, a = 0.22) {
    ctx.save();
    for (let k = 0; k < 7; k++) { const x = ((U.hash(k, 9) * W + t * (20 + k * 6)) % (W + 600)) - 300; const y = y0 + U.hash(k, 8) * 160;
      const g = ctx.createRadialGradient(x, y, 0, x, y, 340); g.addColorStop(0, `rgba(200,210,255,${a})`); g.addColorStop(1, 'rgba(200,210,255,0)');
      ctx.fillStyle = g; ctx.fillRect(x - 340, y - 340, 680, 680); }
    ctx.restore();
  }
  function noche(ctx, k = 0.38) { ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgba(70,85,170,${k})`; ctx.fillRect(-200, -200, W + 400, H + 400); ctx.restore(); }
  function vineta(ctx, k = 0.75) { const g = ctx.createRadialGradient(W / 2, H * 0.45, H * 0.25, W / 2, H * 0.5, H * 0.75); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,10,${k})`); ctx.fillStyle = g; ctx.fillRect(-200, -200, W + 400, H + 400); }
  function empedrado(ctx, y0 = 1260) {
    G.rrect(ctx, -100, y0, W + 200, H - y0 + 100, 0, { fill: '#4A4560', lw: 0, seed: 11 });
    for (let r = 0; r < 7; r++) for (let c = 0; c < 10; c++) { const x = c * 120 + (r % 2) * 60 - 40, y = y0 + 20 + r * 52;
      G.ellipse(ctx, x, y, 52, 20, { fill: r % 2 ? '#5C5672' : '#625A78', lw: 2, seed: 20 + r * 10 + c }); }
  }
  function ventana(ctx, x, y, w, h, t, lit, seed) {
    G.rrect(ctx, x - w / 2 - 10, y - h / 2 - 10, w + 20, h + 20, 8, { fill: '#E8D9B8', seed });
    G.rrect(ctx, x - w / 2, y - h / 2, w, h, 6, { fill: lit ? '#FFC870' : '#1A1E3A', seed: seed + 1 });
    if (lit) glow(ctx, x, y, w * 1.4, 'rgba(255,190,90,0.35)', flick(t, seed));
    G.line(ctx, [[x, y - h / 2], [x, y + h / 2]], { lw: 5, color: '#3A2A20', seed: seed + 2 }); G.line(ctx, [[x - w / 2, y], [x + w / 2, y]], { lw: 5, color: '#3A2A20', seed: seed + 3 });
  }
  function maceta(ctx, x, y, seed) { G.poly(ctx, [[x - 26, y - 40], [x + 26, y - 40], [x + 18, y], [x - 18, y]], { fill: '#B5573A', seed });
    for (let k = 0; k < 3; k++) G.ellipse(ctx, x - 20 + k * 20, y - 52 - (k % 2) * 12, 16, 14, { fill: k === 1 ? ROSE : '#3E7A4A', seed: seed + k + 1 }); }
  // fachada: side -1 izquierda, 1 derecha; edge = x del filo del balcón
  function fachada(ctx, side, edge, balY, col, t, o = {}) {
    const wall = side < 0 ? edge - 70 : edge + 70;
    const x0 = side < 0 ? -60 : W + 60;
    G.poly(ctx, [[x0, -100], [wall, -100], [wall, FLOOR - 70], [x0, FLOOR + 40]], { fill: col, seed: 40 + side });
    G.line(ctx, [[wall, -100], [wall, FLOOR - 70]], { lw: 8, color: 'rgba(0,0,0,0.35)', seed: 44 + side });
    const cx = lerp(x0, wall, 0.55);
    ventana(ctx, cx, balY - 470, 110, 150, t, o.litTop, 60 + side);
    ventana(ctx, cx, balY - 120, 120, 200, t, o.lit !== false, 70 + side);
    G.rrect(ctx, cx - 70, FLOOR - 260, 140, 210, 70, { fill: '#5A3A28', seed: 80 + side });
    if (o.farol) farol(ctx, wall + side * -10, balY + 230, t, -side, 90 + side);
  }
  function balcon(ctx, side, edge, balY, seed) {
    const wall = side < 0 ? edge - 70 : edge + 70; const a = Math.min(wall, edge) - (side < 0 ? 130 : 0), b = Math.max(wall, edge) + (side > 0 ? 130 : 0);
    G.rrect(ctx, a - 10, balY, b - a + 20, 26, 4, { fill: '#8A7A6A', seed });
    G.line(ctx, [[a, balY - 110], [b, balY - 110]], { lw: 9, color: IRON, seed: seed + 1 });
    for (let x = a + 8; x <= b; x += 26) G.line(ctx, [[x, balY - 110], [x, balY]], { lw: 5, color: IRON, seed: seed + 2 + x });
    for (let x = a + 30; x < b - 20; x += 52) G.ellipse(ctx, x, balY - 60, 12, 22, { fill: 'transparent', stroke: IRON, lw: 4, seed: seed + 3 + x });
  }
  function farol(ctx, x, y, t, dir = 1, seed = 1, s = 1) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    G.line(ctx, [[0, 0], [dir * 70, 0], [dir * 70, 30]], { lw: 7, color: IRON, seed });
    const lx = dir * 70; G.poly(ctx, [[lx - 30, 30], [lx + 30, 30], [lx + 22, 110], [lx - 22, 110]], { fill: '#FFCE6A', seed: seed + 1 });
    G.poly(ctx, [[lx - 38, 30], [lx + 38, 30], [lx, 5]], { fill: IRON, seed: seed + 2 });
    ctx.restore(); glow(ctx, x + dir * 70 * s, y + 70 * s, 260 * s, 'rgba(255,170,60,0.55)', flick(t, seed));
  }
  function vela(ctx, x, y, t, s = 1, lit = true, seed = 1) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    G.rrect(ctx, -14, -70, 28, 70, 6, { fill: '#F4EEDC', seed });
    G.ellipse(ctx, 0, 0, 34, 10, { fill: '#C9A040', seed: seed + 1 });
    if (lit) { G.poly(ctx, [[0, -118 - 6 * Math.sin(t * 17)], [12, -86], [0, -74], [-12, -86]], { fill: '#FFD24A', lw: 0, seed: seed + 2 }); }
    ctx.restore();
    if (lit) glow(ctx, x, y - 95 * s, 230 * s, 'rgba(255,180,70,0.65)', flick(t, seed));
  }
  function humo(ctx, x, y, t, t0) { const a = t - t0; if (a < 0 || a > 3) return; for (let k = 0; k < 5; k++) { const yy = y - a * 60 - k * 30; const xx = x + Math.sin(a * 3 + k) * 20;
    ctx.fillStyle = `rgba(220,220,240,${0.35 * (1 - a / 3) * (1 - k / 5)})`; ctx.beginPath(); ctx.arc(xx, yy, 10 + k * 4, 0, 7); ctx.fill(); } }
  function corazones(ctx, x, y, t, t0, n = 5, sp = 1) { const a = t - t0; if (a < 0) return;
    for (let k = 0; k < n; k++) { const ph = ((a * 0.6 * sp + k / n) % 1); const xx = x + Math.sin(ph * 6 + k) * 60, yy = y - ph * 320;
      ctx.save(); ctx.globalAlpha = Math.sin(ph * Math.PI); G.heart(ctx, xx, yy, 2.2 + (k % 3) * 0.6, { fill: ROSE, seed: 200 + k }); ctx.restore(); } }
  function titulo(ctx, txt, x, y, t, t0, o = {}) { const k = pop(t, t0, 0.4); if (k <= 0 || (o.t1 && t > o.t1)) return; const size = o.size || 84;
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.shadowColor = o.glow || 'rgba(255,170,60,0.9)'; ctx.shadowBlur = 28;
    G.text(ctx, txt, 0, 0, { size, fam: SERIF, weight: 700, color: o.color || WARM, align: 'center', stroke: 'rgba(10,10,30,0.9)', strokeW: 12 }); ctx.restore(); }
  function nota(ctx, txt, x, y, t, t0, o = {}) { const k = pop(t, t0, 0.3); if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.rotate(o.rot || -0.03); ctx.scale(k, k);
    G.text(ctx, txt, 0, 0, { size: o.size || 64, fam: 'Caveat', weight: 700, color: o.color || '#FFFFFF', align: 'center', stroke: 'rgba(10,10,30,0.85)', strokeW: 10 }); ctx.restore(); }
  function sombrero(ctx, x, y, s = 1, seed = 1) { G.ellipse(ctx, x, y, 95 * s, 22 * s, { fill: '#D9B870', seed }); G.rrect(ctx, x - 48 * s, y - 62 * s, 96 * s, 62 * s, 22 * s, { fill: '#E3C680', seed: seed + 1 }); G.line(ctx, [[x - 48 * s, y - 12 * s], [x + 48 * s, y - 12 * s]], { lw: 8 * s, color: '#A33', seed: seed + 2 }); }
  const tituloCam = (ctx, txt, X, Y, t, t0, o, z, cy) => titulo(ctx, txt, (X - 540) / z + 540, (Y - 960) / z + 960 + cy, t, t0, Object.assign({}, o, { size: (o.size || 84) / z }));
  const CARMEN = { skin: '#E0AE84', hair: '#2A1A12', hairStyle: 'bun', outfit: 'dress', shirt: '#8A1E3C', build: 'slim' };
  const LUIS = { skin: '#C68A5E', hair: '#1E1410', hairStyle: 'short', outfit: 'shirt', shirt: '#EDE6D3', bottoms: 'pants', shorts: '#5A4030', collar: '#B83A2A' };
  const PAPA = { skin: '#E6B892', hair: '#C9C9C9', hairStyle: 'short', facialHair: 'mustache', outfit: 'suit', robe: '#1C1C24', trim: '#C9A040', build: 'heavy' };
  const NOVIA = { skin: '#D9A57A', hair: '#3A2418', hairStyle: 'long', outfit: 'tee', shirt: '#FF8FB1', bottoms: 'pants', shorts: '#2E3550' };
  const NOVIO = { skin: '#B97B50', hair: '#1E1410', hairStyle: 'quiff', outfit: 'hoodie', shirt: '#3D7A9A', bottoms: 'pants', shorts: '#3A3A48' };
  const SOLO = { skin: '#C99068', hair: '#2A1A12', hairStyle: 'short', outfit: 'tee', shirt: '#8FA0A8', bottoms: 'pants', shorts: '#3A3A48' };
  globalThis.CAST = { CARMEN, LUIS, PAPA, NOVIA, NOVIO };
  const P = (ctx, o) => Ch.person(ctx, Object.assign({ pose: 'stand', s: 1, blink: (o.tb || 0) % 3.3 < 0.12 }, o));
  function callejon(ctx, t, o = {}) {
    const gap = o.gap ?? 110, balY = o.balY ?? 760; const eL = 540 - gap / 2, eR = 540 + gap / 2;
    sky(ctx, t, 540, o.moonY ?? 330);
    G.rrect(ctx, 330, 900, 420, 420, 0, { fill: '#3A3460', seed: 30 }); G.rrect(ctx, 470, 1060, 140, 230, 70, { fill: '#1A1630', seed: 31 });
    farol(ctx, 540, 980, t, 1, 33, 0.6);
    empedrado(ctx, 1260);
    fachada(ctx, -1, eL, balY, o.colL || '#B35A44', t, { litTop: true, farol: o.farolL });
    fachada(ctx, 1, eR, balY, o.colR || '#3E6A8A', t, { litTop: false, farol: o.farolR });
    maceta(ctx, eL - 150, balY - 112, 300); maceta(ctx, eR + 150, balY - 112, 310);
    if (o.carmen) P(ctx, Object.assign({ x: eL - 60, y: balY, s: 0.42, style: CARMEN, headRot: 0.08, tb: t }, o.carmen));
    if (o.luis) P(ctx, Object.assign({ x: eR + 60, y: balY, s: 0.42, style: LUIS, headRot: -0.08, tb: t + 1 }, o.luis));
    balcon(ctx, -1, eL, balY, 400); balcon(ctx, 1, eR, balY, 450);
    if (o.velas) vela(ctx, eL - 150, balY - 112, t, 0.6, o.velas !== 'off', 500);
    return { eL, eR, balY };
  }
  const shots = [
    // 0 gancho: los balcones se juntan
    { at: 0, cam: Shots.combine(Shots.push(1.0, 1.12), Shots.handheld(4)), draw(ctx, t) {
      const gap = lerp(420, 70, ease.inOutCubic(clamp(t / 3.4)));
      const lean = clamp((t - ev.besar + 0.4) / 0.4) * 0.22;
      const g = callejon(ctx, t, { gap, farolL: true, carmen: { headRot: lean, eyes: t > ev.besar ? 'closed' : 'happy', mouth: 'smile', blush: 1 }, luis: { headRot: -lean, eyes: t > ev.besar ? 'closed' : 'happy', mouth: 'smile' } });
      if (t > ev.besar) corazones(ctx, 540, g.balY - 280, t, ev.besar, 6, 1.4);
      fog(ctx, t); noche(ctx, 0.3); vineta(ctx);
      titulo(ctx, 'DE BALCÓN', W / 2, 300, t, 0.1, { size: 104 }); titulo(ctx, 'A BALCÓN', W / 2, 420, t, 0.5, { size: 104, color: '#FFFFFF' });
      if (t > ev.besar) titulo(ctx, '¡UN BESO!', W / 2, 1180, t, ev.besar, { size: 90, color: '#FF9FB5', glow: 'rgba(255,80,120,0.9)' });
    } },
    // 1 Guanajuato
    { at: s[1] - 0.15, in: 'fade', cam: Shots.push(1.0, 1.08), draw(ctx, t) {
      sky(ctx, t, 830, 330);
      const cols = ['#C2694A', '#E0A040', '#3E7A8A', '#8A4A7A', '#D98A5A', '#4A8A5A', '#E8C060'];
      for (let r = 0; r < 7; r++) for (let c = 0; c < 8; c++) { const x = c * 150 - 40 + (r % 2) * 70, y = 780 + r * 95 + Math.abs(c - 3.5) * 22 - r * 6;
        G.rrect(ctx, x, y, 120, 110, 6, { fill: cols[(r * 3 + c) % 7], seed: 600 + r * 10 + c });
        const lit = U.hash(r, c) > 0.45; G.rrect(ctx, x + 40, y + 30, 32, 40, 3, { fill: lit ? '#FFC870' : '#1A1E3A', lw: 2, seed: 700 + r * 10 + c });
        if (lit) glow(ctx, x + 56, y + 50, 70, 'rgba(255,180,80,0.3)', flick(t, r * 9 + c)); }
      G.ellipse(ctx, 300, 690, 120, 110, { fill: '#D9B070', seed: 801 }); G.rrect(ctx, 180, 690, 240, 150, 4, { fill: '#C9A060', seed: 802 }); G.line(ctx, [[300, 580], [300, 520]], { lw: 8, color: GOLD, seed: 803 }); G.line(ctx, [[280, 545], [320, 545]], { lw: 8, color: GOLD, seed: 804 });
      fog(ctx, t, 1150, 0.18); noche(ctx, 0.3); vineta(ctx);
      titulo(ctx, 'CALLEJÓN', W / 2, 300, t, s[1] + 0.2, { size: 110 }); titulo(ctx, 'DEL BESO', W / 2, 430, t, s[1] + 0.5, { size: 110, color: '#FF9FB5', glow: 'rgba(255,80,120,0.8)' });
      nota(ctx, 'Guanajuato, México', W / 2, 540, t, s[1] + 1.4, { size: 66, color: WARM });
    } },
    // 2 la medida
    { at: ev.ciudad - 0.15, in: 'iris', cam: (sh) => ({ zoom: lerp(1.05, 1.45, ease.inOutQuad(sh.u)), y: lerp(-60, -240, ease.inOutQuad(sh.u)) }), draw(ctx, t) {
      const g = callejon(ctx, t, { gap: 90, farolR: true });
      const k = clamp((t - ev.cm + 0.6) / 0.5);
      if (k > 0) { const y = g.balY - 160; G.line(ctx, [[g.eL, y], [lerp(g.eL, g.eR, k), y]], { lw: 7, color: WARM, seed: 900 });
        G.line(ctx, [[g.eL, y - 22], [g.eL, y + 22]], { lw: 7, color: WARM, seed: 901 }); if (k >= 1) G.line(ctx, [[g.eR, y - 22], [g.eR, y + 22]], { lw: 7, color: WARM, seed: 902 }); }
      fog(ctx, t); noche(ctx, 0.3); vineta(ctx);
      const u2 = clamp((t - ev.ciudad + 0.15) / (s[2] - ev.ciudad)); const z2 = lerp(1.05, 1.45, ease.inOutQuad(u2)), y2 = lerp(-60, -240, ease.inOutQuad(u2));
      if (k > 0) titulo(ctx, '≈ 68 cm', W / 2, g.balY - 195, t, ev.cm, { size: 96, color: '#FFFFFF' });
      tituloCam(ctx, 'LA PARTE', W / 2, 330, t, ev.ciudad + 0.1, { size: 86 }, z2, y2); tituloCam(ctx, 'MÁS ANGOSTA', W / 2, 440, t, ev.ciudad + 0.4, { size: 86 }, z2, y2);
    } },
    // 3 Carmen y su papá
    { at: s[2] - 0.15, in: 'fade', cam: Shots.push(1.0, 1.06), draw(ctx, t) {
      G.rrect(ctx, -50, -50, W + 100, H + 100, 0, { fill: '#4A2E3A', lw: 0, seed: 1000 });
      G.rrect(ctx, 220, 330, 640, 620, 10, { fill: '#E8D9B8', seed: 1001 }); ctx.save(); ctx.beginPath(); ctx.rect(240, 350, 600, 580); ctx.clip(); sky(ctx, t, 640, 520); ctx.restore();
      for (let x = 290; x < 840; x += 60) G.line(ctx, [[x, 350], [x, 930]], { lw: 6, color: IRON, seed: 1002 + x });
      G.rrect(ctx, -50, 1260, W + 100, 400, 0, { fill: '#6A4A3A', seed: 1003 });
      const papa = t > ev.rico - 0.2; const pk = clamp((t - ev.rico + 0.2) / 0.6); const cx = papa ? lerp(420, 330, pk) : 420;
      P(ctx, { x: cx, y: FLOOR, s: 0.95, style: CARMEN, eyes: papa ? 'wide' : 'happy', mouth: papa ? 'o' : 'smile', headRot: papa ? 0.15 : Math.sin(t * 1.5) * 0.05, tb: t });
      vela(ctx, cx + 150, 1040, t, 0.9, true, 1010);
      if (papa) P(ctx, { x: lerp(1300, 790, ease.outBack(pk, 1.2)), y: FLOOR, s: 1.05, style: PAPA, eyes: 'angry', brows: 'angry', mouth: 'flat', crossArms: true, headRot: -0.08, tb: t });
      noche(ctx, 0.25); vineta(ctx);
      titulo(ctx, 'CARMEN', W / 2, 250, t, ev.carmen - 0.1, { size: 104, color: '#FF9FB5', glow: 'rgba(255,80,120,0.8)' });
      if (papa) nota(ctx, 'papá rico, duro y enojón', W / 2, 390, t, ev.rico, { size: 64, color: WARM });
    } },
    // 4 Luis el minero
    { at: ev.y2 - 0.15, in: 'wipe', cam: Shots.push(1.04, 1.0), draw(ctx, t) {
      callejon(ctx, t, { gap: 300, balY: 640, farolL: true, carmen: { eyes: 'happy', mouth: 'smile', blush: 1, headRot: 0.3 } });
      const wk = Ch.walk(t, { x0: 1250, speed: -260, t0: ev.y2 - 0.1 }); const lx = Math.max(700, wk.x); const walking = lx > 700;
      P(ctx, Object.assign({}, walking ? wk : {}, { x: lx, y: FLOOR + 40, s: 0.85, style: LUIS, eyes: 'happy', mouth: 'smile', headRot: -0.25, gesture: walking ? undefined : 'wave', pose: walking ? 'walk' : 'stand', tb: t }));
      corazones(ctx, 560, 1000, t, ev.luis, 4);
      fog(ctx, t); noche(ctx, 0.3); vineta(ctx);
      titulo(ctx, 'LUIS', W / 2, 260, t, ev.luis - 0.1, { size: 110 }); nota(ctx, 'un joven minero pobre', W / 2, 370, t, ev.luis + 0.5, { size: 64 });
    } },
    // 5 encerrada
    { at: s[3] - 0.15, in: 'fade', cam: Shots.shake(10, ev.encerro + 0.3, 4), draw(ctx, t) {
      G.rrect(ctx, -50, -50, W + 100, H + 100, 0, { fill: '#3A2A34', lw: 0, seed: 1200 });
      G.rrect(ctx, 520, 360, 460, 860, 12, { fill: '#5A3A28', seed: 1201 }); G.rrect(ctx, 560, 400, 380, 780, 8, { fill: '#6E4A32', seed: 1202 });
      const lk = pop(t, ev.encerro + 0.2, 0.3); if (lk > 0) { ctx.save(); ctx.translate(750, 800); ctx.scale(lk, lk);
        G.ellipse(ctx, 0, -60, 50, 60, { fill: 'transparent', stroke: '#C9C9C9', lw: 16, seed: 1203 }); G.rrect(ctx, -70, -40, 140, 130, 16, { fill: GOLD, seed: 1204 }); G.ellipse(ctx, 0, 20, 14, 18, { fill: IRON, seed: 1205 }); ctx.restore(); }
      G.rrect(ctx, -50, 1260, W + 100, 400, 0, { fill: '#5A3E32', seed: 1206 });
      P(ctx, { x: 290, y: FLOOR, s: 1.05, style: PAPA, eyes: 'angry', brows: 'angry', mouth: (t * 4) % 2 < 1 ? 'wavy' : 'flat', gesture: 'point', headRot: 0.05, tb: t });
      farol(ctx, 520, 300, t, -1, 1210, 0.8);
      noche(ctx, 0.25); vineta(ctx);
      titulo(ctx, '¡ENCERRADA!', W / 2, 260, t, ev.encerro, { size: 110, color: '#FF7B7B', glow: 'rgba(255,60,60,0.8)' });
      nota(ctx, 'prohibido volver a verlo', W / 2, 1110, t, ev.encerro + 1.0, { size: 60, color: WARM });
    } },
    // 6 Luis no se rinde
    { at: ev.pero - 0.15, in: 'whip', cam: Shots.push(1.0, 1.1), draw(ctx, t) {
      sky(ctx, t, 760, 420); empedrado(ctx, 1260);
      farol(ctx, 0, 620, t, 1, 1300, 1.2);
      P(ctx, { x: 540, y: FLOOR + 30, s: 1.25, style: LUIS, eyes: 'normal', brows: 'up', mouth: 'smirk', gesture: 'pointUp', headRot: -0.05, tb: t });
      fog(ctx, t); noche(ctx, 0.28); vineta(ctx);
      titulo(ctx, 'NO SE RINDIÓ', W / 2, 300, t, ev.pero + 0.4, { size: 100 });
    } },
    // 7 rentó la casa de enfrente
    { at: s[4] - 0.15, in: 'wipe', cam: Shots.pan(80, -40, 0, 0), draw(ctx, t) {
      const on = t > ev.sus - 0.3;
      const g = callejon(ctx, t, { gap: 200, farolR: true, luis: on ? { eyes: 'happy', mouth: 'grin', gesture: 'wave' } : null, carmen: { eyes: on ? 'wide' : 'happy', mouth: on ? 'o' : 'smile', blush: 1 } });
      const fl = clamp((t - s[4] - 1.0) / 0.4); const sx = g.eR + 230, sy = g.balY + 280;
      ctx.save(); ctx.translate(sx, sy); ctx.rotate(Math.sin(t * 3) * 0.05); ctx.scale(1, Math.max(0.05, Math.abs(Math.cos(fl * Math.PI))));
      G.line(ctx, [[-60, -60], [-60, 0]], { lw: 5, color: IRON, seed: 1400 }); G.line(ctx, [[60, -60], [60, 0]], { lw: 5, color: IRON, seed: 1401 });
      G.rrect(ctx, -110, 0, 220, 100, 8, { fill: '#F4EEDC', seed: 1402 });
      G.text(ctx, fl < 0.5 ? 'SE RENTA' : '¡RENTADA!', 0, 66, { size: 40, fam: SERIF, weight: 700, color: fl < 0.5 ? '#8A1E1E' : '#2E6A3A', align: 'center' }); ctx.restore();
      fog(ctx, t); noche(ctx, 0.3); vineta(ctx);
      titulo(ctx, 'LA CASA', W / 2, 270, t, s[4] + 0.1, { size: 100 }); titulo(ctx, 'DE ENFRENTE', W / 2, 390, t, s[4] + 0.5, { size: 100, color: '#FFFFFF' });
    } },
    // 8 cada noche, de la mano
    { at: ev.noche - 0.15, in: 'fade', cam: (sh) => ({ zoom: lerp(1.3, 1.55, ease.inOutQuad(sh.u)), y: -200 }), draw(ctx, t) {
      const hk = clamp((t - ev.mano + 0.3) / 0.6);
      const g = callejon(ctx, t, { gap: 90, velas: true, carmen: { eyes: 'happy', mouth: 'smile', blush: 1, handR: [lerp(60, 250, hk), -300] }, luis: { eyes: 'happy', mouth: 'smile', handL: [lerp(-60, -250, hk), -300] } });
      vela(ctx, g.eR + 150, g.balY - 112, t, 0.6, true, 520);
      if (hk >= 1) corazones(ctx, 540, g.balY - 260, t, ev.mano + 0.3, 5);
      fog(ctx, t, 1200, 0.15); noche(ctx, 0.25); vineta(ctx, 0.85);
      const u8 = clamp((t - ev.noche + 0.15) / (s[5] - ev.noche)); tituloCam(ctx, 'CADA NOCHE…', W / 2, 330, t, ev.noche, { size: 100 }, lerp(1.3, 1.55, ease.inOutQuad(u8)), -200);
    } },
    // 9 el papá los descubre
    { at: s[5] - 0.15, in: 'dip', cam: Shots.combine(Shots.push(1.0, 1.08), Shots.shake(12, ev.descubrio, 5)), draw(ctx, t) {
      const d = t > ev.descubrio;
      callejon(ctx, t, { gap: 90, velas: true, carmen: { eyes: d ? 'wide' : 'happy', mouth: d ? 'o' : 'smile' }, luis: { eyes: d ? 'wide' : 'happy', mouth: d ? 'o' : 'smile' } });
      const pk = clamp((t - s[5] - 0.3) / 0.8);
      ctx.save(); ctx.globalAlpha = 0.75 * pk; ctx.translate(540, FLOOR); ctx.scale(1.0, 2.4 * pk + 0.01);
      G.ellipse(ctx, 0, -160, 90, 160, { fill: '#05050C', lw: 0, seed: 1500 }); G.ellipse(ctx, 0, -360, 60, 60, { fill: '#05050C', lw: 0, seed: 1501 }); ctx.restore();
      if (pk > 0.05) P(ctx, { x: 540, y: FLOOR + 60, s: 0.9 * pk, style: PAPA, eyes: 'angry', brows: 'angry', mouth: 'open', gesture: 'point', tb: t });
      fog(ctx, t); noche(ctx, 0.45); vineta(ctx, 0.9);
      if (d) titulo(ctx, '¡LOS DESCUBRIÓ!', W / 2, 300, t, ev.descubrio, { size: 92, color: '#FF7B7B', glow: 'rgba(255,60,60,0.8)' });
    } },
    // 10 tragedia (sin violencia): el beso en la mano, la vela se apaga
    { at: ev.la5 - 0.15, in: 'fade', cam: (sh) => ({ zoom: lerp(1.45, 1.7, ease.inOutQuad(sh.u)), y: -210 }), draw(ctx, t) {
      const out = t > ev.ultima + 0.3;
      const kiss = clamp((t - ev.besa + 0.3) / 0.6);
      const g = callejon(ctx, t, { gap: 90, velas: out ? 'off' : true, carmen: { eyes: 'closed', mouth: 'flat', handR: [250, -300] }, luis: { eyes: 'closed', mouth: 'smile', headRot: -0.3 * kiss, handL: [-250, -300] } });
      if (out) humo(ctx, g.eL - 150, g.balY - 190, t, ev.ultima + 0.3);
      for (let k = 0; k < 6; k++) { const a = t - ev.besa - k * 0.4; if (a < 0) continue; const yy = g.balY - 200 + a * 70; const xx = 540 + Math.sin(a * 2 + k) * 80 + (k - 3) * 30;
        ctx.save(); ctx.translate(xx, yy); ctx.rotate(a * 2 + k); G.ellipse(ctx, 0, 0, 12, 7, { fill: ROSE, lw: 1, seed: 1600 + k }); ctx.restore(); }
      noche(ctx, out ? 0.55 : 0.4); vineta(ctx, 0.95);
      const u10 = clamp((t - ev.la5 + 0.15) / (s[6] - ev.la5)); const z10 = lerp(1.45, 1.7, ease.inOutQuad(u10)); tituloCam(ctx, 'TERMINA', W / 2, 300, t, ev.la5 + 0.4, { size: 96, color: '#C9D4FF', glow: 'rgba(120,140,255,0.8)' }, z10, -210); tituloCam(ctx, 'EN TRAGEDIA', W / 2, 410, t, ev.la5 + 0.7, { size: 96, color: '#C9D4FF', glow: 'rgba(120,140,255,0.8)' }, z10, -210);
    } },
    // 11 ¿leyenda?
    { at: s[6] - 0.15, in: 'fade', cam: Shots.push(1.0, 1.07), draw(ctx, t) {
      G.rrect(ctx, -50, -50, W + 100, H + 100, 0, { fill: '#2A1E2A', lw: 0, seed: 1700 });
      G.rrect(ctx, -50, 1000, W + 100, 700, 0, { fill: '#5A3A28', seed: 1701 });
      const fl = clamp((t - ev.cambian) / 0.5);
      G.poly(ctx, [[120, 1100], [540, 1040], [540, 1320], [140, 1360]], { fill: '#F2E6C8', seed: 1702 }); G.poly(ctx, [[540, 1040], [960, 1100], [940, 1360], [540, 1320]], { fill: '#EDE0C0', seed: 1703 });
      for (let k = 0; k < 5; k++) { G.line(ctx, [[180, 1140 + k * 40], [500, 1100 + k * 40]], { lw: 3, color: '#8A7A6A', seed: 1710 + k }); G.line(ctx, [[580, 1100 + k * 40], [900, 1140 + k * 40]], { lw: 3, color: '#8A7A6A', seed: 1720 + k }); }
      if (fl > 0 && fl < 1) G.poly(ctx, [[540, 1040], [lerp(960, 120, fl), 1100 - Math.sin(fl * Math.PI) * 160], [lerp(940, 140, fl), 1360 - Math.sin(fl * Math.PI) * 120], [540, 1320]], { fill: '#FFF6DC', seed: 1730 });
      vela(ctx, 900, 1080, t, 1.0, true, 1740);
      noche(ctx, 0.2); vineta(ctx);
      titulo(ctx, '¿VERDAD', W / 2, 300, t, s[6] + 0.1, { size: 100 }); titulo(ctx, 'O LEYENDA?', W / 2, 420, t, s[6] + 0.5, { size: 100, color: '#FFFFFF' });
      const st = pop(t, ev.leyenda, 0.25); if (st > 0) { ctx.save(); ctx.translate(540, 700); ctx.rotate(-0.12); ctx.scale(st, st);
        G.rrect(ctx, -270, -80, 540, 160, 18, { fill: 'transparent', stroke: '#E84A4A', lw: 12, seed: 1750 });
        G.text(ctx, 'LEYENDA', 0, 40, { size: 110, fam: SERIF, weight: 700, color: '#E84A4A', align: 'center' }); ctx.restore(); }
      if (t > ev.cambian) { nota(ctx, '¿otros nombres?', 300, 920, t, ev.cambian + 0.2, { size: 58, color: WARM, rot: -0.06 }); nota(ctx, '¿otro final?', 780, 960, t, ev.cambian + 0.6, { size: 58, color: WARM, rot: 0.05 }); }
    } },
    // 12 el tercer escalón
    { at: s[7] - 0.15, in: 'iris', cam: Shots.push(1.0, 1.08), draw(ctx, t) {
      sky(ctx, t, 540, 300);
      G.rrect(ctx, -60, 520, 360, 900, 0, { fill: '#B35A44', seed: 1800 }); G.rrect(ctx, 780, 520, 360, 900, 0, { fill: '#3E6A8A', seed: 1801 });
      farol(ctx, 300, 700, t, -1, 1802, 0.9); farol(ctx, 780, 700, t, 1, 1803, 0.9);
      for (let k = 0; k < 4; k++) { const y = 1380 - k * 70, w = 760 - k * 90; const hi = k === 2 && t > ev.tercer;
        G.rrect(ctx, 540 - w / 2, y, w, 72, 6, { fill: hi ? '#E8C890' : '#8A8090', seed: 1810 + k }); if (hi) glow(ctx, 540, y + 30, 330, 'rgba(255,190,90,0.5)', flick(t, 3)); }
      const sy = 1380 - 2 * 70 + 6; const kk = clamp((t - ev.beso7 + 0.4) / 0.4);
      P(ctx, { x: lerp(440, 470, kk), y: sy, s: 0.62, style: NOVIA, eyes: kk > 0.5 ? 'closed' : 'happy', mouth: 'smile', headRot: 0.2 * kk, blush: 1, tb: t });
      P(ctx, { x: lerp(640, 610, kk), y: sy, s: 0.66, style: NOVIO, eyes: kk > 0.5 ? 'closed' : 'happy', mouth: 'smile', headRot: -0.2 * kk, tb: t + 1 });
      if (kk >= 1) corazones(ctx, 540, sy - 440, t, ev.beso7, 6, 1.3);
      fog(ctx, t, 1300, 0.15); noche(ctx, 0.25); vineta(ctx);
      titulo(ctx, 'EL TERCER', W / 2, 290, t, ev.tercer - 0.2, { size: 100 }); titulo(ctx, 'ESCALÓN', W / 2, 410, t, ev.tercer + 0.2, { size: 100, color: '#FFFFFF' });
    } },
    // 13 buena o mala suerte
    { at: ev.dicen - 0.15, in: 'wipe', cam: Shots.push(1.0, 1.05), draw(ctx, t) {
      sky(ctx, t, 540, 330);
      empedrado(ctx, 1300);
      G.line(ctx, [[540, 600], [540, 1300]], { lw: 6, color: 'rgba(255,255,255,0.4)', seed: 1900 });
      P(ctx, { x: 200, y: FLOOR, s: 0.55, style: NOVIA, eyes: 'happy', mouth: 'grin', blush: 1, tb: t }); P(ctx, { x: 360, y: FLOOR, s: 0.58, style: NOVIO, eyes: 'happy', mouth: 'grin', gesture: 'cheer', tb: t });
      for (let k = 0; k < 6; k++) G.star(ctx, 110 + k * 65, 840 + Math.sin(t * 3 + k) * 25 - (k % 2) * 60, 22, { fill: GOLD, rot: t + k, seed: 1910 + k });
      titulo(ctx, 'CON BESO', 280, 640, t, ev.dicen, { size: 66 }); nota(ctx, 'años de buena suerte', 280, 730, t, ev.dicen + 0.8, { size: 46, color: WARM });
      if (t > ev.mala - 0.2) { P(ctx, { x: 800, y: FLOOR, s: 0.6, style: SOLO, eyes: 'sad', brows: 'worried', mouth: 'wavy', tb: t });
        const cy = 820; for (let k = 0; k < 4; k++) G.ellipse(ctx, 720 + k * 55, cy - (k % 2) * 30, 70, 50, { fill: '#5A5A70', seed: 1920 + k });
        for (let k = 0; k < 10; k++) { const ph = ((t * 1.6 + k / 10) % 1); G.line(ctx, [[700 + k * 22, cy + 40 + ph * 300], [690 + k * 22, cy + 80 + ph * 300]], { lw: 4, color: '#9FC3FF', seed: 1930 + k }); }
        titulo(ctx, 'SIN BESO', 800, 640, t, ev.mala - 0.2, { size: 66, color: '#C9D4FF', glow: 'rgba(120,140,255,0.8)' }); nota(ctx, 'años de mala suerte', 800, 730, t, ev.mala + 0.9, { size: 46, color: '#C9D4FF' }); }
      noche(ctx, 0.2); vineta(ctx);
      nota(ctx, 'dicen…', W / 2, 330, t, ev.dicen, { size: 84, color: '#FFFFFF' });
    } },
    // 14 cierre
    { at: s[8] - 0.15, in: 'fade', draw(ctx, t) {
      const fin = t > ev.sigueme - 0.2;
      const g = callejon(ctx, t, { gap: 90, velas: true, farolL: true, carmen: { eyes: 'happy', mouth: 'smile', blush: 1, headRot: 0.15 }, luis: { eyes: 'happy', mouth: 'smile', headRot: -0.15, gesture: fin ? 'wave' : undefined } });
      vela(ctx, g.eR + 150, g.balY - 112, t, 0.6, true, 530);
      corazones(ctx, 540, g.balY - 260, t, s[8], 6);
      fog(ctx, t); noche(ctx, 0.3); vineta(ctx);
      if (!fin) { titulo(ctx, '¿A QUIÉN', W / 2, 290, t, s[8], { size: 96 }); titulo(ctx, 'LLEVARÍAS?', W / 2, 400, t, s[8] + 0.4, { size: 96, color: '#FF9FB5', glow: 'rgba(255,80,120,0.8)' });
        if (t > ev.etiq - 0.1) nota(ctx, '¡Etiquétalo!', W / 2, 1150, t, ev.etiq - 0.1, { size: 80, color: WARM }); }
      else { glow(ctx, W / 2, 420, 500, 'rgba(255,190,90,0.35)');
        titulo(ctx, 'Sígueme en', W / 2, 300, t, ev.sigueme - 0.2, { size: 76, color: '#FFFFFF' });
        titulo(ctx, 'ElRorey', W / 2, 470, t, ev.sigueme + 0.2, { size: 170, color: GOLD });
        nota(ctx, 'para más leyendas', W / 2, 1150, t, ev.sigueme + 0.7, { size: 64, color: WARM }); }
    } },
  ];
  function subs(ctx, t) {
    const L = S.subtitles.find((l) => t >= l.t && t < l.end); if (!L) return;
    const size = 58; ctx.save(); ctx.font = `700 ${size}px Inter`; ctx.textBaseline = 'middle';
    const ws = L.words; const sp = ctx.measureText(' ').width; const wd = ws.map((w) => ctx.measureText(w.w).width);
    const tw = wd.reduce((a, b) => a + b, 0) + sp * (ws.length - 1); const sc = tw > 960 ? 960 / tw : 1;
    ctx.translate(W / 2, 1430); ctx.scale(sc, sc);
    ctx.fillStyle = 'rgba(0,0,0,0.85)'; ctx.beginPath(); ctx.roundRect(-tw / 2 - 30, -size * 0.85, tw + 60, size * 1.7, 30); ctx.fill();
    let cur = -1; ws.forEach((w, i) => { if (t >= w.t) cur = i; });
    let x = -tw / 2; ws.forEach((w, i) => { ctx.fillStyle = i === cur ? '#FFD84A' : '#FFFFFF'; ctx.fillText(w.w, x, 4); x += wd[i] + sp; });
    ctx.restore();
  }
  const film = Shots.film(shots, { end: S.DURATION });
  Studio.film({
    fadeOut: 0.6,
    post: { paper: 0.3, grain: 0.05, vignette: 0.2 },
    draw(ctx, t) {
      film(ctx, t);
      G.decor(() => subs(ctx, t));
      ctx.save(); ctx.globalAlpha = 0.6; ctx.font = 'bold 34px Inter, DejaVu Sans, sans-serif'; ctx.fillStyle = '#FFFFFF'; ctx.textAlign = 'right'; ctx.textBaseline = 'top';
      ctx.shadowColor = 'rgba(0,0,0,0.85)'; ctx.shadowBlur = 8; ctx.fillText('@ElRorey', W - 40, 60); ctx.restore();
    },
  });
})();
