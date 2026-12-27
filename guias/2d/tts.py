import certifi; certifi.where=lambda: '/root/.ccr/ca-bundle.crt'
import edge_tts, asyncio, json, sys, subprocess, re, time
g=json.load(open('guion.json'))
VOICES=['es-MX-JorgeNeural','es-US-AlonsoNeural','es-MX-DaliaNeural','es-US-PalomaNeural']
async def one(i,text,voice):
    c=edge_tts.Communicate(text,voice,rate='+13%',boundary='WordBoundary')
    words=[]; f=open(f'raw{i}.mp3','wb')
    async for ch in c.stream():
        if ch['type']=='audio': f.write(ch['data'])
        elif ch['type']=='WordBoundary': words.append((ch['offset']/1e7,ch['duration']/1e7,ch['text']))
    f.close(); return words
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
def check(i,words,text):
    d=dur(f'raw{i}.mp3'); n=len(text.split())
    vol=subprocess.run(['ffmpeg','-i',f'raw{i}.mp3','-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    mv=float(re.search(r'mean_volume: (-?[\d.]+)',vol).group(1))
    ok= words and mv>-35 and 2<=n/d<=4.5
    print(i,round(d,2),n,round(n/d,2),mv,len(words),ok); return ok
for voice in VOICES:
    allok=True; data={}
    for i,t in enumerate(g):
        ok=False
        for a in range(3):
            try:
                w=asyncio.run(one(i,t,voice))
                if check(i,w,t): ok=True; data[i]=w; break
            except Exception as e: print('err',voice,i,e)
            time.sleep(20)
        if not ok: allok=False; break
    if allok:
        json.dump({'voice':voice,'words':data},open('words.json','w'),ensure_ascii=False); print('VOICE',voice); sys.exit(0)
sys.exit(1)
