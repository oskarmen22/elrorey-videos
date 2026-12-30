(function () {
  const node = typeof require !== 'undefined';
  const U = node ? require('./engine/util') : globalThis.U;
  const MU = node ? require('./engine/music') : globalThis.MUSIC;
  const D = node ? require('./tl.js') : globalThis.TLDATA;
  const FPS = 30, FORMAT = U.pickFormat('9:16');
  const [W, H] = U.formatSize(FORMAT); const SAFE = U.safeArea(W, H); const WIDE = false;
  const clock = MU.makeClock({ bpm: 100, offset: 0 }); const { T, BEAT } = clock;
  const DURATION = D.total; const st = D.starts;
  const wt = (i, key) => { const w = D.words[i].find((x) => x[1].toLowerCase().includes(key.toLowerCase())); return w ? w[0] : st[i]; };
  const ev = { s: st,
    marzo: wt(0, 'muchos'), latin: wt(1, 'latín'), meses: wt(1, 'Eran'), jano: wt(2, 'Jano'), caras: wt(2, 'dos'),
    consules: wt(3, 'cónsules'), guerra: wt(3, 'Se'), sosi: wt(4, 'astrónomo'), anio45: wt(4, 'Desde'),
    ingl: wt(5, 'Inglaterra'), ven: wt(5, 'Venecia'), fra: wt(5, 'Francia'), greg: wt(6, 'papa'), ingl2: wt(6, 'tardó'),
    sabias: wt(7, 'sabías'), sigueme: wt(7, 'Sígueme') };
  const markers = {}; st.forEach((t, i) => { markers['esc' + i] = t; }); Object.keys(ev).forEach((k) => { if (k !== 's') markers[k] = ev[k]; });
  const SCORE = { FPS, FORMAT, W, H, SAFE, WIDE, DURATION, clock, T, BEAT, S: {}, ev, markers, subtitles: D.subtitles, STYLE: 'chalk' };
  if (node) module.exports = SCORE; else globalThis.SCORE = SCORE;
})();
