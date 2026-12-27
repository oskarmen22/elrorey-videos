(function () {
  const U = globalThis.U, G = globalThis.G, Ch = globalThis.Ch, S = globalThis.SCORE, Studio = globalThis.Studio, Shots = globalThis.Shots, Subs = globalThis.Subs, Data = globalThis.Data;
  const { clamp, lerp, ease } = U; const ev = S.ev; const W = G.W, H = G.H;
  const INK = '#2A2320', CREAM = '#F6F0E2', GOLD = '#F2B84B', TEAL = '#3D7A74', PINK = '#E8718D', ORANGE = '#E0703E', NAVY = '#27305C';
  const GR = '#8CC63F', GRD = '#5E9A2C', PURPLE = '#7B4B94';
  const pop = (t, t0, d = 0.35) => ease.outBack(clamp((t - t0) / d), 2.2);
  const FLOOR = 1290; // keep bottom 22% quiet (subtitles at ~1400)
  // ---------- a grape character ----------
  function uva(ctx, o) {
    const { x, y, r = 50, t = 0, col = GR, face = 'happy', seed = 1, sq = 0, look = 0, mouth = 'smile' } = o;
    const sx = 1 + sq * 0.18, sy = 1 - sq * 0.18;
    ctx.save(); ctx.translate(x, y); ctx.scale(sx, sy);
    G.ellipse(ctx, 0, 0, r, r * 1.05, { fill: col, lw: 4, seed, hatch: { color: 'rgba(40,80,20,0.25)', gap: 7, angle: 0.6 } });
    G.ellipse(ctx, -r * 0.35, -r * 0.4, r * 0.2, r * 0.13, { fill: 'rgba(255,255,255,0.75)', lw: 0, seed: seed + 1 });
    const ex = r * 0.32, ey = -r * 0.08, lx = look * r * 0.08;
    if (face === 'happy') { G.line(ctx, [[-ex - 10, ey + 4], [-ex, ey - 6], [-ex + 10, ey + 4]], { lw: 5, seed: seed + 2 }); G.line(ctx, [[ex - 10, ey + 4], [ex, ey - 6], [ex + 10, ey + 4]], { lw: 5, seed: seed + 3 }); }
    else { const er = face === 'wide' ? r * 0.17 : r * 0.12; G.ellipse(ctx, -ex + lx, ey, er, er, { fill: '#fff', lw: 3, seed: seed + 2 }); G.ellipse(ctx, ex + lx, ey, er, er, { fill: '#fff', lw: 3, seed: seed + 3 }); G.ellipse(ctx, -ex + lx * 2, ey, er * 0.5, er * 0.5, { fill: INK, lw: 0, seed: seed + 4 }); G.ellipse(ctx, ex + lx * 2, ey, er * 0.5, er * 0.5, { fill: INK, lw: 0, seed: seed + 5 }); }
    if (mouth === 'laugh') G.ellipse(ctx, 0, r * 0.38, r * 0.3, r * 0.22, { fill: '#7A2433', lw: 4, seed: seed + 6 });
    else if (mouth === 'o') G.ellipse(ctx, 0, r * 0.4, r * 0.12, r * 0.15, { fill: '#7A2433', lw: 4, seed: seed + 6 });
    else G.line(ctx, [[-r * 0.25, r * 0.3], [0, r * 0.45], [r * 0.25, r * 0.3]], { lw: 5, seed: seed + 6 });
    G.ellipse(ctx, -r * 0.58, r * 0.22, r * 0.12, r * 0.07, { fill: 'rgba(232,113,141,0.55)', lw: 0, seed: seed + 7 });
    G.ellipse(ctx, r * 0.58, r * 0.22, r * 0.12, r * 0.07, { fill: 'rgba(232,113,141,0.55)', lw: 0, seed: seed + 8 });
    ctx.restore();
  }
  function racimo(ctx, cx, cy, r, t, n = 12, opt = {}) {
    const rows = [4, 3, 3, 2]; const pts = []; rows.forEach((c, ri) => { for (let j = 0; j < c; j++) pts.push([cx + (j - (c - 1) / 2) * r * 1.75, cy + ri * r * 1.5]); });
    G.line(ctx, [[cx, cy - r * 1.1], [cx + 8, cy - r * 2.3]], { lw: 12, color: '#7A4A22', seed: 70 });
    G.poly(ctx, [[cx + 4, cy - r * 2], [cx + r * 1.7, cy - r * 2.8], [cx + r * 0.7, cy - r * 1.5]], { fill: '#4E8A3A', lw: 4, seed: 71 });
    pts.slice(0, n).forEach((p, k) => {
      const b = Math.sin(t * 3 + k) * 3;
      uva(ctx, { x: p[0], y: p[1] + b, r, t, seed: 100 + k * 9, face: opt.faceAll ? (opt.face || 'happy') : (k === 5 ? (opt.face || 'happy') : 'none'), mouth: k === 5 ? (opt.mouth || 'smile') : 'none', col: opt.col || GR });
    });
  }
  function noFace(ctx) {}
  // plain grape (no face) override: face 'none' handled
  const _uva = uva;
  uva = function (ctx, o) { if (o.face === 'none') { const { x, y, r = 50, seed = 1, col = GR } = o; G.ellipse(ctx, x, y, r, r * 1.05, { fill: col, lw: 4, seed, hatch: { color: 'rgba(40,80,20,0.25)', gap: 7, angle: 0.6 } }); G.ellipse(ctx, x - r * 0.35, y - r * 0.4, r * 0.2, r * 0.13, { fill: 'rgba(255,255,255,0.75)', lw: 0, seed: seed + 1 }); return; } _uva(ctx, o); };
  function title(ctx, txt, x, y, t, t0, o = {}) {
    const s = pop(t, t0, 0.3); if (s <= 0) return;
    ctx.save(); ctx.translate(x, y); ctx.rotate(o.rot || -0.03); ctx.scale(s, s);
    const size = o.size || 110; const w = G.measure(ctx, txt, size, 'Bungee', 400) + 70;
    if (o.card !== false) G.tornPaper(ctx, -w / 2, -size * 0.85, w, size * 1.35, { fill: o.bg || CREAM, seed: o.seed || 5 });
    G.text(ctx, txt, 0, size * 0.25, { size, fam: 'Bungee', weight: 400, color: o.color || INK, align: 'center' });
    ctx.restore();
  }
  function note(ctx, txt, x, y, t, t0, o = {}) { G.caption(ctx, { t: t0, end: o.end || 999, text: txt, x, y, rot: o.rot || 0.03, size: o.size || 58 }, t); }
  function sky(ctx, top, bot) { const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, top); g.addColorStop(1, bot); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
  function floor(ctx, col = '#E8D9BC', y = FLOOR) { G.poly(ctx, [[-40, y], [W + 40, y], [W + 40, H + 40], [-40, H + 40]], { fill: col, lw: 5, seed: 4, hatch: { color: 'rgba(120,80,40,0.15)', gap: 8 } }); }
  function clockFace(ctx, cx, cy, R, t, minuteAngle = -0.1, seed = 30) {
    G.ellipse(ctx, cx, cy, R, R, { fill: '#FFF7E6', lw: 7, seed });
    for (let h = 0; h < 12; h++) { const a = h / 12 * Math.PI * 2; G.line(ctx, [[cx + Math.sin(a) * R * 0.78, cy - Math.cos(a) * R * 0.78], [cx + Math.sin(a) * R * 0.92, cy - Math.cos(a) * R * 0.92]], { lw: h % 3 ? 4 : 8, seed: seed + h }); }
    G.line(ctx, [[cx, cy], [cx + Math.sin(minuteAngle) * R * 0.72, cy - Math.cos(minuteAngle) * R * 0.72]], { lw: 9, seed: seed + 20 });
    G.line(ctx, [[cx, cy], [cx + Math.sin(-0.02) * R * 0.48, cy - R * 0.48]], { lw: 13, seed: seed + 21 });
    G.ellipse(ctx, cx, cy, 12, 12, { fill: INK, lw: 0, seed: seed + 22 });
  }
  function torre(ctx, cx, by, t, s = 1) {
    ctx.save(); ctx.translate(cx, by); ctx.scale(s, s);
    G.rrect(ctx, -380, -560, 760, 560, 10, { fill: '#D98E6A', seed: 40, hatch: { color: 'rgba(120,50,30,0.2)', gap: 8 } });
    for (let i = 0; i < 5; i++) for (let j = 0; j < 2; j++) G.rrect(ctx, -300 + i * 150 - 38, -450 + j * 210, 76, 130, 30, { fill: (i + j) % 2 ? '#FFE3A3' : '#6C4A3A', seed: 41 + i * 3 + j });
    G.rrect(ctx, -120, -880, 240, 330, 6, { fill: '#E3A07C', seed: 50, hatch: { color: 'rgba(120,50,30,0.2)', gap: 8 } });
    G.poly(ctx, [[-150, -880], [150, -880], [0, -1010]], { fill: '#6B6E8A', seed: 51 });
    clockFace(ctx, 0, -720, 92, t, -0.05, 52);
    ctx.restore();
  }
  function person(ctx, o) { Ch.person(ctx, Object.assign({ pose: 'stand', s: 1 }, o)); }
  const RICO = { skin: '#F1C9A5', hair: '#3B2A20', hairStyle: 'short', facialHair: 'mustache', outfit: 'suit', robe: '#26324F', trim: '#B03040', bottoms: 'pants', shorts: '#26324F' };
  const RICA = { skin: '#F4D2B5', hair: '#5A3A28', hairStyle: 'bun', outfit: 'dress', shirt: '#8E3B6B', build: 'slim' };
  const CHULO1 = { skin: '#E3B48C', hair: '#2A1C14', hairStyle: 'short', outfit: 'shirt', shirt: '#F1EEE4', headwear: 'cap', headwearColor: '#3A3A3A', bottoms: 'pants', shorts: '#3A3A3A' };
  const CHULA = { skin: '#E8BE98', hair: '#1E1410', hairStyle: 'long', outfit: 'dress', shirt: '#D8433A' };
  const CHULO2 = { skin: '#D9A57A', hair: '#4A2E1C', hairStyle: 'curly', outfit: 'tee', shirt: '#3D7A74', bottoms: 'pants', shorts: '#5B4636' };
  const CAMPE = { skin: '#C98E62', hair: '#2A1C14', hairStyle: 'short', facialHair: 'mustache', outfit: 'shirt', shirt: '#E9D7A8', headwear: 'cap', headwearColor: '#8A5A2B', bottoms: 'pants', shorts: '#4D5E7A', build: 'broad' };
  const MAMA = { skin: '#C68A5C', hair: '#2A1A12', hairStyle: 'ponytail', outfit: 'dress', shirt: '#E0703E' };
  const PAPA = { skin: '#B97B50', hair: '#1E1410', hairStyle: 'short', facialHair: 'trimmed', outfit: 'shirt', shirt: '#3D7A74', bottoms: 'pants', shorts: '#2E3550' };
  const NINA = { skin: '#C99068', hair: '#2A1A12', hairStyle: 'bun', outfit: 'dress', shirt: '#E8718D' };
  globalThis.CAST = { RICO, RICA, CHULO1, CHULA, CAMPE, MAMA };
  function mesa(ctx, cx, y, w = 700) {
    G.rrect(ctx, cx - w / 2, y, w, 34, 10, { fill: '#B97A45', seed: 60 });
    G.poly(ctx, [[cx - w / 2 - 20, y + 20], [cx + w / 2 + 20, y + 20], [cx + w / 2 - 10, y + 150], [cx - w / 2 + 10, y + 150]], { fill: '#F4F0E6', seed: 61, hatch: { color: 'rgba(200,60,60,0.35)', gap: 22, angle: 0 } });
    for (const lx of [cx - w / 2 + 40, cx + w / 2 - 40]) G.rrect(ctx, lx - 16, y + 140, 32, FLOOR - y - 140, 6, { fill: '#8A5530', seed: 62 + lx % 7 });
  }
  function copa(ctx, x, y, s = 1, seed = 80) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    G.poly(ctx, [[-40, -130], [40, -130], [12, -20], [-12, -20]], { fill: 'rgba(255,226,150,0.9)', seed });
    G.line(ctx, [[0, -20], [0, 50]], { lw: 7, seed: seed + 1 }); G.line(ctx, [[-35, 52], [35, 52]], { lw: 7, seed: seed + 2 });
    ctx.restore();
  }
  function tele(ctx, cx, cy, t) {
    G.rrect(ctx, cx - 300, cy - 230, 600, 460, 50, { fill: '#9A6A44', seed: 90, hatch: { color: 'rgba(60,30,10,0.2)', gap: 8 } });
    G.rrect(ctx, cx - 250, cy - 185, 400, 370, 60, { fill: '#2E4650', seed: 91 });
    ctx.save(); ctx.globalAlpha = 0.85 + 0.15 * Math.sin(t * 40); clockFace(ctx, cx - 50, cy, 130, t, -0.04, 92); ctx.restore();
    for (let k = 0; k < 2; k++) G.ellipse(ctx, cx + 210, cy - 90 + k * 110, 30, 30, { fill: '#E7D3A7', seed: 95 + k });
    G.line(ctx, [[cx - 60, cy - 230], [cx - 170, cy - 380]], { lw: 6, seed: 97 }); G.line(ctx, [[cx + 30, cy - 230], [cx + 140, cy - 380]], { lw: 6, seed: 98 });
    G.rrect(ctx, cx - 240, cy + 230, 40, 80, 8, { fill: '#6A4428', seed: 99 }); G.rrect(ctx, cx + 200, cy + 230, 40, 80, 8, { fill: '#6A4428', seed: 100 });
  }
  function caja(ctx, cx, by, seed) {
    for (let k = 0; k < 13; k++) uva(ctx, { x: cx - 140 + U.hash(seed, k) * 280, y: by - 175 - U.hash(seed, k, 2) * 80, r: 32, face: 'none', seed: seed * 10 + k });
    G.rrect(ctx, cx - 180, by - 170, 360, 170, 8, { fill: '#C98A4B', seed, hatch: { color: 'rgba(90,50,20,0.25)', gap: 9, angle: 0 } });
    G.text(ctx, 'UVA', cx, by - 60, { size: 62, fam: 'Bungee', weight: 400, color: '#6A3B16', align: 'center' });
  }
  function bolsa(ctx, cx, cy, s = 1, seed = 300, label = '') {
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s);
    G.poly(ctx, [[-95, -125], [95, -125], [118, 130], [-118, 130]], { fill: '#EAD7AE', seed, hatch: { color: 'rgba(140,100,50,0.25)', gap: 9 } });
    G.line(ctx, [[-95, -125], [95, -125]], { lw: 9, seed: seed + 1 });
    if (label) G.text(ctx, label, 0, 40, { size: 96, fam: 'Bungee', weight: 400, color: '#B03A3A', align: 'center' });
    ctx.restore();
  }
  function periodico(ctx, cx, cy, rot) {
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot);
    G.rrect(ctx, -260, -330, 520, 660, 6, { fill: '#F1EBDD', seed: 110 });
    G.text(ctx, 'LA PRENSA', 0, -240, { size: 74, fam: 'Bungee', weight: 400, color: INK, align: 'center' });
    G.text(ctx, '1909', 0, -150, { size: 70, fam: 'Bungee', weight: 400, color: '#8A3030', align: 'center' });
    for (let k = 0; k < 7; k++) G.line(ctx, [[-210, -40 + k * 42], [k % 3 ? 210 : 60, -40 + k * 42]], { lw: 8, color: 'rgba(80,80,80,0.55)', seed: 111 + k });
    racimo(ctx, 150, 200, 22, 0, 12);
    ctx.restore();
  }
  function vid(ctx, cx, cy, t, nb) {
    G.line(ctx, [[cx - 470, cy - 300], [cx + 470, cy - 300]], { lw: 16, color: '#7A4A22', seed: 120 });
    for (let k = 0; k < 4; k++) {
      const x = cx - 345 + k * 230;
      G.line(ctx, [[x, cy - 300], [x + 8, cy - 190]], { lw: 9, color: '#7A4A22', seed: 121 + k });
      G.ellipse(ctx, x - 50, cy - 330, 60, 38, { fill: '#5C9E45', seed: 130 + k }); G.ellipse(ctx, x + 55, cy - 340, 62, 40, { fill: '#77B556', seed: 140 + k });
      const b = clamp((t - (ev.bolsa + k * 0.45)) / 0.35);
      if (b < 1) racimo(ctx, x, cy - 130, 24, t, 12);
      if (b > 0) bolsa(ctx, x + 4, cy - 50 - (1 - ease.outBack(b)) * 260, 0.85, 320 + k);
    }
  }
  function calendario(ctx, cx, cy, s) {
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s);
    G.rrect(ctx, -220, -230, 440, 460, 34, { fill: '#FFFDF6', seed: 150 });
    G.rrect(ctx, -220, -230, 440, 120, 34, { fill: '#D8433A', seed: 151 });
    G.text(ctx, 'DICIEMBRE', 0, -150, { size: 56, fam: 'Bungee', weight: 400, color: '#fff', align: 'center' });
    G.text(ctx, '31', 0, 120, { size: 230, fam: 'Bungee', weight: 400, color: INK, align: 'center' });
    ctx.restore();
  }
  function tarjeta(ctx, cx, cy, yr, lb, col, t, t0, seed) {
    const s = pop(t, t0, 0.35); if (s <= 0) return;
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(seed % 2 ? 0.05 : -0.05); ctx.scale(s, s);
    G.tornPaper(ctx, -210, -230, 420, 460, { fill: CREAM, seed });
    G.text(ctx, yr, 0, -40, { size: 120, fam: 'Bungee', weight: 400, color: INK, align: 'center' });
    G.text(ctx, lb, 0, 110, { size: 64, fam: 'Bungee', weight: 400, color: col, align: 'center' });
    G.tape(ctx, -40, -250, 120, 40, -0.1, seed);
    ctx.restore();
  }
  // ---------- shots ----------
  const s = ev.s;
  const shots = [
    { at: 0, draw(ctx, t) { // HOOK
      sky(ctx, '#1C2046', '#4A3570');
      const fill = clamp((t - 0.25) / 2.6);
      clockFace(ctx, W / 2, 470, 210, t, -0.42 * (1 - fill) - 0.02, 31);
      const n = Math.min(12, Math.floor((t - 0.2) / 0.22) + 1);
      const rows = [4, 3, 3, 2], pts = []; rows.forEach((c, ri) => { for (let j = 0; j < c; j++) pts.push([W / 2 + (j - (c - 1) / 2) * 150, 800 + ri * 118]); });
      pts.forEach((p, k) => { if (k >= n) return; const tk = 0.2 + k * 0.22; const d = clamp((t - tk) / 0.25); const y = lerp(-120, p[1], ease.outBounce(d)); const sq = d >= 1 ? Math.exp(-(t - tk - 0.25) * 10) : 0;
        const laughing = t > ev.burla - 0.1;
        uva(ctx, { x: p[0], y, r: 62, seed: 200 + k * 7, sq, face: laughing ? 'happy' : (k % 3 ? 'normal' : 'wide'), mouth: laughing ? 'laugh' : (k % 2 ? 'smile' : 'o'), look: Math.sin(t * 2 + k) });
      });
      if (t > ev.burla - 0.15) title(ctx, '¿UNA BURLA?', W / 2, 1210, t, ev.burla - 0.15, { size: 104, bg: PINK, color: '#fff', seed: 8 });
    }},
    { at: s[1] - 0.15, in: 'paper', draw(ctx, t) {
      sky(ctx, '#BFE3EE', '#F4EDE0');
      if (t < ev.deseo - 0.2) {
        const map = Data.map({ region: [-112, 0, 18, 56], x: 40, y: 330, w: W - 80, h: 820 });
        Data.drawMap(ctx, map, { land: '#E9D9B4', sea: '#9CCFE0', highlight: { Spain: ORANGE, Mexico: '#3E9A6A' } });
        Data.pin(ctx, ...map.city('Madrid'), { t, at: s[1] + 0.2, color: ORANGE, label: 'España', labelSize: 44 });
        Data.pin(ctx, ...map.city('Mexico City'), { t, at: s[1] + 2.4, color: '#2F8A5A', label: 'México', labelSize: 44 });
        Data.route(ctx, map.city('Madrid'), map.city('Mexico City'), { t, t0: s[1] + 0.5, t1: s[1] + 2.4, arc: 0.3 });
        const p = ease.inOutCubic(clamp((t - s[1] - 0.5) / 1.9)); const A = map.city('Madrid'), B = map.city('Mexico City');
        const gx = lerp(A[0], B[0], p), gy = lerp(A[1], B[1], p) - Math.sin(p * Math.PI) * 220;
        uva(ctx, { x: gx, y: gy, r: 46, seed: 260, face: 'happy', mouth: 'laugh' });
        title(ctx, 'DE ESPAÑA A MÉXICO', W / 2, 280, t, s[1], { size: 70, seed: 9 });
      } else {
        const M = ['ENE','FEB','MAR','ABR','MAY','JUN','JUL','AGO','SEP','OCT','NOV','DIC'];
        title(ctx, '1 UVA = 1 DESEO', W / 2, 300, t, ev.deseo - 0.2, { size: 84, bg: GOLD, seed: 10 });
        M.forEach((m, k) => { const cx = 195 + (k % 4) * 230, cy = 560 + Math.floor(k / 4) * 260; const sc = pop(t, ev.deseo + k * 0.12, 0.3); if (sc <= 0) return;
          ctx.save(); ctx.translate(cx, cy); ctx.scale(sc, sc); G.tornPaper(ctx, -95, -110, 190, 220, { fill: '#FFFDF6', seed: 400 + k });
          uva(ctx, { x: 0, y: -15, r: 50, seed: 410 + k * 3, face: 'happy' }); G.text(ctx, m, 0, 85, { size: 40, fam: 'Bungee', weight: 400, color: PURPLE, align: 'center' }); ctx.restore(); });
      }
    }},
    { at: s[2] - 0.15, in: 'whip', cam: Shots.push(1.0, 1.06), draw(ctx, t) {
      sky(ctx, '#3A2B4A', '#7A4E5C');
      if (t < ev.grupo - 0.2) {
        G.rrect(ctx, 120, 330, 840, 560, 20, { fill: '#5B3A4A', seed: 500, hatch: { color: 'rgba(0,0,0,0.15)', gap: 10 } });
        G.ellipse(ctx, W / 2, 420, 200, 60, { fill: 'rgba(255,220,150,0.5)', lw: 0, seed: 501 });
        floor(ctx, '#8A5A44');
        const tk = t - s[2];
        person(ctx, { x: 300, y: FLOOR - 10, s: 1.05, style: RICO, eyes: 'normal', mouth: tk % 3 < 1.5 ? 'smirk' : 'smile', headRot: Math.sin(t * 1.5) * 0.05, handR: [380, 860], look: 0.4 });
        person(ctx, { x: 780, y: FLOOR - 10, s: 1.0, style: RICA, eyes: 'normal', mouth: 'smile', headRot: -0.06 + Math.sin(t * 1.3) * 0.04, handL: [700, 870], look: -0.4 });
        mesa(ctx, W / 2, 960, 760);
        copa(ctx, 430, 960, 0.9, 81); copa(ctx, 650, 960, 0.9, 85); racimo(ctx, 540, 800, 20, t, 12);
        title(ctx, '1882 · MADRID', W / 2, 250, t, s[2], { size: 92, bg: GOLD, seed: 11 });
        note(ctx, 'uvas y champán', 560, 1110, t, s[2] + 2.5, { rot: -0.04 });
      } else {
        const x = t - ev.grupo;
        sky(ctx, '#2A2350', '#5C3E6E');
        torre(ctx, W / 2, FLOOR - 120, t, 0.78);
        floor(ctx, '#A89A86');
        [[150, CHULO1], [330, CHULA], [750, CHULO2], [930, CHULO1]].forEach(([px, st], k) => {
          const laugh = Math.abs(Math.sin(t * 7 + k)) * 10;
          person(ctx, { x: px, y: FLOOR + 20 - laugh, s: 0.78, style: st, eyes: 'happy', mouth: 'grin', gesture: k === 1 ? 'point' : (k === 2 ? 'clap' : undefined), headRot: Math.sin(t * 6 + k) * 0.08 });
        });
        if (x > 2.4) title(ctx, '¡PARA BURLARSE!', W / 2, 250, t, ev.grupo + 2.4, { size: 88, bg: PINK, color: '#fff', seed: 12 });
        else title(ctx, 'PUERTA DEL SOL', W / 2, 250, t, ev.grupo, { size: 80, seed: 13 });
      }
    }},
    { at: s[3] - 0.15, in: 'iris', cam: Shots.push(1.0, 1.08), draw(ctx, t) {
      if (t < ev.tele - 0.15) {
        sky(ctx, '#2A2350', '#5C3E6E'); torre(ctx, W / 2, FLOOR + 40, t, 1.0); floor(ctx, '#A89A86', FLOOR + 40);
        title(ctx, 'EL RELOJ: 1866', W / 2, 250, t, s[3], { size: 92, bg: GOLD, seed: 14 });
      } else {
        sky(ctx, '#F4E3C4', '#E7C9A0');
        G.rrect(ctx, -20, 1000, W + 40, 300, 0, { fill: '#C79A6B', seed: 160 });
        tele(ctx, W / 2, 760, t);
        title(ctx, 'EN LA TELE: 1962', W / 2, 250, t, ev.tele - 0.15, { size: 86, bg: TEAL, color: '#fff', seed: 15 });
        const k = Math.floor((t - ev.tele) / 0.9); if (k >= 0 && k < 6) note(ctx, '¡DONG!', 220 + (k % 3) * 300, 1130 - (k % 2) * 40, t, ev.tele + k * 0.9, { end: ev.tele + k * 0.9 + 0.85, size: 64, rot: (k % 2 ? -0.08 : 0.08) });
      }
    }},
    { at: s[4] - 0.15, in: 'paper', draw(ctx, t) {
      sky(ctx, '#FFE2A8', '#F6C27A');
      G.ellipse(ctx, 860, 520, 120, 120, { fill: '#FFD23F', seed: 170 });
      title(ctx, '1909 · ALICANTE', W / 2, 250, t, s[4], { size: 90, bg: '#fff', seed: 16 });
      floor(ctx, '#D9B98A');
      if (t < ev.productores - 0.1) {
        caja(ctx, 300, FLOOR - 20, 21); caja(ctx, 780, FLOOR - 20, 22); caja(ctx, 540, FLOOR - 200, 23);
        person(ctx, { x: 540, y: FLOOR + 60, s: 0.62, style: CAMPE, eyes: 'wide', mouth: 'o', gesture: 'shrug' });
        note(ctx, '¡sobró uva!', 300, 520, t, s[4] + 1.0);
      } else if (t < ev.prensa - 0.2) {
        const x = t - ev.productores;
        person(ctx, { x: 300, y: FLOOR - 10, s: 0.95, style: CAMPE, eyes: 'happy', mouth: 'grin', gesture: 'point' });
        bolsa(ctx, 720, 860, 1.4 * pop(t, ev.productores, 0.35), 330, '12');
        title(ctx, 'UVAS DE LA SUERTE', W / 2, 1150, t, ev.productores + 0.6, { size: 70, bg: GR, seed: 17 });
      } else {
        const x = clamp((t - ev.prensa) / 0.5);
        periodico(ctx, W / 2, 840 + (1 - ease.outBack(x)) * 900, -0.05 + (1 - x) * 0.4);
      }
    }},
    { at: s[5] - 0.15, in: 'wipe', draw(ctx, t) {
      if (t < ev.valle - 0.2) {
        sky(ctx, '#1C2046', '#3A3566');
        for (let k = 0; k < 30; k++) G.star(ctx, U.hash(k, 1) * W, 150 + U.hash(k, 2) * 900, 8 + U.hash(k, 3) * 10, { fill: '#FFF1D2', seed: 600 + k });
        title(ctx, '¿UVAS FRESCAS', W / 2, 270, t, s[5], { size: 88, seed: 18 }); title(ctx, 'EN DICIEMBRE?', W / 2, 410, t, s[5] + 0.3, { size: 88, bg: GOLD, seed: 19 });
        calendario(ctx, W / 2, 870, pop(t, s[5] + 0.5, 0.4) * (1 + 0.03 * Math.sin(t * 6)));
      } else {
        sky(ctx, '#CFE9F2', '#F3E7C8');
        G.poly(ctx, [[-40, 1000], [300, 900], [700, 960], [W + 40, 880], [W + 40, H], [-40, H]], { fill: '#9CC27A', seed: 610, hatch: { color: 'rgba(40,80,20,0.2)', gap: 9 } });
        title(ctx, 'VALLE DEL VINALOPÓ', W / 2, 250, t, ev.valle - 0.2, { size: 66, seed: 20 });
        vid(ctx, W / 2, 900, t, 4);
        if (t > ev.bolsa) title(ctx, 'BOLSA DE PAPEL · 1919', W / 2, 400, t, ev.bolsa, { size: 60, bg: '#EAD7AE', seed: 21 });
        floor(ctx, '#B9946A');
        if (t > ev.bolsa + 2.4) note(ctx, 'madura tarde… ¡justo para el 31!', 120, 1140, t, ev.bolsa + 2.4, { size: 54, rot: -0.03 });
      }
    }},
    { at: s[6] - 0.15, in: 'flash', draw(ctx, t) {
      if (t < ev.treinta - 0.2) {
        sky(ctx, '#2E2A5C', '#6A3F6E');
        title(ctx, '¿CUÁL ES LA VERDADERA?', W / 2, 270, t, s[6], { size: 64, seed: 22 });
        tarjeta(ctx, 300, 760, '1882', 'BURLA', PINK, t, s[6] + 0.4, 23);
        tarjeta(ctx, 780, 760, '1909', 'COSECHA', TEAL, t, s[6] + 0.9, 24);
        const q = pop(t, s[6] + 1.6, 0.4); if (q > 0) G.text(ctx, '?', W / 2, 1240, { size: 240 * q * (1 + 0.06 * Math.sin(t * 6)), fam: 'Bungee', weight: 400, color: GOLD, align: 'center' });
      } else {
        sky(ctx, '#1C2046', '#3A2B5E');
        G.confetti(ctx, t, ev.treinta - 0.2, { n: 120, seed: 7, spawn: 3 });
        floor(ctx, '#7A5A48');
        person(ctx, { x: 230, y: FLOOR - 10, s: 0.9, style: MAMA, eyes: 'happy', mouth: 'smile', gesture: 'cheer' });
        person(ctx, { x: 850, y: FLOOR - 10, s: 0.95, style: PAPA, eyes: 'closed', mouth: 'smile', handR: [760, 800] });
        person(ctx, { x: 540, y: FLOOR - 10, s: 0.6, style: NINA, eyes: 'happy', mouth: 'grin', gesture: 'clap' });
        mesa(ctx, W / 2, 1010, 820);
        racimo(ctx, 400, 920, 18, t, 12); racimo(ctx, 690, 920, 18, t, 12);
        title(ctx, 'UNA BROMA DE', W / 2, 250, t, ev.treinta - 0.2, { size: 64, seed: 25 });
        title(ctx, '+140 AÑOS', W / 2, 400, t, ev.treinta + 0.4, { size: 120, bg: GOLD, seed: 26 });
      }
    }},
    { at: s[7] - 0.15, in: 'iris', draw(ctx, t) {
      if (t < ev.sigueme - 0.2) {
        sky(ctx, '#F7D9C4', '#E9B9A0');
        floor(ctx, '#B98A63');
        mesa(ctx, W / 2, 820, 860);
        const peek = clamp((t - s[7] - 0.3) / 0.5);
        uva(ctx, { x: W / 2 - 60, y: FLOOR - 70 - Math.abs(Math.sin(t * 5)) * 12, r: 70, seed: 700, face: 'happy', mouth: 'laugh', sq: 0.3 * Math.abs(Math.cos(t * 5)) });
        uva(ctx, { x: W / 2 + 100, y: FLOOR - 60, r: 56, seed: 710, face: 'normal', mouth: 'o', look: -0.8 });
        title(ctx, '¿DEBAJO', W / 2, 260, t, s[7], { size: 100, seed: 27 }); title(ctx, 'DE LA MESA?', W / 2, 410, t, s[7] + 0.25, { size: 100, bg: GOLD, seed: 28 });
        note(ctx, '¡Cuéntame!', 640, 620, t, s[7] + 1.4, { size: 66 });
      } else {
        sky(ctx, '#1C2046', '#4A3570');
        G.rays(ctx, W / 2, 760, { n: 18, r0: 200, r1: 1400, color: 'rgba(242,184,75,0.25)', lw: 30, spin: t * 0.2 });
        title(ctx, 'Sígueme en', W / 2, 420, t, ev.sigueme - 0.2, { size: 70, card: false, color: CREAM });
        title(ctx, 'ElRorey', W / 2, 620, t, ev.sigueme, { size: 170, bg: GOLD, seed: 29 });
        racimo(ctx, W / 2, 860, 48, t, 12, { faceAll: true, face: 'happy', mouth: 'laugh' });
        title(ctx, 'para más curiosidades', W / 2, 1290, t, ev.sigueme + 0.5, { size: 46, card: false, color: CREAM });
      }
    }},
  ];
  function subs(ctx, t) {
    const L = S.subtitles.find((l) => t >= l.t && t < l.end); if (!L) return;
    const size = 58; ctx.save(); ctx.font = `400 ${size}px Bungee`; ctx.textBaseline = 'middle';
    const ws = L.words; const sp = ctx.measureText(' ').width; const wd = ws.map((w) => ctx.measureText(w.w).width);
    let tw = wd.reduce((a, b) => a + b, 0) + sp * (ws.length - 1); let sc = tw > 960 ? 960 / tw : 1;
    const y = 1420; ctx.translate(W / 2, y); ctx.scale(sc, sc);
    ctx.fillStyle = 'rgba(0,0,0,0.82)'; ctx.beginPath(); ctx.roundRect(-tw / 2 - 30, -size * 0.85, tw + 60, size * 1.7, 30); ctx.fill();
    let cur = -1; ws.forEach((w, i) => { if (t >= w.t) cur = i; });
    let x = -tw / 2; ws.forEach((w, i) => { ctx.fillStyle = i === cur ? '#FFD84A' : '#FFFFFF'; ctx.fillText(w.w, x, 4); x += wd[i] + sp; });
    ctx.restore();
  }
  const film = Shots.film(shots, { end: S.DURATION });
  Studio.film({
    fadeOut: 0.6,
    draw(ctx, t) {
      film(ctx, t);
      subs(ctx, t);
      ctx.save(); ctx.globalAlpha = 0.6; ctx.font = 'bold 34px Inter, DejaVu Sans, sans-serif'; ctx.fillStyle = '#FFFFFF'; ctx.textAlign = 'right'; ctx.textBaseline = 'top';
      ctx.shadowColor = 'rgba(0,0,0,0.85)'; ctx.shadowBlur = 8; ctx.fillText('@ElRorey', W - 40, 60); ctx.restore();
    },
    post: { paper: 0.45, vignette: 0.28, grain: 0.05 },
  });
})();
