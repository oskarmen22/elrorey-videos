// Muestra de estilos ElRorey: la misma escena (1882, madrileños comiendo uvas bajo el reloj) en 4 estilos.
const W = 1080, H = 1920;
function rng(seed) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }
const lerp = (a, b, k) => a + (b - a) * k, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const easeOutBack = (x) => { const c = 1.7; x = clamp(x); return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
function lg(ctx, x0, y0, x1, y1, stops) { const g = ctx.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, c]) => g.addColorStop(o, c)); return g; }
function rg(ctx, x, y, r0, r1, stops) { const g = ctx.createRadialGradient(x, y, r0, x, y, r1); stops.forEach(([o, c]) => g.addColorStop(o, c)); return g; }
function rr(ctx, x, y, w, h, r) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); }
function glow(ctx, x, y, r, color, a = 1) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = a; ctx.fillStyle = rg(ctx, x, y, 0, r, [[0, color], [1, 'rgba(0,0,0,0)']]); ctx.fillRect(x - r, y - r, 2 * r, 2 * r); ctx.restore(); }
// ---------- "ink" helpers for outlined styles ----------
function wobblePath(ctx, pts, amp, seed, closed = true) {
  const R = rng(seed); ctx.beginPath();
  pts.forEach(([x, y], i) => { const X = x + (R() - 0.5) * amp, Y = y + (R() - 0.5) * amp; i ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); });
  if (closed) ctx.closePath();
}
function ellPts(cx, cy, rx, ry, n = 48) { const p = []; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; p.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]); } return p; }
function rectPts(x, y, w, h, step = 30) { const p = []; for (let i = 0; i <= w; i += step) p.push([x + i, y]); for (let i = 0; i <= h; i += step) p.push([x + w, y + i]); for (let i = w; i >= 0; i -= step) p.push([x + i, y + h]); for (let i = h; i >= 0; i -= step) p.push([x, y + i]); return p; }
// ---------- STYLE CONFIGS ----------
// Each style provides: sky(ctx,t), building painter options, character painter, post(ctx,t).
// ---------- SHARED SCENE GEOMETRY ----------
const CHARS = [
  { x: 210, s: 1.0, skin: '#E9B48A', shirt: '#F2ECE0', vest: '#2F3B52', hat: 'gorra', hatC: '#3A3A3A', hair: '#2A1C14', laugh: 1, ph: 0, side: -1 },
  { x: 420, s: 0.92, skin: '#F0C29C', shirt: '#C93A3A', vest: null, hat: 'panuelo', hatC: '#F4F0E8', hair: '#1E1410', laugh: 1, ph: 1.3, side: 1, woman: true },
  { x: 690, s: 1.05, skin: '#D9A57A', shirt: '#2F7A70', vest: null, hat: null, hair: '#4A2E1C', laugh: 1, ph: 2.1, side: -1 },
  { x: 890, s: 0.98, skin: '#E3B48C', shirt: '#E9DCC0', vest: '#6B3A2A', hat: 'gorra', hatC: '#5A4636', hair: '#2A1C14', laugh: 1, ph: 0.7, side: 1, mustache: true },
];
const GROUND = 1330;
function bounce(t, ph) { return Math.abs(Math.sin(t * 5 + ph)); }
// ---------- STYLE 1: VECTOR CON LUZ (flat geometric, gradients, glow, depth) ----------
const V = {
  name: 'Vector con luz', key: 'vector',
  draw(ctx, t) {
    ctx.fillStyle = lg(ctx, 0, 0, 0, H, [[0, '#0B1034'], [0.55, '#2A2470'], [1, '#6B3D8A']]); ctx.fillRect(0, 0, W, H);
    const R = rng(4); for (let i = 0; i < 120; i++) { const x = R() * W, y = R() * 1100, r = R() * 2.4 + 0.6, tw = 0.5 + 0.5 * Math.sin(t * 2 + i); ctx.fillStyle = `rgba(255,248,220,${0.35 + 0.5 * tw})`; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); }
    glow(ctx, 820, 260, 260, 'rgba(255,240,200,0.35)'); ctx.fillStyle = '#FFF4D6'; ctx.beginPath(); ctx.arc(820, 260, 70, 0, 7); ctx.fill(); ctx.fillStyle = '#2A2470'; ctx.beginPath(); ctx.arc(850, 240, 62, 0, 7); ctx.fill();
    // far city layer (atmospheric)
    const px = Math.sin(t * 0.4) * 10;
    ctx.fillStyle = '#3A2F7E'; for (let i = 0; i < 9; i++) { const x = i * 130 - 40 + px * 0.3, h = 260 + (i * 73 % 160); ctx.fillRect(x, 1180 - h, 110, h); }
    ctx.fillStyle = 'rgba(255,214,140,0.35)'; for (let i = 0; i < 40; i++) { const x = (i * 97) % W + px * 0.3, y = 950 + (i * 53 % 200); ctx.fillRect(x, y, 14, 20); }
    // building
    this.building(ctx, t, px);
    // ground
    ctx.fillStyle = lg(ctx, 0, GROUND - 40, 0, H, [[0, '#3B2E5E'], [1, '#160F2E']]); ctx.fillRect(0, GROUND - 40, W, H);
    ctx.fillStyle = 'rgba(255,200,120,0.12)'; ctx.beginPath(); ctx.ellipse(540, GROUND - 20, 520, 70, 0, 0, 7); ctx.fill();
    CHARS.forEach((c) => this.person(ctx, c, t));
    // foreground bokeh confetti
    const R2 = rng(9); for (let i = 0; i < 40; i++) { const x = (R2() * W + t * 30 * (R2() - 0.5)) % W, y = (R2() * H + t * 60 * (0.5 + R2())) % H, r = 4 + R2() * 10; ctx.fillStyle = ['#FFD45A', '#FF7AA2', '#7FE3FF', '#B6FF8A'][i % 4]; ctx.globalAlpha = 0.85; ctx.save(); ctx.translate(x, y); ctx.rotate(t * 3 + i); ctx.fillRect(-r, -r / 3, 2 * r, r / 1.5); ctx.restore(); ctx.globalAlpha = 1; }
    // vignette
    ctx.fillStyle = rg(ctx, W / 2, H * 0.45, 400, 1300, [[0, 'rgba(0,0,0,0)'], [1, 'rgba(5,3,20,0.6)']]); ctx.fillRect(0, 0, W, H);
  },
  building(ctx, t, px) {
    const cx = 540 + px, by = GROUND - 30;
    // main body with side shading
    ctx.fillStyle = lg(ctx, cx - 400, 0, cx + 400, 0, [[0, '#B5604A'], [0.5, '#D9805F'], [1, '#9C4E3C']]); ctx.fillRect(cx - 400, by - 560, 800, 560);
    ctx.fillStyle = '#7E3B2E'; ctx.fillRect(cx - 420, by - 580, 840, 34); // cornice
    ctx.fillStyle = 'rgba(0,0,0,0.18)'; ctx.fillRect(cx - 400, by - 546, 800, 18);
    for (let i = 0; i < 5; i++) for (let j = 0; j < 2; j++) {
      const x = cx - 320 + i * 160, y = by - 470 + j * 230, lit = (i + j) % 2 === 0 || (i === 2);
      ctx.fillStyle = '#5A2A22'; rr(ctx, x - 44, y - 74, 88, 168, 44); ctx.fill();
      if (lit) { ctx.fillStyle = lg(ctx, 0, y - 70, 0, y + 90, [[0, '#FFE6A6'], [1, '#FFB45A']]); rr(ctx, x - 36, y - 66, 72, 152, 36); ctx.fill(); glow(ctx, x, y, 120, 'rgba(255,190,90,0.22)'); }
      else { ctx.fillStyle = '#3A1F2A'; rr(ctx, x - 36, y - 66, 72, 152, 36); ctx.fill(); }
      ctx.fillStyle = '#7E3B2E'; ctx.fillRect(x - 56, y + 94, 112, 14);
    }
    // tower
    ctx.fillStyle = lg(ctx, cx - 130, 0, cx + 130, 0, [[0, '#C46C52'], [0.5, '#E89A74'], [1, '#A9563F']]); ctx.fillRect(cx - 130, by - 900, 260, 340);
    ctx.fillStyle = '#4C4A72'; ctx.beginPath(); ctx.moveTo(cx - 160, by - 900); ctx.lineTo(cx + 160, by - 900); ctx.lineTo(cx, by - 1040); ctx.fill();
    ctx.fillStyle = '#6A6898'; ctx.beginPath(); ctx.moveTo(cx, by - 1040); ctx.lineTo(cx + 160, by - 900); ctx.lineTo(cx, by - 900); ctx.fill();
    // clock with glow
    glow(ctx, cx, by - 740, 260, 'rgba(255,236,180,0.45)');
    ctx.fillStyle = '#FFF8E4'; ctx.beginPath(); ctx.arc(cx, by - 740, 100, 0, 7); ctx.fill();
    ctx.strokeStyle = '#6B3A2A'; ctx.lineWidth = 12; ctx.stroke();
    ctx.strokeStyle = '#3A2420'; ctx.lineCap = 'round';
    for (let h = 0; h < 12; h++) { const a = h / 12 * 6.283; ctx.lineWidth = h % 3 ? 4 : 8; ctx.beginPath(); ctx.moveTo(cx + Math.sin(a) * 78, by - 740 - Math.cos(a) * 78); ctx.lineTo(cx + Math.sin(a) * 90, by - 740 - Math.cos(a) * 90); ctx.stroke(); }
    const ma = -0.05 + Math.min(t, 3) * 0.016; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(cx, by - 740); ctx.lineTo(cx + Math.sin(ma) * 76, by - 740 - Math.cos(ma) * 76); ctx.stroke();
    ctx.lineWidth = 13; ctx.beginPath(); ctx.moveTo(cx, by - 740); ctx.lineTo(cx, by - 792); ctx.stroke();
    // the ball (bola) on top, as in Puerta del Sol generic
    ctx.fillStyle = '#F2C14E'; ctx.beginPath(); ctx.arc(cx, by - 1060, 26, 0, 7); ctx.fill();
  },
  person(ctx, c, t) {
    const b = bounce(t, c.ph) * 16, s = c.s, x = c.x, y = GROUND - b;
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    // shadow
    ctx.fillStyle = 'rgba(0,0,0,0.3)'; ctx.beginPath(); ctx.ellipse(0, b / s + 4, 70, 16, 0, 0, 7); ctx.fill();
    // legs
    ctx.fillStyle = '#2A2440'; rr(ctx, -40, -150, 34, 150, 16); ctx.fill(); rr(ctx, 6, -150, 34, 150, 16); ctx.fill();
    ctx.fillStyle = '#1A1428'; rr(ctx, -48, -14, 50, 20, 10); ctx.fill(); rr(ctx, 2, -14, 50, 20, 10); ctx.fill();
    // body
    const bodyG = lg(ctx, -70, 0, 70, 0, [[0, shade(c.shirt, -0.25)], [0.45, c.shirt], [1, shade(c.shirt, -0.35)]]);
    ctx.fillStyle = bodyG; if (c.woman) { ctx.beginPath(); ctx.moveTo(-50, -330); ctx.lineTo(50, -330); ctx.lineTo(90, -120); ctx.lineTo(-90, -120); ctx.closePath(); ctx.fill(); } else { rr(ctx, -64, -340, 128, 210, 50); ctx.fill(); }
    if (c.vest) { ctx.fillStyle = c.vest; rr(ctx, -64, -335, 40, 190, 24); ctx.fill(); rr(ctx, 24, -335, 40, 190, 24); ctx.fill(); }
    // rim light (moon side)
    ctx.fillStyle = 'rgba(200,210,255,0.35)'; rr(ctx, 44, -330, 16, 180, 8); ctx.fill();
    // arms: one up holding grape, other on belly (laughing)
    const sw = Math.sin(t * 5 + c.ph) * 0.15;
    ctx.strokeStyle = shade(c.shirt, -0.15); ctx.lineWidth = 30; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(-58 * c.side, -300); ctx.quadraticCurveTo(-110 * c.side, -380, -70 * c.side, -460 + sw * 60); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(58 * c.side, -300); ctx.quadraticCurveTo(90 * c.side, -220, 20 * c.side, -200); ctx.stroke();
    ctx.fillStyle = c.skin; ctx.beginPath(); ctx.arc(-70 * c.side, -470 + sw * 60, 20, 0, 7); ctx.fill(); ctx.beginPath(); ctx.arc(20 * c.side, -198, 18, 0, 7); ctx.fill();
    // grape in hand
    ctx.fillStyle = lg(ctx, 0, -520, 0, -470, [[0, '#C6F07A'], [1, '#6FB33A']]); ctx.beginPath(); ctx.arc(-70 * c.side, -505 + sw * 60, 16, 0, 7); ctx.fill();
    // neck + head
    ctx.fillStyle = shade(c.skin, -0.15); rr(ctx, -18, -370, 36, 40, 10); ctx.fill();
    const hr = Math.sin(t * 5 + c.ph) * 0.08;
    ctx.save(); ctx.translate(0, -440); ctx.rotate(hr);
    ctx.fillStyle = lg(ctx, -70, 0, 70, 0, [[0, shade(c.skin, -0.12)], [0.4, c.skin], [1, shade(c.skin, -0.25)]]); ctx.beginPath(); ctx.ellipse(0, 0, 64, 74, 0, 0, 7); ctx.fill();
    // hair
    ctx.fillStyle = c.hair; if (c.woman) { ctx.beginPath(); ctx.ellipse(0, -30, 70, 56, 0, Math.PI, 0); ctx.fill(); ctx.beginPath(); ctx.arc(52, 10, 30, 0, 7); ctx.fill(); } else { ctx.beginPath(); ctx.ellipse(0, -40, 62, 40, 0, Math.PI, 0); ctx.fill(); }
    if (c.hat === 'gorra') { ctx.fillStyle = c.hatC; ctx.beginPath(); ctx.ellipse(0, -52, 72, 34, 0, Math.PI, 0); ctx.fill(); rr(ctx, -10 * c.side - 40, -58, 110, 18, 9); ctx.fill(); }
    if (c.hat === 'panuelo') { ctx.fillStyle = c.hatC; ctx.beginPath(); ctx.ellipse(0, -46, 72, 44, 0, Math.PI, 0); ctx.fill(); ctx.fillStyle = '#D84A4A'; for (let k = 0; k < 6; k++) { ctx.beginPath(); ctx.arc(-50 + k * 20, -60 + (k % 2) * 10, 5, 0, 7); ctx.fill(); } }
    // cheeks
    ctx.fillStyle = 'rgba(255,110,120,0.35)'; ctx.beginPath(); ctx.ellipse(-36, 18, 14, 9, 0, 0, 7); ctx.fill(); ctx.beginPath(); ctx.ellipse(36, 18, 14, 9, 0, 0, 7); ctx.fill();
    // laughing eyes ^ ^
    ctx.strokeStyle = '#2A1C14'; ctx.lineWidth = 6; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.arc(-24, 0, 12, Math.PI * 1.1, Math.PI * 1.9); ctx.stroke(); ctx.beginPath(); ctx.arc(24, 0, 12, Math.PI * 1.1, Math.PI * 1.9); ctx.stroke();
    // mouth open laughing
    ctx.fillStyle = '#6A1E2A'; ctx.beginPath(); ctx.ellipse(0, 34, 22, 14 + 6 * bounce(t, c.ph), 0, 0, Math.PI); ctx.fill(); ctx.fillStyle = '#FF8A8A'; ctx.beginPath(); ctx.ellipse(0, 42, 10, 5, 0, 0, Math.PI); ctx.fill();
    if (c.mustache) { ctx.fillStyle = c.hair; ctx.beginPath(); ctx.ellipse(-14, 26, 18, 7, 0.2, 0, 7); ctx.fill(); ctx.beginPath(); ctx.ellipse(14, 26, 18, 7, -0.2, 0, 7); ctx.fill(); }
    ctx.restore(); ctx.restore();
  },
};
function shade(hex, k) { const n = parseInt(hex.slice(1), 16); let r = n >> 16, g = (n >> 8) & 255, b = n & 255; const f = (c) => Math.round(k < 0 ? c * (1 + k) : c + (255 - c) * k); return `rgb(${f(r)},${f(g)},${f(b)})`; }
// ---------- STYLE 2: LOTERÍA (arte popular mexicano) ----------
const LOT = {
  name: 'Lotería', key: 'loteria',
  draw(ctx, t) {
    ctx.fillStyle = '#F3E6C8'; ctx.fillRect(0, 0, W, H);
    // papel picado banner
    const cols = ['#E4007C', '#FFB400', '#00A19A', '#7A3FB5', '#FF5A1F'];
    ctx.strokeStyle = '#333'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, 150); ctx.quadraticCurveTo(540, 210, W, 150); ctx.stroke();
    for (let i = 0; i < 7; i++) { const x = 20 + i * 150, sway = Math.sin(t * 2 + i) * 0.05; ctx.save(); ctx.translate(x + 60, 160 + Math.sin(i / 6 * Math.PI) * 40); ctx.rotate(sway); ctx.fillStyle = cols[i % 5]; ctx.beginPath(); ctx.moveTo(-60, 0); ctx.lineTo(60, 0); ctx.lineTo(60, 120); for (let k = 0; k < 6; k++) ctx.lineTo(60 - k * 20 - 10, 120 + (k % 2 ? 0 : 18)); ctx.lineTo(-60, 120); ctx.closePath(); ctx.fill();
      ctx.fillStyle = '#F3E6C8'; for (let k = 0; k < 3; k++) { ctx.beginPath(); ctx.arc(-30 + k * 30, 45, 9, 0, 7); ctx.fill(); } ctx.beginPath(); ctx.moveTo(0, 70); ctx.lineTo(14, 95); ctx.lineTo(-14, 95); ctx.fill(); ctx.restore(); }
    // the card
    const cx = 540, cy = 1000, cw = 860, ch = 1150;
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(Math.sin(t * 1.2) * 0.012);
    ctx.fillStyle = 'rgba(0,0,0,0.25)'; rr(ctx, -cw / 2 + 16, -ch / 2 + 20, cw, ch, 26); ctx.fill();
    ctx.fillStyle = '#FFFDF4'; rr(ctx, -cw / 2, -ch / 2, cw, ch, 26); ctx.fill(); ctx.strokeStyle = '#1A1A1A'; ctx.lineWidth = 10; ctx.stroke();
    ctx.lineWidth = 5; rr(ctx, -cw / 2 + 34, -ch / 2 + 34, cw - 68, ch - 220, 10); ctx.stroke();
    // picture area clip
    ctx.save(); rr(ctx, -cw / 2 + 34, -ch / 2 + 34, cw - 68, ch - 220, 10); ctx.clip();
    ctx.fillStyle = '#1D3F8F'; ctx.fillRect(-cw / 2, -ch / 2, cw, ch);
    // rays
    ctx.save(); ctx.translate(0, -120); ctx.rotate(t * 0.15); for (let k = 0; k < 16; k++) { ctx.fillStyle = k % 2 ? '#2753B5' : '#1D3F8F'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, 900, k / 16 * 6.283, (k + 1) / 16 * 6.283); ctx.fill(); } ctx.restore();
    // tower in folk style
    const ink = (f) => { ctx.fillStyle = f; ctx.fill(); ctx.strokeStyle = '#111'; ctx.lineWidth = 8; ctx.lineJoin = 'round'; ctx.stroke(); };
    ctx.beginPath(); ctx.rect(-300, 20, 600, 330); ink('#E4572E');
    for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.roundRect(-240 + i * 140, 70, 80, 140, [40, 40, 0, 0]); ink('#FFD23F'); }
    ctx.beginPath(); ctx.rect(-110, -260, 220, 280); ink('#F28A3C');
    ctx.beginPath(); ctx.moveTo(-140, -260); ctx.lineTo(140, -260); ctx.lineTo(0, -380); ctx.closePath(); ink('#00A19A');
    ctx.beginPath(); ctx.arc(0, -130, 88, 0, 7); ink('#FFFDF4');
    for (let h = 0; h < 12; h++) { const a = h / 12 * 6.283; ctx.fillStyle = '#111'; ctx.beginPath(); ctx.arc(Math.sin(a) * 68, -130 - Math.cos(a) * 68, h % 3 ? 4 : 8, 0, 7); ctx.fill(); }
    ctx.strokeStyle = '#111'; ctx.lineWidth = 10; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(0, -130); ctx.lineTo(0, -190); ctx.stroke(); ctx.beginPath(); ctx.moveTo(0, -130); ctx.lineTo(4, -175); ctx.stroke();
    // decorative flowers
    [[-330, -330], [330, -300], [-340, 300], [330, 320]].forEach(([fx, fy], k) => { for (let p = 0; p < 6; p++) { const a = p / 6 * 6.283 + t * 0.5; ctx.beginPath(); ctx.ellipse(fx + Math.cos(a) * 30, fy + Math.sin(a) * 30, 22, 14, a, 0, 7); ink(cols[(k + p) % 5]); } ctx.beginPath(); ctx.arc(fx, fy, 16, 0, 7); ink('#FFD23F'); });
    // two grapes characters laughing in front
    [[-160, 420, 1], [160, 430, -1]].forEach(([gx, gy, d], k) => { const b = bounce(t, k) * 14; ctx.beginPath(); ctx.arc(gx, gy - b, 70, 0, 7); ink('#8DC63F'); ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.ellipse(gx - 24, gy - 30 - b, 16, 10, -0.5, 0, 7); ctx.fill();
      ctx.strokeStyle = '#111'; ctx.lineWidth = 7; ctx.beginPath(); ctx.arc(gx - 24, gy - 6 - b, 11, 3.5, 5.9); ctx.stroke(); ctx.beginPath(); ctx.arc(gx + 24, gy - 6 - b, 11, 3.5, 5.9); ctx.stroke(); ctx.beginPath(); ctx.arc(gx, gy + 16 - b, 24, 0.1, 3.0); ink('#B3123E'); });
    ctx.restore();
    // number + title
    ctx.fillStyle = '#111'; ctx.font = '900 92px Inter'; ctx.textAlign = 'left'; ctx.fillText('12', -cw / 2 + 60, -ch / 2 + 130);
    ctx.textAlign = 'center'; ctx.font = '900 104px "DejaVu Serif"'; ctx.fillText('LA BURLA', 0, ch / 2 - 60);
    ctx.restore();
  },
};
// ---------- STYLE 3: CÓMIC CON TRAMAS ----------
const COM = {
  name: 'Cómic', key: 'comic',
  draw(ctx, t) {
    ctx.fillStyle = '#FFF7E0'; ctx.fillRect(0, 0, W, H);
    const panels = [[40, 220, 1000, 620], [40, 870, 480, 560], [550, 870, 490, 560]];
    panels.forEach((p, i) => {
      const [x, y, w, h] = p; const appear = easeOutBack(clamp((t - i * 0.5) / 0.4)); if (appear <= 0) return;
      ctx.save(); ctx.translate(x + w / 2, y + h / 2); ctx.scale(appear, appear); ctx.translate(-(x + w / 2), -(y + h / 2));
      ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
      this['p' + i](ctx, t, x, y, w, h);
      ctx.restore();
      ctx.strokeStyle = '#111'; ctx.lineWidth = 10; ctx.strokeRect(x, y, w, h); ctx.restore();
    });
  },
  halftone(ctx, x, y, w, h, color, size = 14, fromX = 0, fromY = 0) { ctx.fillStyle = color; for (let yy = y; yy < y + h; yy += size) for (let xx = x + ((yy / size) % 2) * size / 2; xx < x + w; xx += size) { const d = Math.hypot(xx - fromX, yy - fromY) / 900; const r = clamp(d) * size * 0.45; if (r > 0.5) { ctx.beginPath(); ctx.arc(xx, yy, r, 0, 7); ctx.fill(); } } },
  ink(ctx, pts, fill, seed, lw = 7) { wobblePath(ctx, pts, 2.5, seed + Math.floor(ctx.__t * 8)); ctx.fillStyle = fill; ctx.fill(); ctx.strokeStyle = '#111'; ctx.lineWidth = lw; ctx.lineJoin = 'round'; ctx.stroke(); },
  p0(ctx, t, x, y, w, h) { // wide: night square + tower, DONG
    ctx.fillStyle = '#3B4BA8'; ctx.fillRect(x, y, w, h); this.halftone(ctx, x, y, w, h, '#26307A', 16, x + w / 2, y + 200);
    const cx = x + w / 2; this.ink(ctx, rectPts(cx - 330, y + 330, 660, 300), '#E46A4A', 1); for (let i = 0; i < 4; i++) this.ink(ctx, rectPts(cx - 270 + i * 150, y + 380, 70, 110, 20), '#FFD94A', 10 + i, 5);
    this.ink(ctx, rectPts(cx - 100, y + 110, 200, 220), '#F08A60', 2); this.ink(ctx, [[cx - 130, y + 110], [cx + 130, y + 110], [cx, y + 20]], '#6E6EA8', 3);
    this.ink(ctx, ellPts(cx, y + 210, 70, 70), '#FFF7E0', 4); ctx.strokeStyle = '#111'; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(cx, y + 210); ctx.lineTo(cx, y + 160); ctx.stroke();
    const k = (t * 1.2) % 1; ctx.save(); ctx.translate(cx + 260, y + 150); ctx.rotate(-0.15); ctx.scale(0.8 + k * 0.3, 0.8 + k * 0.3); ctx.font = '900 110px Inter'; ctx.textAlign = 'center'; ctx.lineWidth = 14; ctx.strokeStyle = '#111'; ctx.strokeText('¡DONG!', 0, 0); ctx.fillStyle = '#FFD94A'; ctx.fillText('¡DONG!', 0, 0); ctx.restore();
    ctx.fillStyle = '#FFD94A'; ctx.fillRect(x, y, 380, 70); ctx.strokeStyle = '#111'; ctx.lineWidth = 6; ctx.strokeRect(x, y, 380, 70); ctx.fillStyle = '#111'; ctx.font = '800 44px Inter'; ctx.textAlign = 'left'; ctx.fillText('MADRID, 1882', x + 20, y + 50);
  },
  p1(ctx, t, x, y, w, h) { // close-up rich man with champagne
    ctx.fillStyle = '#F2B8C6'; ctx.fillRect(x, y, w, h); this.halftone(ctx, x, y, w, h, '#E08AA2', 14, x, y + h);
    const cx = x + w / 2, cy = y + 330; this.ink(ctx, rectPts(cx - 150, cy + 60, 300, 260), '#26324F', 20); this.ink(ctx, ellPts(cx, cy - 20, 110, 125), '#F1C9A5', 21);
    this.ink(ctx, [[cx - 120, cy - 110], [cx + 120, cy - 110], [cx + 90, cy - 230], [cx - 90, cy - 230]], '#1A1A1A', 22); this.ink(ctx, rectPts(cx - 160, cy - 120, 320, 22, 40), '#1A1A1A', 23);
    ctx.strokeStyle = '#111'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(cx - 60, cy - 30); ctx.lineTo(cx - 20, cy - 34); ctx.moveTo(cx + 20, cy - 34); ctx.lineTo(cx + 60, cy - 30); ctx.stroke();
    ctx.fillStyle = '#3B2A20'; ctx.beginPath(); ctx.ellipse(cx - 28, cy + 30, 34, 12, 0.25, 0, 7); ctx.fill(); ctx.beginPath(); ctx.ellipse(cx + 28, cy + 30, 34, 12, -0.25, 0, 7); ctx.fill();
    this.ink(ctx, [[cx + 120, cy + 40], [cx + 190, cy + 40], [cx + 160, cy + 130], [cx + 150, cy + 130]], 'rgba(255,230,150,0.95)', 24, 5);
    this.bubble(ctx, x + 30, y + 30, 330, 120, '¡Uvas con champán!', cx, cy - 140);
  },
  p2(ctx, t, x, y, w, h) { // the people laughing
    ctx.fillStyle = '#FFD94A'; ctx.fillRect(x, y, w, h); this.halftone(ctx, x, y, w, h, '#F0A92E', 14, x + w / 2, y + h / 2);
    // speed lines
    ctx.strokeStyle = 'rgba(0,0,0,0.35)'; ctx.lineWidth = 3; for (let k = 0; k < 30; k++) { const a = k / 30 * 6.283; ctx.beginPath(); ctx.moveTo(x + w / 2 + Math.cos(a) * 160, y + 330 + Math.sin(a) * 160); ctx.lineTo(x + w / 2 + Math.cos(a) * 600, y + 330 + Math.sin(a) * 600); ctx.stroke(); }
    [[x + 150, 0, '#C93A3A'], [x + 340, 1, '#2F7A70']].forEach(([px, k, col]) => { const b = bounce(t, k) * 18; const cy = y + 330 - b;
      this.ink(ctx, rectPts(px - 80, cy + 100, 160, 200), col, 30 + k); this.ink(ctx, ellPts(px, cy, 85, 95), '#E9B48A', 32 + k);
      ctx.strokeStyle = '#111'; ctx.lineWidth = 7; ctx.beginPath(); ctx.arc(px - 30, cy - 10, 14, 3.5, 5.9); ctx.stroke(); ctx.beginPath(); ctx.arc(px + 30, cy - 10, 14, 3.5, 5.9); ctx.stroke();
      this.ink(ctx, ellPts(px, cy + 40, 36, 26 + 6 * bounce(t, k)), '#8A1E2E', 34 + k, 5);
      this.ink(ctx, ellPts(px + (k ? -70 : 70), cy - 120, 18, 18), '#8DC63F', 36 + k, 5); });
    ctx.save(); ctx.translate(x + w / 2, y + h - 90); ctx.rotate(0.06); ctx.font = '900 96px Inter'; ctx.textAlign = 'center'; ctx.lineWidth = 14; ctx.strokeStyle = '#111'; ctx.strokeText('¡JA JA!', 0, 0); ctx.fillStyle = '#FF5A7A'; ctx.fillText('¡JA JA!', 0, 0); ctx.restore();
  },
  bubble(ctx, x, y, w, h, txt, tx, ty) { ctx.fillStyle = '#fff'; ctx.strokeStyle = '#111'; ctx.lineWidth = 6; rr(ctx, x, y, w, h, 50); ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x + w * 0.55, y + h - 3); ctx.lineTo(tx, ty); ctx.lineTo(x + w * 0.75, y + h - 3); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#111'; ctx.font = '800 38px Inter'; ctx.textAlign = 'center'; ctx.fillText(txt, x + w / 2, y + h / 2 + 14); },
};
// ---------- STYLE 4: PAPEL RECORTADO 2.5D ----------
const PAP = {
  name: 'Papel recortado', key: 'papel',
  layer(ctx, depth, t, fn) { const px = Math.sin(t * 0.6) * 40 * depth, py = Math.cos(t * 0.5) * 10 * depth; ctx.save(); ctx.translate(px, py);
    // shadow pass
    ctx.save(); ctx.shadowColor = 'rgba(40,20,10,0.45)'; ctx.shadowBlur = 18; ctx.shadowOffsetX = 8; ctx.shadowOffsetY = 12; fn(ctx); ctx.restore(); ctx.restore(); },
  cut(ctx, pts, fill, seed) { wobblePath(ctx, pts, 3, seed); ctx.fillStyle = fill; ctx.fill(); },
  draw(ctx, t) {
    ctx.fillStyle = '#2C3A63'; ctx.fillRect(0, 0, W, H);
    this.layer(ctx, 0.1, t, (c) => { this.cut(c, ellPts(800, 300, 90, 90), '#F6E7B8', 1); for (let i = 0; i < 14; i++) this.cut(c, ellPts(80 + i * 73 % W, 120 + (i * 151) % 700, 7, 7, 8), '#F6E7B8', 10 + i); });
    this.layer(ctx, 0.25, t, (c) => { const pts = [[-50, 1150]]; for (let i = 0; i <= 12; i++) pts.push([i * 95, 1000 - (i * 67 % 190)]); pts.push([W + 50, 1150]); pts.push([W + 50, H]); pts.push([-50, H]); this.cut(c, pts, '#3E4E80', 2); });
    this.layer(ctx, 0.45, t, (c) => { const cx = 540, by = GROUND - 20;
      this.cut(c, rectPts(cx - 380, by - 540, 760, 540), '#C8694E', 3); for (let i = 0; i < 4; i++) this.cut(c, rectPts(cx - 290 + i * 160, by - 450, 90, 160, 20), '#F7D47A', 20 + i);
      this.cut(c, rectPts(cx - 120, by - 860, 240, 330), '#DE8662', 4); this.cut(c, [[cx - 150, by - 860], [cx + 150, by - 860], [cx, by - 990]], '#5B5E8F', 5);
      this.cut(c, ellPts(cx, by - 700, 92, 92), '#FBF3DC', 6); });
    this.layer(ctx, 0.45, t, (c) => { const cx = 540, by = GROUND - 20; c.strokeStyle = '#3A2420'; c.lineWidth = 10; c.lineCap = 'round'; c.beginPath(); c.moveTo(cx, by - 700); c.lineTo(cx, by - 760); c.moveTo(cx, by - 700); c.lineTo(cx + 6, by - 755); c.stroke(); });
    this.layer(ctx, 0.7, t, (c) => { this.cut(c, [[-50, GROUND - 40], [W + 50, GROUND - 60], [W + 50, H], [-50, H]], '#8A6A50', 7); });
    CHARS.forEach((ch, k) => this.layer(ctx, 0.85, t, (c) => { const b = bounce(t, ch.ph) * 16; const x = ch.x, y = GROUND - 30 - b;
      this.cut(c, [[x - 60, y - 300], [x + 60, y - 300], [x + 80, y], [x - 80, y]], ch.shirt, 40 + k); this.cut(c, ellPts(x, y - 370, 62, 70), ch.skin, 50 + k); this.cut(c, ellPts(x, y - 420, 64, 34), ch.hair, 60 + k);
      c.fillStyle = '#2A1C14'; c.beginPath(); c.arc(x - 22, y - 380, 7, 0, 7); c.arc(x + 22, y - 380, 7, 0, 7); c.fill(); c.fillStyle = '#7A2433'; c.beginPath(); c.ellipse(x, y - 345, 18, 10 + 5 * bounce(t, ch.ph), 0, 0, Math.PI); c.fill();
      this.cut(c, ellPts(x + (k % 2 ? -80 : 80), y - 470, 18, 18, 16), '#9CCB4B', 70 + k); }));
    // paper texture
    const R = rng(3); ctx.globalAlpha = 0.08; for (let i = 0; i < 2500; i++) { ctx.fillStyle = R() > 0.5 ? '#fff' : '#000'; ctx.fillRect(R() * W, R() * H, 2, 2); } ctx.globalAlpha = 1;
  },
};
const STYLES = [V, LOT, COM, PAP];
window.renderStyle = (key, t) => { const c = document.getElementById('c'); const ctx = c.getContext('2d'); ctx.__t = t; ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, W, H); STYLES.find((s) => s.key === key).draw(ctx, t);
  ctx.save(); ctx.globalAlpha = 0.6; ctx.font = 'bold 34px Inter'; ctx.fillStyle = '#fff'; ctx.textAlign = 'right'; ctx.shadowColor = 'rgba(0,0,0,0.8)'; ctx.shadowBlur = 8; ctx.fillText('@ElRorey', W - 40, 90); ctx.restore();
  return c.toDataURL('image/png'); };
