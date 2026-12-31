(function () {
  const node = typeof require !== 'undefined';
  const U = node ? require('./engine/util') : globalThis.U;
  const MU = node ? require('./engine/music') : globalThis.MUSIC;
  const D = node ? require('./tl.js') : globalThis.TLDATA;
  const FPS = 30, FORMAT = U.pickFormat('9:16');
  const [W, H] = U.formatSize(FORMAT); const SAFE = U.safeArea(W, H); const WIDE = false;
  const clock = MU.makeClock({ bpm: 66, offset: 0 }); const { T, BEAT } = clock;
  const DURATION = D.total; const st = D.starts;
  const wt = (i, key, n = 0) => { const ws = D.words[i].filter((x) => x[1].toLowerCase().replace(/[^a-záéíóúñ]/g, '').startsWith(key.toLowerCase())); return ws[n] ? ws[n][0] : st[i]; };
  const ev = { s: st,
    besar: wt(0, 'besar'), ciudad: wt(1, 'su'), cm: wt(1, 'sesenta'), carmen: wt(2, 'carmen'), rico: wt(2, 'rico'), y2: wt(2, 'y', 1), luis: wt(2, 'luis'),
    encerro: wt(3, 'encerró'), pero: wt(3, 'pero'), sus: wt(4, 'sus'), noche: wt(4, 'cada'), mano: wt(4, 'tomaban'),
    descubrio: wt(5, 'descubrió'), la5: wt(5, 'la'), besa: wt(5, 'besar'), ultima: wt(5, 'última'),
    leyenda: wt(6, 'es'), cambian: wt(6, 'cambian'), tercer: wt(7, 'tercer'), beso7: wt(7, 'beso'), dicen: wt(7, 'dicen'), mala: wt(7, 'quien'),
    etiq: wt(8, 'etiquétalo'), sigueme: wt(8, 'sígueme') };
  const markers = {}; st.forEach((t, i) => { markers['esc' + i] = t; }); Object.keys(ev).forEach((k) => { if (k !== 's') markers[k] = ev[k]; });
  const SCORE = { FPS, FORMAT, W, H, SAFE, WIDE, DURATION, clock, T, BEAT, S: {}, ev, markers, subtitles: D.subtitles, STYLE: 'paper' };
  if (node) module.exports = SCORE; else globalThis.SCORE = SCORE;
})();
