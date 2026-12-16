
import numpy as np, scipy.signal as ss, soundfile as sf, subprocess, json, re
SR=48000
rng=np.random.default_rng(7)            # deterministic
def t(d): return np.arange(int(d*SR))/SR
def env(n,a,r):                          # exp attack/decay
    e=np.ones(n); na=max(1,int(a*SR)); e[:na]=np.linspace(0,1,na)
    e[na:]=np.exp(-np.arange(n-na)/(r*SR)); return e
def bp(x,lo,hi,o=4):
    return ss.sosfilt(ss.butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=4): return ss.sosfilt(ss.butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=4): return ss.sosfilt(ss.butter(o,f,'high',fs=SR,output='sos'),x)
def norm(x,pk): return x/np.max(np.abs(x))*10**(pk/20)
def fade(x,ms=3):
    n=int(ms/1000*SR); x=x.copy(); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x
def sat(x,d=2.0): return np.tanh(d*x)/np.tanh(d)

def impact(f0=55,d=1.6):                 # sub + body + click + tail
    tt=t(d); sub=np.sin(2*np.pi*(f0+40*np.exp(-tt*18))*tt)*env(len(tt),.002,.45)
    body=bp(rng.standard_normal(len(tt)),120,900)*env(len(tt),.001,.12)
    click=hp(rng.standard_normal(len(tt)),3000)*env(len(tt),.0005,.008)
    tail=lp(rng.standard_normal(len(tt)),2500)*env(len(tt),.02,.5)
    return fade(norm(sat(1.0*sub+.5*body/np.max(abs(body))+.25*click/np.max(abs(click))+.2*tail/np.max(abs(tail)),1.5),-3))
def whoosh(d=.6,f_a=300,f_b=6000):       # noise through 12 log-spaced bands, a gaussian "spotlight" sweeps up
    n=int(d*SR); x=rng.standard_normal(n); cs=np.geomspace(f_a,f_b,12); pos=np.linspace(0,1,n)
    y=np.zeros(n)
    for k,c in enumerate(cs):
        g=np.exp(-((pos-k/11)/0.18)**2); y+=bp(x,c*.7,min(c*1.45,SR*.45))*g
    e=np.sin(np.pi*pos**0.8)**2
    return fade(norm(y*e,-6),10)
def riser(d=2.0):
    tt=t(d); ph=2*np.pi*np.cumsum(200*np.geomspace(1,8,len(tt)))/SR
    n=hp(rng.standard_normal(len(tt)),2000)*np.linspace(0,1,len(tt))**2
    return fade(norm(np.sin(ph)*.4*np.linspace(0,1,len(tt))**2+n*.3,-8),5)
def click(f=2400,d=.05):
    tt=t(d); return fade(norm(np.sin(2*np.pi*f*tt)*env(len(tt),.0003,.008),-12),1)
def logo(root=220.0,d=1.8):              # consonant partials (1,1.5,2,3) bell
    tt=t(d); x=sum(a*np.sin(2*np.pi*root*r*tt)*env(len(tt),.003,dd) for r,a,dd in [(1,1,.9),(1.5,.5,.6),(2,.4,.5),(3,.2,.3)])
    return fade(norm(x,-6),5)
def centroid(x):
    S=np.abs(np.fft.rfft(x)); f=np.fft.rfftfreq(len(x),1/SR); return float((S*f).sum()/S.sum())

def place(buf,x,at,gain_db):
    i=int(at*SR); g=10**(gain_db/20); buf[i:i+len(x)]+=x[:len(buf)-i]*g
def crossover(x,f=(150,1200,4000)):
    sos=[ss.butter(4,fc,'low',fs=SR,output='sos') for fc in f]; bands=[]; rest=x
    for s in sos: lo=ss.sosfiltfilt(s,rest); bands.append(lo); rest=rest-lo
    bands.append(rest); return bands      # sums back perfectly
def env_follow(x,att=.005,rel=.25):
    a=np.exp(-1/(att*SR)); r=np.exp(-1/(rel*SR)); e=np.zeros(len(x)); c=0
    ax=np.abs(x)
    for i,v in enumerate(ax):
        c=a*c+(1-a)*v if v>c else r*c+(1-r)*v; e[i]=c
    return e
def duck_music(mx,vo,depths=(-2,-7,-9,-3),thr=.02):   # per-band duck under VO
    k=np.clip(env_follow(vo)/thr,0,1); k=lp(k,30,2)
    bands=crossover(mx); out=0
    for b,d in zip(bands,depths): out=out+b*10**((d*np.clip(k,0,1))/20)
    return out
def to_stereo(m,w=.2):                   # mono-safe: side from decorrelated allpass-ish delay of HF only
    h=hp(m,2500); side=np.roll(h,int(.011*SR))*w
    return np.stack([m+side,m-side],1)
def ffm(path):
    r=subprocess.run(['ffmpeg','-nostats','-i',path,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    s=r[r.rfind('Summary:'):]
    g=lambda p: float(re.search(p,s).group(1))
    return dict(I=g(r'I:\s+(-?[\d.]+) LUFS'),LRA=g(r'LRA:\s+([\d.]+) LU'),TP=g(r'Peak:\s+(-?[\d.]+) dBFS'))

D=20; N=D*SR
vo=np.zeros(N)                           # stand-in "VO": modulated band noise
for s,e in [(1,4),(5,9),(10.5,14)]:
    i,j=int(s*SR),int(e*SR); seg=bp(rng.standard_normal(j-i),150,3500)*(0.5+0.5*np.sin(2*np.pi*3.5*t(e-s)))**2; vo[i:j]=seg
vo=norm(vo,-6)
mx=np.zeros(N); tt=t(D)
for k,f in enumerate([110,165,220,330]): mx+=np.sin(2*np.pi*f*tt+k)*.2
mx=norm(mx*(1+.3*np.sin(2*np.pi*2*tt)),-6)
fx=np.zeros(N)
place(fx,riser(2),12,-14); place(fx,impact(),14,-6); place(fx,whoosh(),4.4,-12); place(fx,whoosh(.5,500,5000),9.3,-13)
for a in (1.5,2.7,5.5): place(fx,click(),a,-14)
place(fx,logo(),15.2,-10)
mx_d=duck_music(mx,vo)
m_lufs=lambda x: -0.691+10*np.log10(np.mean(x**2)+1e-12)
mono=norm(vo,0)*10**(-1.0/20)*0+vo
mix=vo*10**((-16-m_lufs(vo))/20)*1.0 + mx_d*10**((-27-m_lufs(mx_d))/20) + fx*10**(-3/20)*0.35
st=to_stereo(mix); st[:,:]=st
sf.write('premaster.wav',st,SR,subtype='FLOAT')
af='loudnorm=I=-15:TP=-3:LRA=7:linear=true,alimiter=limit=0.708:level=disabled:attack=5:release=50'
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','premaster.wav','-af','aresample=96000,'+af+',aresample=48000','-c:a','aac','-b:a','192k','master.m4a'],check=True)
print(ffm('master.m4a'))
for n,x in [('impact',impact()),('whoosh',whoosh()),('riser',riser()),('click',click()),('logo',logo())]:
    print(n,round(len(x)/SR,3),round(20*np.log10(np.max(abs(x))),1),round(centroid(x)))
L,R=st[:,0],st[:,1]; print('corr',np.corrcoef(L,R)[0,1])
