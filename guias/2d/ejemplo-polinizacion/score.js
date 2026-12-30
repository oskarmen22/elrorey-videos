(function () {
  const node = typeof require !== 'undefined';
  const U = node ? require('./engine/util') : globalThis.U;
  const MU = node ? require('./engine/music') : globalThis.MUSIC;
  const FPS = 30, FORMAT = U.pickFormat('9:16'); const [W, H] = U.formatSize(FORMAT); const SAFE = U.safeArea(W, H);
  const clock = MU.makeClock({ bpm: 100, offset: 0 }); const { T, BEAT } = clock;
  const DURATION = 6.4;
  const ev = { vara: 0.5, levanta: 1.3, dedo: 2.0, aprieta: 2.6, brillo: 3.2, cierra: 3.6, vaina: 4.3 };
  const SCORE = { FPS, FORMAT, W, H, SAFE, WIDE: false, DURATION, clock, T, BEAT, S: {}, ev, markers: ev, subtitles: [], STYLE: 'flat' };
  if (node) module.exports = SCORE; else globalThis.SCORE = SCORE;
})();
