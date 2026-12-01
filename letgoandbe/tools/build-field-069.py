from pathlib import Path
import subprocess as sp, numpy as np, scipy.ndimage as nd, json
P=Path('public'); D=P/'audio/field-069'; D.mkdir(exist_ok=True)
R=48000; F=1152; B=192; L=1420; N=L*F

def decode(p):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-ar',str(R),'-ac','2','-f','f32le','-']),dtype='<f4').reshape(-1,2).copy()
def encode(x,p=None,raw=False):
 cmd=['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','64k']
 if raw: cmd+=['-reservoir','0','-write_xing','0','-id3v2_version','0','-f','mp3','-']
 else: cmd +=[str(p)]
 return sp.run(cmd,input=np.asarray(x,dtype='<f4').tobytes(),stdout=sp.PIPE,check=True).stdout
base=decode(P/'audio/custom/aum-loop.mp3'); assert len(base)==N
t=np.arange(N)/R; dur=N/R; theta=2*np.pi*round(58.27047*dur)*t/dur
mod=.93+.07*np.cos(2*np.pi*t/dur)
rms=np.sqrt(np.mean(base**2,axis=1)); env=np.sqrt(np.maximum(0,nd.uniform_filter1d(rms*rms,size=4800,mode='wrap')))
gain=np.clip(.12/np.maximum(env,.035),1,1.65); gain=nd.gaussian_filter1d(gain[::480],sigma=18,mode='wrap'); gain=np.interp(np.arange(N),np.arange(len(gain))*480,gain,period=N)
bed=.064*np.sin(theta)+.051*np.sin(2*theta+.35)+.029*np.sin(3*theta+1.0)+.015*np.sin(4*theta+.5)
left=bed+.012*np.sin(5*theta+.7); right=bed+.012*np.sin(5*theta+1.1)
x=.70*base*gain[:,None]+mod[:,None]*np.stack((left,right),axis=1)
k=2400; delta=x[-1]-x[0]; x[:k]+=delta[None,:]*(.5+.5*np.cos(np.pi*np.arange(k)/k))[:,None]
x=np.asarray(x,np.float32); x*=min(1,.90/np.max(abs(x)))
raw=encode(np.tile(x,(3,1)),raw=True); loop=raw[L*B:2*L*B]; assert len(loop)==L*B
(D/'loop.mp3').write_bytes(loop)
x=decode(D/'loop.mp3'); assert len(x)==N
bell=decode(P/'chime.wav'); T=100; END=240
tails=[]
for phase in range(71):
 start=((phase*2500-T)%L)*F
 idx=(start+np.arange(END*F))%N; y=x[idx].copy(); fade=np.clip(1-np.arange(END*F)/(T*F),0,1)**.65; y*=fade[:,None]; y[T*F:T*F+min(len(bell),(END-T)*F)]+=bell[:min(len(bell),(END-T)*F)]
 prefix=x[(start+np.arange(-2*F,0))%N]; q=encode(np.concatenate((prefix,y,np.zeros((2*F,2),np.float32))),raw=True); tails.append(q[2*B:(2+END)*B])
(D/'tails.mp3').write_bytes(b''.join(tails)); assert (D/'tails.mp3').stat().st_size==71*END*B
encode(np.tile(x,(2,1)),P/'sound-aum-field-069.mp3')
report={}
for m in [1,3,5,10,15,30]:
 voice=decode(P/f'audio/lewis/session-{m}-bell.mp3'); n=len(voice); end=m*60*R; out=D/f'guided-{m}-bell.mp3'
 step=960; v=voice[:end,0]; pad=(-len(v))%step; a=np.pad(v,(0,pad)).reshape(-1,step); e=np.sqrt(np.mean(a*a,axis=1)); active=nd.maximum_filter1d(e,size=65)>0.0045
 gain=np.where(active,.075,.28).astype(np.float32); gain=nd.gaussian_filter1d(gain,sigma=10); gain=np.minimum(gain,.28)
 cmd=['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','64k',str(out)]
 proc=sp.Popen(cmd,stdin=sp.PIPE); peak=0
 for i in range(0,n,R*15):
  j=min(n,i+R*15); ids=np.arange(i,j); g=np.interp(ids,np.arange(len(gain))*step,gain).astype(np.float32); g*=np.clip((end-ids)/(2.4*R),0,1); g*=np.clip(ids/(.5*R),0,1)
  mixed=voice[i:j]+x[ids%N]*g[:,None]; peak=max(peak,float(np.max(abs(mixed)))); proc.stdin.write(mixed.astype('<f4').tobytes())
 proc.stdin.close(); assert proc.wait()==0; report[m]={'duration':n/R,'peak_before_encoding':peak,'bytes':out.stat().st_size}; print(m,report[m],flush=True)
 del voice,v,a,e,active,gain
Path('docs/V069-AUDIO-AUDIT.json').write_text(json.dumps(report,indent=2))
