(function () {
  const U = globalThis.U, G = globalThis.G, Ch = globalThis.Ch, S = globalThis.SCORE, Studio = globalThis.Studio, Shots = globalThis.Shots;
  const { clamp, lerp, ease } = U; const ev = S.ev; const W = G.W, H = G.H; const s = ev.s;
  const WHITE = '#F4F1E8', YEL = '#FFE066', PINK = '#FF8FB1', BLUE = '#8FD3FF', GREEN = '#A8E6A1', ORANGE = '#FFB36B', PURP = '#C9A7FF', RED = '#FF7B7B';
  const FLOOR = 1300;
  const pop = (t, t0, d = 0.35) => ease.outBack(clamp((t - t0) / d), 2.2);
  const board = (ctx) => G.bg(ctx, '#2E4638');
  // chalk text that writes itself letter by letter
  function write(ctx, txt, x, y, t, t0, o = {}) {
    if (t < t0) return; const n = Math.min(txt.length, Math.floor((t - t0) / (o.speed || 0.045)) + 1);
    const size = o.size || 96; const fam = o.fam || 'Permanent Marker';
    const full = G.measure(ctx, txt, size, fam, 400); const part = txt.slice(0, n);
    const al = o.align || 'center'; const x0 = al === 'center' ? x - full / 2 : x;
    ctx.save(); ctx.translate(x0, y); ctx.rotate(o.rot || 0);
    G.text(ctx, part, 0, 0, { size, fam, weight: 400, color: o.color || WHITE, align: 'left' });
    if (o.under && n === txt.length) G.line(ctx, [[-10, size * 0.25], [full * clamp((t - t0 - txt.length * 0.045) / 0.4) + 10, size * 0.28]], { lw: 7, color: o.under, seed: 9 });
    ctx.restore();
  }
  function note(ctx, txt, x, y, t, t0, o = {}) { const k = pop(t, t0, 0.3); if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.rotate(o.rot || -0.04); ctx.scale(k, k);
    G.text(ctx, txt, 0, 0, { size: o.size || 70, fam: 'Caveat', weight: 700, color: o.color || YEL, align: 'center' }); ctx.restore(); }
  function arrow(ctx, a, b, col, seed, p = 1) { const bx = lerp(a[0], b[0], p), by = lerp(a[1], b[1], p); G.line(ctx, [a, [bx, by]], { lw: 8, color: col, seed });
    if (p >= 1) { const ang = Math.atan2(b[1] - a[1], b[0] - a[0]); G.line(ctx, [[b[0] - 40 * Math.cos(ang - 0.5), b[1] - 40 * Math.sin(ang - 0.5)], b, [b[0] - 40 * Math.cos(ang + 0.5), b[1] - 40 * Math.sin(ang + 0.5)]], { lw: 8, color: col, seed: seed + 1 }); } }
  // calendar character with a face
  function calendario(ctx, x, y, sc, t, o = {}) {
    ctx.save(); ctx.translate(x, y); ctx.scale(sc * (1 + (o.sq || 0) * 0.12), sc * (1 - (o.sq || 0) * 0.12));
    const bob = Math.sin(t * 4) * 6;
    G.line(ctx, [[-60, 0], [-70, 120]], { lw: 12, color: WHITE, seed: 31 }); G.line(ctx, [[60, 0], [72, 120]], { lw: 12, color: WHITE, seed: 32 });
    G.line(ctx, [[-170, -260 + bob], [-250, -330 + Math.sin(t * 5) * 30]], { lw: 12, color: WHITE, seed: 33 });
    G.line(ctx, [[170, -260 + bob], [250, -200 - Math.sin(t * 5) * 30]], { lw: 12, color: WHITE, seed: 34 });
    G.rrect(ctx, -180, -460 + bob, 360, 460, 26, { fill: '#F7F3EA', seed: 35 });
    G.rrect(ctx, -180, -460 + bob, 360, 110, 26, { fill: o.top || RED, seed: 36 });
    G.text(ctx, o.mes || 'ENERO', 0, -385 + bob, { size: 54, fam: 'Permanent Marker', color: '#FFFFFF', align: 'center' });
    G.text(ctx, o.num || '1', 0, -150 + bob, { size: 170, fam: 'Permanent Marker', color: '#2E4638', align: 'center' });
    const blink = (t % 3.1) < 0.12;
    for (const ex of [-70, 70]) { if (blink) G.line(ctx, [[ex - 18, -290 + bob], [ex + 18, -290 + bob]], { lw: 6, color: '#2E4638', seed: 37 + ex });
      else { G.ellipse(ctx, ex, -290 + bob, 20, 24, { fill: '#FFFFFF', lw: 4, seed: 38 + ex }); G.ellipse(ctx, ex + (o.look || 0) * 8, -286 + bob, 9, 11, { fill: '#2E4638', lw: 0, seed: 39 + ex }); } }
    if (o.mouth === 'o') G.ellipse(ctx, 0, -70 + bob, 26, 30, { fill: '#7A2433', lw: 4, seed: 40 });
    else G.line(ctx, [[-50, -80 + bob], [0, -50 + bob], [50, -80 + bob]], { lw: 6, color: '#2E4638', seed: 41 });
    ctx.restore();
  }
  // Jano: two faces on one head (invented character), toga with purple trim
  function jano(ctx, x, y, sc, t, o = {}) {
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc);
    const b = Math.sin(t * 2.2) * 5;
    G.line(ctx, [[-40, 0], [-45, -150]], { lw: 14, color: '#E9C9A3', seed: 50 }); G.line(ctx, [[40, 0], [46, -150]], { lw: 14, color: '#E9C9A3', seed: 51 });
    G.poly(ctx, [[-150, -140], [150, -140], [110, -520 + b], [-110, -520 + b]], { fill: '#F4F1E8', seed: 52 });
    G.line(ctx, [[-150, -150], [150, -150]], { lw: 14, color: PURP, seed: 53 }); G.line(ctx, [[-100, -500 + b], [120, -170]], { lw: 12, color: PURP, seed: 54 });
    // arm with key
    const ka = Math.sin(t * 2) * 0.15;
    G.line(ctx, [[110, -460 + b], [230, -400 + b + ka * 80]], { lw: 16, color: '#E9C9A3', seed: 55 });
    G.ellipse(ctx, 260, -420 + b + ka * 80, 30, 30, { fill: 'transparent', stroke: YEL, lw: 9, seed: 56 }); G.line(ctx, [[270, -390 + b + ka * 80], [300, -250 + b]], { lw: 10, color: YEL, seed: 57 });
    G.line(ctx, [[300, -270 + b], [330, -270 + b]], { lw: 10, color: YEL, seed: 58 });
    G.line(ctx, [[-110, -460 + b], [-220, -380 + b]], { lw: 16, color: '#E9C9A3', seed: 59 });
    // head
    const hy = -640 + b; G.ellipse(ctx, 0, hy, 150, 135, { fill: '#E9C9A3', seed: 60 });
    G.line(ctx, [[0, hy - 135], [0, hy + 130]], { lw: 3, color: 'rgba(120,80,60,0.6)', seed: 61 });
    // laurel
    for (let k = 0; k < 7; k++) { const a = Math.PI * (1.1 + k * 0.13); G.ellipse(ctx, Math.cos(a) * 150, hy + Math.sin(a) * 130, 22, 12, { fill: GREEN, seed: 62 + k }); }
    const turn = o.turn || 0; // which face is "active"
    const blinkL = (t % 2.6) < 0.12, blinkR = ((t + 1.3) % 2.6) < 0.12;
    // left face (past, nostalgic)
    if (blinkL) G.line(ctx, [[-110, hy - 15], [-70, hy - 15]], { lw: 6, color: '#3A2A20', seed: 70 }); else G.line(ctx, [[-110, hy - 10], [-90, hy - 24], [-70, hy - 10]], { lw: 6, color: '#3A2A20', seed: 70 });
    G.poly(ctx, [[-150, hy + 5], [-185, hy + 30], [-148, hy + 40]], { fill: '#E9C9A3', seed: 71 });
    G.line(ctx, [[-120, hy + 70], [-95, hy + 82 + (turn < 0 ? 10 : 0)], [-70, hy + 72]], { lw: 6, color: '#7A2433', seed: 72 });
    G.line(ctx, [[-130, hy + 90], [-60, hy + 120]], { lw: 10, color: '#BFBFBF', seed: 73 });
    // right face (future, excited)
    if (blinkR) G.line(ctx, [[70, hy - 15], [110, hy - 15]], { lw: 6, color: '#3A2A20', seed: 74 }); else { G.ellipse(ctx, 90, hy - 15, 16, 20, { fill: '#FFFFFF', lw: 4, seed: 75 }); G.ellipse(ctx, 96, hy - 13, 8, 10, { fill: '#3A2A20', lw: 0, seed: 76 }); }
    G.poly(ctx, [[150, hy + 5], [185, hy + 30], [148, hy + 40]], { fill: '#E9C9A3', seed: 77 });
    G.ellipse(ctx, 95, hy + 75, 28, 18 + (turn > 0 ? 8 : 0), { fill: '#7A2433', lw: 4, seed: 78 });
    ctx.restore();
  }
  function puerta(ctx, x, y, sc, open) { ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc);
    G.rrect(ctx, -110, -380, 220, 380, 100, { fill: '#2A3A30', seed: 80 });
    ctx.save(); ctx.translate(-110, 0); ctx.scale(1 - open * 0.7, 1); G.rrect(ctx, 0, -380, 220, 380, 100, { fill: '#B07A4A', seed: 81 }); G.ellipse(ctx, 180, -190, 12, 12, { fill: YEL, seed: 82 }); ctx.restore();
    if (open > 0.3) G.rays(ctx, 0, -190, { n: 10, r0: 60, r1: 260, color: 'rgba(255,224,102,0.35)', lw: 18 });
    ctx.restore(); }
  function templo(ctx, x, y, sc) { ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc);
    G.poly(ctx, [[-400, -560], [400, -560], [0, -760]], { fill: ORANGE, seed: 90 });
    G.rrect(ctx, -420, -580, 840, 40, 6, { fill: WHITE, seed: 91 });
    for (let k = 0; k < 6; k++) { const cx = -340 + k * 136; G.rrect(ctx, cx - 30, -540, 60, 500, 8, { fill: '#E8E2D2', seed: 92 + k, hatch: { color: 'rgba(0,0,0,0.15)', gap: 14, angle: 1.57 } }); }
    G.rrect(ctx, -440, -40, 880, 40, 6, { fill: WHITE, seed: 99 }); ctx.restore(); }
  function sol(ctx, x, y, r, t) { G.rays(ctx, x, y, { n: 12, r0: r * 1.2, r1: r * 2, color: YEL, lw: 10, spin: t * 0.3 }); G.ellipse(ctx, x, y, r, r, { fill: YEL, seed: 100 }); }
  function rueda(ctx, cx, cy, R, t, hi, labels) {
    const n = labels.length;
    for (let k = 0; k < n; k++) { const a0 = -Math.PI / 2 + k / n * Math.PI * 2, a1 = a0 + Math.PI * 2 / n;
      const pts = [[cx, cy]]; for (let j = 0; j <= 6; j++) { const a = lerp(a0, a1, j / 6); pts.push([cx + Math.cos(a) * R, cy + Math.sin(a) * R]); }
      const on = hi(k); G.poly(ctx, pts, { fill: on ? on : 'rgba(255,255,255,0.08)', seed: 110 + k });
      const am = (a0 + a1) / 2; G.text(ctx, labels[k], cx + Math.cos(am) * R * 0.7, cy + Math.sin(am) * R * 0.7 + 14, { size: 40, fam: 'Permanent Marker', color: WHITE, align: 'center' }); }
  }
  function persona(ctx, o) { Ch.person(ctx, Object.assign({ pose: 'stand', s: 1 }, o)); }
  const CONSUL = { skin: '#E3B48C', hair: '#3A2A20', hairStyle: 'short', outfit: 'thobe', robe: '#F4F1E8', trim: '#C9A7FF' };
  const CONSUL2 = { skin: '#D9A57A', hair: '#6B5B4B', hairStyle: 'short', facialHair: 'trimmed', outfit: 'thobe', robe: '#F4F1E8', trim: '#FF7B7B' };
  const ASTRO = { skin: '#E3B48C', hair: '#BFBFBF', hairStyle: 'short', facialHair: 'full', outfit: 'thobe', robe: '#3D5A9A' };
  const NINA = { skin: '#C99068', hair: '#2A1A12', hairStyle: 'bun', outfit: 'dress', shirt: '#FF8FB1' };
  const PAPA = { skin: '#B97B50', hair: '#1E1410', hairStyle: 'short', facialHair: 'mustache', outfit: 'shirt', shirt: '#8FD3FF', bottoms: 'pants', shorts: '#2E3550' };
  globalThis.CAST = { CONSUL, CONSUL2, ASTRO, NINA, PAPA };
  function hojaCal(ctx, x, y, mes, dia, col, t, t0, seed) { const k = pop(t, t0, 0.35); if (k <= 0) return;
    ctx.save(); ctx.translate(x, y); ctx.rotate((seed % 2 ? 0.05 : -0.05) + Math.sin(t * 3 + seed) * 0.02); ctx.scale(k, k);
    G.rrect(ctx, -150, -170, 300, 340, 20, { fill: '#F7F3EA', seed });
    G.rrect(ctx, -150, -170, 300, 90, 20, { fill: col, seed: seed + 1 });
    G.text(ctx, mes, 0, -112, { size: 44, fam: 'Permanent Marker', color: '#FFFFFF', align: 'center' });
    G.text(ctx, dia, 0, 80, { size: dia.length > 3 ? 72 : 130, fam: 'Permanent Marker', color: '#2E4638', align: 'center' }); ctx.restore(); }
  function fuegos(ctx, t, t0) { [[220, 420, PINK], [820, 360, YEL], [540, 560, BLUE], [330, 700, GREEN], [760, 650, ORANGE]].forEach(([x, y, c], k) => {
    const ph = ((t - t0 + k * 0.5) % 2.5) / 2.5; const r = ph * 170; for (let j = 0; j < 12; j++) { const a = j / 12 * Math.PI * 2; G.line(ctx, [[x + Math.cos(a) * r * 0.5, y + Math.sin(a) * r * 0.5], [x + Math.cos(a) * r, y + Math.sin(a) * r]], { lw: 6, color: c, seed: 300 + k * 13 + j, alpha: 1 - ph }); } }); }
  const T3D = []; // templo 3D de Blender (líneas Freestyle en gis), 18 cuadros de ida y vuelta a 12 fps
  function templo3d(ctx, t) { if (!T3D.length) return; let f = Math.floor(t * 12) % 34; if (f > 17) f = 34 - f; const im = T3D[f]; if (!im) return;
    ctx.save(); ctx.globalCompositeOperation = 'lighten'; ctx.drawImage(im, 0, 0, W, H); ctx.restore(); }
  const shots = [
    { at: 0, cam: Shots.push(1.06, 1.0), draw(ctx, t) { board(ctx);
      if (t < ev.marzo - 0.2) {
        write(ctx, '1 DE ENERO', W / 2, 360, t, 0.05, { size: 120, color: WHITE, speed: 0.03 });
        const x = clamp((t - 1.6) / 0.4); if (x > 0) { G.line(ctx, [[180, 250], [lerp(180, 900, x), lerp(250, 420, x)]], { lw: 16, color: RED, seed: 3 }); if (x >= 1) G.line(ctx, [[900, 250], [lerp(900, 180, clamp((t - 2) / 0.3)), lerp(250, 420, clamp((t - 2) / 0.3))]], { lw: 16, color: RED, seed: 4 }); }
        calendario(ctx, W / 2, FLOOR - 120, 1.1, t, { mouth: t > 1.8 ? 'o' : 'smile', sq: Math.max(0, 1 - Math.abs(t - 1.9) * 4) });
        note(ctx, '¿AÑO NUEVO?', W / 2, 560, t, 0.6, { size: 90, color: YEL });
      } else {
        write(ctx, 'EL AÑO EMPEZABA', W / 2, 330, t, ev.marzo - 0.2, { size: 84, speed: 0.03 });
        write(ctx, 'EN MARZO', W / 2, 470, t, ev.marzo + 0.4, { size: 130, color: GREEN, under: YEL, speed: 0.04 });
        calendario(ctx, W / 2, FLOOR - 120, 1.1 * pop(t, ev.marzo - 0.2), t, { mes: 'MARZO', top: '#4CAF50', num: '1', look: Math.sin(t * 2), sq: Math.abs(Math.sin(t * 5)) * 0.3 });
      } } },
    { at: s[1] - 0.15, in: 'wipe', cam: Shots.push(1.0, 1.05), draw(ctx, t) { board(ctx);
      if (t < ev.meses - 0.2) {
        write(ctx, 'EN LATÍN…', W / 2, 280, t, s[1], { size: 90, color: YEL });
        [['SEPTIEMBRE', 'septem = 7', PINK], ['OCTUBRE', 'octo = 8', BLUE], ['NOVIEMBRE', 'novem = 9', GREEN], ['DICIEMBRE', 'decem = 10', ORANGE]].forEach(([m, l, c], k) => {
          const t0 = s[1] + k * 0.55; write(ctx, m, 90, 520 + k * 190, t, t0, { size: 78, align: 'left', color: c, speed: 0.025 });
          note(ctx, l, 830, 515 + k * 190, t, ev.latin - 0.3 + k * 0.25, { size: 64, color: WHITE, rot: 0.03 }); });
      } else {
        write(ctx, 'CALENDARIO ROMANO', W / 2, 280, t, ev.meses - 0.2, { size: 76, color: YEL, speed: 0.025 });
        const L = ['MAR', 'ABR', 'MAY', 'JUN', 'JUL', 'AGO', '7', '8', '9', '10']; const k0 = Math.floor((t - ev.meses) / 0.35);
        rueda(ctx, W / 2, 800, 360, t, (k) => (k >= 6 && k - 6 <= k0) ? [PINK, BLUE, GREEN, ORANGE][k - 6] : (k === 0 ? 'rgba(168,230,161,0.5)' : null), L);
        note(ctx, '¡empieza aquí!', 760, 360, t, ev.meses + 0.8, { size: 60, color: GREEN, rot: 0.06 });
        arrow(ctx, [640, 380], [580, 470], GREEN, 120, clamp((t - ev.meses - 0.8) / 0.3));
      } } },
    { at: s[2] - 0.15, in: 'wipe', cam: Shots.push(1.0, 1.06), draw(ctx, t) { board(ctx);
      if (t < ev.caras - 0.2) {
        write(ctx, 'ENERO = JANO', W / 2, 290, t, ev.jano - 0.3, { size: 100, color: YEL, under: PINK, speed: 0.035 });
        note(ctx, 'dios de los comienzos y las puertas', W / 2, 420, t, ev.jano + 0.6, { size: 54, color: WHITE, rot: 0 });
        puerta(ctx, 830, FLOOR - 40, 1.0, clamp((t - ev.jano - 0.4) / 0.8));
        jano(ctx, 400, FLOOR - 40, 1.05, t, {});
      } else {
        jano(ctx, W / 2, FLOOR - 40, 1.2, t, { turn: Math.sin(t * 2.5) });
        write(ctx, 'DOS CARAS', W / 2, 260, t, ev.caras - 0.2, { size: 100, color: YEL, speed: 0.04 });
        note(ctx, '← PASADO', 190, 900, t, ev.caras + 1.0, { size: 70, color: BLUE, rot: 0 });
        note(ctx, 'FUTURO →', 890, 900, t, ev.caras + 1.8, { size: 70, color: PINK, rot: 0 });
      } } },
    { at: s[3] - 0.15, in: 'wipe', cam: Shots.push(1.0, 1.05), draw(ctx, t) { board(ctx);
      if (t < ev.guerra - 0.2) {
        write(ctx, '153 a. C.', W / 2, 300, t, s[3], { size: 140, color: YEL, under: WHITE, speed: 0.06 });
        templo3d(ctx, t);
        persona(ctx, { x: 330, y: FLOOR + 10, s: 0.75, style: CONSUL, eyes: 'happy', mouth: 'smile', gesture: 'point', headRot: Math.sin(t * 2) * 0.05 });
        persona(ctx, { x: 760, y: FLOOR + 10, s: 0.75, style: CONSUL2, eyes: 'normal', mouth: (t * 3) % 2 < 1 ? 'open' : 'smile', gesture: 'wave', headRot: -0.05 });
        note(ctx, '¡desde el 1 de enero!', W / 2, 470, t, ev.consules + 0.6, { size: 70, color: PINK, rot: -0.03 });
        note(ctx, 'cónsules', W / 2, 1240, t, ev.consules, { size: 60, color: WHITE, rot: 0 });
      } else {
        write(ctx, '¿POR QUÉ?', W / 2, 320, t, ev.guerra - 0.2, { size: 110, color: YEL, speed: 0.05 });
        note(ctx, 'se cree que por una guerra', W / 2, 520, t, ev.guerra + 0.3, { size: 64, color: WHITE, rot: -0.03 });
        note(ctx, '(en Hispania)', W / 2, 620, t, ev.guerra + 0.8, { size: 56, color: ORANGE, rot: 0.03 });
        hojaCal(ctx, 330, 960, 'MARZO', '✗', '#4CAF50', t, ev.guerra, 150); hojaCal(ctx, 750, 960, 'ENERO', '1', RED, t, ev.guerra + 0.4, 152);
        arrow(ctx, [490, 960], [590, 960], YEL, 160, clamp((t - ev.guerra - 0.6) / 0.3));
      } } },
    { at: s[4] - 0.15, in: 'wipe', cam: Shots.push(1.0, 1.05), draw(ctx, t) { board(ctx);
      if (t < ev.anio45 - 0.2) {
        sol(ctx, 820, 470, 90, t);
        write(ctx, 'JULIO CÉSAR', 90, 330, t, s[4], { size: 82, align: 'left', color: WHITE, speed: 0.03 });
        write(ctx, '+ SOSÍGENES', 90, 450, t, ev.sosi - 0.2, { size: 82, align: 'left', color: BLUE, speed: 0.03 });
        persona(ctx, { x: 450, y: FLOOR, s: 1.0, style: ASTRO, eyes: 'happy', mouth: 'grin', gesture: 'pointUp', headRot: Math.sin(t * 1.6) * 0.06, blink: (t % 3) < 0.12 });
        note(ctx, 'astrónomo', 760, 1180, t, ev.sosi + 0.5, { size: 64, color: YEL });
      } else {
        write(ctx, '45 a. C.', W / 2, 300, t, ev.anio45 - 0.2, { size: 140, color: YEL, under: WHITE, speed: 0.06 });
        write(ctx, 'CALENDARIO JULIANO', W / 2, 450, t, ev.anio45 + 0.5, { size: 70, color: WHITE, speed: 0.02 });
        calendario(ctx, W / 2, FLOOR - 80, 1.05 * pop(t, ev.anio45), t, { mouth: 'smile', sq: Math.abs(Math.sin(t * 4)) * 0.25 });
        note(ctx, '¡ya empieza en enero!', W / 2, 610, t, ev.anio45 + 2.2, { size: 66, color: GREEN, rot: -0.02 });
      } } },
    { at: s[5] - 0.15, in: 'wipe', cam: Shots.shake ? Shots.combine(Shots.push(1.0, 1.04)) : Shots.push(1.0, 1.04), draw(ctx, t) { board(ctx);
      write(ctx, 'EDAD MEDIA:', W / 2, 270, t, s[5], { size: 90, color: WHITE, speed: 0.04 });
      write(ctx, '¡UN DESORDEN!', W / 2, 400, t, s[5] + 1.2, { size: 110, color: RED, speed: 0.04 });
      hojaCal(ctx, 230, 760, 'INGLATERRA', '25 MAR', PINK, t, ev.ingl, 170);
      hojaCal(ctx, 560, 900, 'VENECIA', '1 MAR', BLUE, t, ev.ven, 172);
      hojaCal(ctx, 870, 760, 'FRANCIA', 'PASCUA', ORANGE, t, ev.fra, 174);
      if (t > ev.fra + 0.6) calendario(ctx, W / 2, FLOOR + 10, 0.55, t, { mouth: 'o', look: Math.sin(t * 6), sq: Math.abs(Math.sin(t * 8)) * 0.4 });
    } },
    { at: s[6] - 0.15, in: 'wipe', cam: Shots.push(1.0, 1.06), draw(ctx, t) { board(ctx);
      if (t < ev.ingl2 - 0.2) {
        write(ctx, '1582', W / 2, 330, t, s[6], { size: 170, color: YEL, under: WHITE, speed: 0.08 });
        write(ctx, 'CALENDARIO GREGORIANO', W / 2, 480, t, ev.greg, { size: 64, color: WHITE, speed: 0.02 });
        note(ctx, '(del papa Gregorio XIII)', W / 2, 570, t, ev.greg + 0.6, { size: 54, color: BLUE, rot: 0 });
        calendario(ctx, W / 2, FLOOR - 60, 0.95, t, { mouth: 'smile', sq: Math.abs(Math.sin(t * 4)) * 0.25 });
        [[200, 900], [880, 880], [180, 1180], [900, 1160]].forEach(([x, y], k) => G.star(ctx, x, y + Math.sin(t * 3 + k) * 10, 26, { fill: [YEL, PINK, GREEN, BLUE][k], rot: t + k }));
      } else {
        write(ctx, 'INGLATERRA', W / 2, 300, t, ev.ingl2 - 0.2, { size: 100, color: PINK, speed: 0.04 });
        write(ctx, 'HASTA 1752', W / 2, 460, t, ev.ingl2 + 0.6, { size: 130, color: YEL, under: WHITE, speed: 0.05 });
        persona(ctx, { x: W / 2, y: FLOOR, s: 0.95, style: PAPA, eyes: 'normal', mouth: 'o', gesture: 'shrug', headRot: Math.sin(t * 2) * 0.06 });
        note(ctx, '¡170 años después!', W / 2, 640, t, ev.ingl2 + 1.4, { size: 62, color: WHITE, rot: -0.03 });
      } } },
    { at: s[7] - 0.15, in: 'wipe', draw(ctx, t) { board(ctx);
      fuegos(ctx, t, s[7]);
      if (t < ev.sigueme - 0.2) {
        write(ctx, '¡FELIZ AÑO NUEVO!', W / 2, 300, t, s[7], { size: 96, color: YEL, speed: 0.03 });
        jano(ctx, 330, FLOOR - 30, 0.85, t, { turn: Math.sin(t * 3) });
        persona(ctx, { x: 790, y: FLOOR, s: 0.7, style: NINA, eyes: 'happy', mouth: 'grin', gesture: 'cheer' });
        if (t > ev.sabias - 0.2) note(ctx, '¿Tú sabías esto?', W / 2, 520, t, ev.sabias - 0.2, { size: 84, color: PINK, rot: -0.04 });
      } else {
        G.rays(ctx, W / 2, 760, { n: 16, r0: 200, r1: 1300, color: 'rgba(255,224,102,0.2)', lw: 28, spin: t * 0.2 });
        write(ctx, 'Sígueme en', W / 2, 520, t, ev.sigueme - 0.2, { size: 80, color: WHITE, speed: 0.03 });
        const k = pop(t, ev.sigueme + 0.2, 0.4); if (k > 0) { ctx.save(); ctx.translate(W / 2, 720); ctx.scale(k, k); G.text(ctx, 'ElRorey', 0, 0, { size: 190, fam: 'Permanent Marker', color: YEL, align: 'center' }); ctx.restore(); }
        calendario(ctx, W / 2, FLOOR, 0.6, t, { mouth: 'smile', sq: Math.abs(Math.sin(t * 5)) * 0.3 });
        note(ctx, 'para más curiosidades', W / 2, 860, t, ev.sigueme + 0.6, { size: 56, color: WHITE, rot: 0 });
      } } },
  ];
  function subs(ctx, t) {
    const L = S.subtitles.find((l) => t >= l.t && t < l.end); if (!L) return;
    const size = 58; ctx.save(); ctx.font = `700 ${size}px Inter`; ctx.textBaseline = 'middle';
    const ws = L.words; const sp = ctx.measureText(' ').width; const wd = ws.map((w) => ctx.measureText(w.w).width);
    let tw = wd.reduce((a, b) => a + b, 0) + sp * (ws.length - 1); let sc = tw > 960 ? 960 / tw : 1;
    ctx.translate(W / 2, 1420); ctx.scale(sc, sc);
    ctx.fillStyle = 'rgba(0,0,0,0.85)'; ctx.beginPath(); ctx.roundRect(-tw / 2 - 30, -size * 0.85, tw + 60, size * 1.7, 30); ctx.fill();
    let cur = -1; ws.forEach((w, i) => { if (t >= w.t) cur = i; });
    let x = -tw / 2; ws.forEach((w, i) => { ctx.fillStyle = i === cur ? '#FFD84A' : '#FFFFFF'; ctx.fillText(w.w, x, 4); x += wd[i] + sp; });
    ctx.restore();
  }
  const film = Shots.film(shots, { end: S.DURATION });
  Studio.film({
    fadeOut: 0.6,
    async init() { for (let i = 0; i < 18; i++) T3D[i] = await Studio.loadImage('assets/t' + String(i).padStart(3, '0') + '.png'); },
    draw(ctx, t) {
      film(ctx, t);
      G.decor(() => subs(ctx, t));
      ctx.save(); ctx.globalAlpha = 0.6; ctx.font = 'bold 34px Inter, DejaVu Sans, sans-serif'; ctx.fillStyle = '#FFFFFF'; ctx.textAlign = 'right'; ctx.textBaseline = 'top';
      ctx.shadowColor = 'rgba(0,0,0,0.85)'; ctx.shadowBlur = 8; ctx.fillText('@ElRorey', W - 40, 60); ctx.restore();
    },
  });
})();
