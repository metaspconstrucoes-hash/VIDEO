import librosa,numpy as np,json
y,sr=librosa.load("/tmp/claude-0/s/664154073996/scratchpad/ref/churchill/a.wav",sr=22050,mono=True)
print(len(y)/sr)
hop=sr//10
rms=librosa.feature.rms(y=y,frame_length=2048,hop_length=hop)[0]
db=20*np.log10(rms+1e-6)
S=np.abs(librosa.stft(y,n_fft=2048,hop_length=hop))**2;fr=librosa.fft_frequencies(sr=sr,n_fft=2048)
def band(a,b):return 10*np.log10(S[(fr>=a)&(fr<b)].sum(0)+1e-9)
low=band(40,200);mid=band(300,3400);hi=band(4000,10000)
flat=librosa.feature.spectral_flatness(y=y,hop_length=hop)[0]
for s in range(0,94,2):
    i=slice(s*10,s*10+20)
    print(f"{s:3d}s rms={db[i].mean():6.1f} low={low[i].mean():5.1f} mid={mid[i].mean():5.1f} hi={hi[i].mean():5.1f} flat={flat[i].mean():.3f}")
tempo,b=librosa.beat.beat_track(y=y,sr=sr);print("tempo",tempo)
json.dump({"rms":db.tolist()},open("analysis/audio_rms.json","w"))
