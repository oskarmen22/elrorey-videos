(function () {
  const node = typeof require !== 'undefined';
  const U = node ? require('./engine/util') : globalThis.U;
  const MU = node ? require('./engine/music') : globalThis.MUSIC;
  const D = node ? require('./tl.js') : globalThis.TLDATA;
  const FPS = 30, FORMAT = U.pickFormat('9:16');
  const [W, H] = U.formatSize(FORMAT); const SAFE = U.safeArea(W, H); const WIDE = false;
  const clock = MU.makeClock({ bpm: 100, offset: 0 }); const { T, BEAT } = clock;
  const DURATION = D.total;
  const st = D.starts;
  const wt = (i, key) => { const w = D.words[i].find((x) => x[1].toLowerCase().includes(key.toLowerCase())); return w ? w[0] : st[i]; };
  const ev = {
    s: st, burla: wt(0, 'burla'), deseo: wt(1, 'deseo'), grupo: wt(2, 'grupo'), tele: wt(3, 'desde'),
    productores: wt(4, 'productores'), prensa: wt(4, 'prensa'), valle: wt(5, 'valle'), bolsa: wt(5, 'bolsa'),
    treinta: wt(6, 'treinta'), sigueme: wt(7, 'Sígueme'),
  };
  const S = {}; ['gancho','mexico','v1882','reloj','v1909','bolsas','verdad','cierre'].forEach((k, i) => { S[k] = [i ? st[i] - 0.15 : 0, i < 7 ? st[i + 1] - 0.15 : DURATION]; });
  const markers = { gancho: 0.3, burla: ev.burla, grupo: ev.grupo, tele: ev.tele, productores: ev.productores, prensa: ev.prensa, valle: ev.valle, bolsa: ev.bolsa, treinta: ev.treinta, sigueme: ev.sigueme };
  st.forEach((t, i) => { markers['esc' + i] = t; });
  const SCORE = { FPS, FORMAT, W, H, SAFE, WIDE, DURATION, clock, T, BEAT, S, ev, markers, subtitles: D.subtitles, STYLE: 'paper' };
  if (node) module.exports = SCORE; else globalThis.SCORE = SCORE;
})();
