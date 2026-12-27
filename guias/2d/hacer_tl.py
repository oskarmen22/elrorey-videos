# Convierte timeline.json + guion.json (de audio.py) en tl.js para el proyecto de animation-studio.
# Uso: python3 hacer_tl.py <carpeta_audio> <carpeta_proyecto>
import json, sys
A, P = sys.argv[1], sys.argv[2]
TL = json.load(open(f'{A}/timeline.json')); G = json.load(open(f'{A}/guion.json'))
subs = []
for i, s in enumerate(TL['segs']):
    toks = G[i].split(); ws = s['words']; blk = []
    assert len(toks) == len(ws), (i, len(toks), len(ws))
    for k, (tok, w) in enumerate(zip(toks, ws)):
        blk.append({'w': tok, 't': round(w[0], 3), 'end': round(w[0] + w[1], 3)})
        if len(blk) >= 5 or tok[-1] in ',.?!:;' or k == len(toks) - 1:
            subs.append(blk); blk = []
out = []
for j, b in enumerate(subs):
    nxt = subs[j + 1][0]['t'] if j + 1 < len(subs) else TL['total']
    out.append({'t': b[0]['t'] - 0.05, 'end': min(nxt - 0.02, b[-1]['end'] + 0.6), 'text': ' '.join(x['w'] for x in b), 'words': b})
words = {i: [[round(a, 3), tx] for a, d, tx in s['words']] for i, s in enumerate(TL['segs'])}
data = {'total': TL['total'], 'starts': [s['start'] for s in TL['segs']], 'words': words, 'subtitles': out}
open(f'{P}/tl.js', 'w').write('(function(){const D=' + json.dumps(data, ensure_ascii=False) + ';if(typeof module!=="undefined")module.exports=D;else globalThis.TLDATA=D;})();\n')
print('tl.js listo:', len(out), 'subtítulos,', TL['total'], 's')
