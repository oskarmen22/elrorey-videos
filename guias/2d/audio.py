import json, subprocess, numpy as np, wave
SR=48000
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
W=json.load(open('words.json'))['words']
segs=[]; t=0.3; GAP=0.25
pieces=[np.zeros(int(SR*0.3),dtype=np.float32)]
for i in range(8):
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'raw{i}.mp3','-af','highpass=f=80,acompressor=threshold=-18dB:ratio=2.5:attack=10:release=150,aresample=48000','-ac','1','-f','f32le',f'p{i}.f32'],check=True)
    a=np.fromfile(f'p{i}.f32',dtype=np.float32)
    d=len(a)/SR
    segs.append({'start':t,'dur':d,'words':[[t+o,du,tx] for o,du,tx in W[str(i)]]})
    pieces.append(a); pieces.append(np.zeros(int(SR*GAP),dtype=np.float32)); t+=d+GAP
pieces.append(np.zeros(int(SR*0.6),dtype=np.float32)); total=t+0.6-GAP+0.0
voice=np.concatenate(pieces); total=len(voice)/SR
voice.tofile('voice.f32')
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','1','-i','voice.f32','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000','voice.wav'],check=True)
# music: soft festive pad + gentle bell arpeggio
n=int(total*SR); tt=np.arange(n)/SR
chords=[[261.63,329.63,392.0],[220.0,261.63,329.63],[174.61,220.0,261.63],[196.0,246.94,293.66]]
m=np.zeros(n)
bar=2.4
for k in range(int(total/bar)+1):
    ch=chords[k%4]; s=int(k*bar*SR); e=min(n,int((k+1)*bar*SR)+int(0.3*SR))
    if s>=n: break
    x=tt[s:e]-k*bar
    env=np.minimum(1,x/0.4)*np.exp(-np.maximum(0,x-bar)*6)
    for f in ch: m[s:e]+=0.12*np.sin(2*np.pi*f*x)*env + 0.04*np.sin(2*np.pi*f*2*x)*env
    for j,f in enumerate([ch[0]*2,ch[1]*2,ch[2]*2,ch[1]*2]):
        bs=s+int(j*bar/4*SR); be=min(n,bs+int(1.2*SR))
        if bs>=n: continue
        y=tt[bs:be]-tt[bs]
        m[bs:be]+=0.10*np.sin(2*np.pi*f*y)*np.exp(-y*3.5)+0.03*np.sin(2*np.pi*f*3*y)*np.exp(-y*6)
fade=np.minimum(1,np.minimum(tt/1.0,(total-tt)/1.5))
m*=fade
m=m/np.max(np.abs(m))*0.5
(m.astype(np.float32)).tofile('music.f32')
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','1','-i','music.f32','-af','loudnorm=I=-36:TP=-9:LRA=11','-ar','48000','music.wav'],check=True)
subprocess.run(['ffmpeg','-y','-v','error','-i','voice.wav','-i','music.wav','-filter_complex','[0][1]amix=inputs=2:duration=longest:normalize=0','-ar','48000','-ac','2','mix.wav'],check=True)
json.dump({'total':total,'segs':segs},open('timeline.json','w'),ensure_ascii=False)
print(total, dur('mix.wav'), dur('music.wav'))
