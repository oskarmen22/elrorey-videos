(function () {
  const U = globalThis.U, G = globalThis.G, S = globalThis.SCORE, Studio = globalThis.Studio;
  const { clamp, lerp, ease } = U; const ev = S.ev; const W = G.W, H = G.H;
  const CX = 540, CY = 1010;
  const k = (t, a, d) => clamp((t - a) / d);
  function fondo(ctx, t) { const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#E85A9C'); g.addColorStop(0.55, '#8A3FB5'); g.addColorStop(1, '#3E2A6E'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    for (let i = 0; i < 9; i++) G.ellipse(ctx, (i * 173 + t * 20) % (W + 200) - 100, 820 + (i % 3) * 210, 120, 70, { fill: 'rgba(120,200,110,0.25)', lw: 0, seed: 400 + i });
    G.rrect(ctx, 90, 760, 900, 570, 60, { fill: 'rgba(255,248,230,0.92)', seed: 2 }); }
  function petalo(ctx, a, L, wd, col, seed) { ctx.save(); ctx.translate(CX, CY); ctx.rotate(a); G.ellipse(ctx, 0, -L * 0.55, wd, L * 0.55, { fill: col, seed }); ctx.restore(); }
  function flor(ctx, t, cierre) {
    const s = ease.outBack(k(t, 0, 0.4)) * (1 - cierre * 0.75);
    ctx.save(); ctx.translate(CX, CY); ctx.scale(s, s); ctx.translate(-CX, -CY);
    for (let i = 0; i < 5; i++) petalo(ctx, i / 5 * Math.PI * 2 + Math.sin(t * 2) * 0.03, 240, 62, '#E9EFA0', 10 + i);
    G.ellipse(ctx, CX, CY + 20, 105, 120, { fill: '#F6E27A', seed: 20 }); // labelo
    G.ellipse(ctx, CX, CY + 40, 60, 70, { fill: '#E9B84A', seed: 21 });
    // la telita (rostelo) que separa las dos partes
    const up = k(t, ev.levanta, 0.4);
    ctx.save(); ctx.translate(CX, CY - 10); ctx.rotate(-up * 0.9); G.rrect(ctx, -6, -8, 70, 18, 8, { fill: '#C0D86A', seed: 22 }); ctx.restore();
    G.ellipse(ctx, CX, CY - 40, 26, 18, { fill: '#FFF7C8', seed: 23 }); // polen arriba
    G.ellipse(ctx, CX, CY + 15, 22, 14, { fill: '#B8D45A', seed: 24 }); // estigma abajo
    ctx.restore();
  }
  function vara(ctx, t) { const a = k(t, ev.vara, 0.6), b = k(t, ev.dedo, 0.4); if (a <= 0 || b >= 1) return;
    const x = lerp(1060, CX + 70, ease.outCubic(a)), y = lerp(1250, CY - 5, ease.outCubic(a)) - k(t, ev.levanta, 0.4) * 30;
    ctx.save(); ctx.globalAlpha = 1 - b; G.line(ctx, [[x, y], [x + 380, y + 230]], { lw: 12, color: '#8A5A2B', seed: 30 }); ctx.restore(); }
  function dedo(ctx, t) { const a = k(t, ev.dedo, 0.5); if (a <= 0) return; const out = k(t, ev.cierra, 0.5);
    const p = ease.outCubic(a) * (1 - out); const press = Math.sin(clamp((t - ev.aprieta) / 0.5) * Math.PI) * 18;
    const x = lerp(-120, CX - 40, p), y = lerp(1300, CY + 10, p) + press;
    G.rrect(ctx, x - 380, y - 30, 360, 90, 45, { fill: '#7A4A2C', seed: 40 });
    G.rrect(ctx, x - 60, y - 34, 120, 78, 39, { fill: '#8E5A36', seed: 41 }); G.ellipse(ctx, x + 30, y + 4, 22, 18, { fill: '#F2C9A8', seed: 42 }); }
  function brillos(ctx, t) { const a = k(t, ev.brillo, 0.6); if (a <= 0 || a >= 1) return;
    for (let i = 0; i < 8; i++) { const an = i / 8 * Math.PI * 2; const r = 80 + a * 160; G.star(ctx, CX + Math.cos(an) * r, CY + Math.sin(an) * r, 22 * (1 - a) + 6, { fill: '#FFE066', rot: an }); } }
  function vaina(ctx, t) { const a = k(t, ev.vaina, 0.9); if (a <= 0) return; const L = 40 + ease.outBack(a) * 220; const bob = Math.sin(t * 5) * 6;
    G.rrect(ctx, CX - 26, CY + 40, 52, L, 26, { fill: a < 1 ? '#6FA83A' : '#5E9A2C', seed: 50 });
    if (a > 0.6) { const ey = CY + 120 + bob; for (const ex of [-11, 11]) { G.ellipse(ctx, CX + ex, ey, 9, 11, { fill: '#fff', lw: 3, seed: 51 + ex }); G.ellipse(ctx, CX + ex, ey + 2, 4, 5, { fill: '#222', lw: 0, seed: 53 + ex }); }
      G.line(ctx, [[CX - 12, ey + 26], [CX, ey + 34], [CX + 12, ey + 26]], { lw: 4, color: '#222', seed: 55 }); } }
  function paso(ctx, n, txt, x, y, t, t0) { const s = ease.outBack(k(t, t0, 0.3)); if (s <= 0) return; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    G.ellipse(ctx, 0, 0, 40, 40, { fill: '#D7263D', seed: 60 + n }); G.text(ctx, String(n), 0, 16, { size: 48, fam: 'Bungee', color: '#fff', align: 'center' });
    G.text(ctx, txt, 60, 14, { size: 40, fam: 'Bungee', color: '#3E2A6E', align: 'left' }); ctx.restore(); }
  Studio.film({ fadeOut: 0, draw(ctx, t) {
    fondo(ctx, t); const cierre = k(t, ev.cierra, 0.6);
    vaina(ctx, t); flor(ctx, t, cierre); vara(ctx, t); dedo(ctx, t); brillos(ctx, t);
    paso(ctx, 1, 'VARITA', 140, 820, t, ev.vara); paso(ctx, 2, 'DEDO', 140, 900, t, ev.dedo); paso(ctx, 3, '¡VAINA!', 620, 820, t, ev.vaina);
  }, post: { vignette: 0.1, grain: 0.02 } });
})();
