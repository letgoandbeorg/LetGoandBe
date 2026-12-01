from pathlib import Path
import subprocess as sp,numpy as np, scipy.ndimage as nd, json
P=Path('public'); D=P/'audio/field-091'; W=P/'audio/woodland-091'; D.mkdir(exist_ok=True); W.mkdir(exist_ok=True)
R=48000; F=1152; B=192
def dec(p):return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-ar',str(R),'-ac','2','-f','f32le','-']),dtype='<f4').reshape(-1,2).copy()
def enc(x,p=None,raw=False):
 cmd=['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','64k']
 cmd+=['-reservoir','0','-write_xing','0','-id3v2_version','0','-f','mp3','-'] if raw else [str(p)]
 return sp.run(cmd,input=np.asarray(x,dtype='<f4').tobytes(),stdout=sp.PIPE,check=True).stdout
x=dec(P/'audio/field-069/loop.mp3'); N=len(x); print('AUM loop',N,flush=True)
rng=np.random.default_rng(691); M=60*R; t=np.arange(M)/R; freq=np.fft.rfftfreq(M,1/R)
def noise(lo,hi):
 z=rng.standard_normal(M).astype(np.float32); s=np.fft.rfft(z); weight=(freq/np.maximum(freq+lo,1))**2/(1+(freq/hi)**4)**.5; y=np.fft.irfft(s*weight,n=M).astype(np.float32); return y/(np.std(y)+1e-8)
base=noise(120,850); leaves=noise(1100,5700); air=noise(500,2200); side=noise(400,3000)
env=.80+.10*np.sin(2*np.pi*t/12+.5)+.08*np.sin(2*np.pi*t/7.5+1.3)+.03*np.sin(2*np.pi*t/3)
wood=np.stack([.021*base+.013*air+.010*leaves*env+.004*side,.021*base+.013*air+.010*leaves*env-.004*side],axis=1).astype(np.float32)
for at,f0,pan in [(9.8,2350,.3),(24.6,3100,.75),(43.2,2700,.35),(52.4,3200,.7)]:
 for k in range(2):
  l=int(R*.19); q=np.arange(l)/R; bird=.025*np.sin(2*np.pi*(f0*q+500*q*q)+.22*np.sin(2*np.pi*34*q))*np.sin(np.pi*np.arange(l)/l)**2; i=int((at+.28*k)*R);wood[i:i+l]+=bird[:,None]*np.array([1-pan,pan])[None,:]
raw=enc(np.tile(wood,(3,1)),raw=True); (W/'minute.mp3').write_bytes(raw[2500*B:5000*B]); w=dec(W/'minute.mp3'); assert len(w)==M
bell=dec(P/'chime.wav'); final=np.zeros((2640*F,2),np.float32);final[:M]=w; final[M-R*2:M]*=np.linspace(1,0,R*2)[:,None]; final[M:M+min(len(bell),140*F)]=bell[:140*F]; prefix=w[-2*F:]; raw=enc(np.concatenate((prefix,final,np.zeros((2*F,2),np.float32))),raw=True); (W/'final.mp3').write_bytes(raw[2*B:2642*B]); enc(w,P/'sound-woodland-091.mp3')
report={}
for m in [1,3,5,10,15,30]:
 voice=dec(P/f'audio/lewis/session-{m}-bell.mp3'); n=len(voice); end=m*60*R; step=960; v=voice[:end,0]; a=np.pad(v,(0,(-len(v))%step)).reshape(-1,step); e=np.sqrt(np.mean(a*a,axis=1)); active=nd.maximum_filter1d(e,size=45)>0.0045
 for typ,bed,outdir,low,high in [('aum',x,D,.24,.82),('woodland',w,W,.35,.85)]:
  gain=nd.gaussian_filter1d(np.where(active,low,high).astype(np.float32),sigma=8); out=outdir/f'guided-{m}-bell.mp3'; proc=sp.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','64k',str(out)],stdin=sp.PIPE); peak=0
  for i in range(0,n,R*10):
   j=min(n,i+R*10); ids=np.arange(i,j); g=np.interp(ids,np.arange(len(gain))*step,gain).astype(np.float32); g*=np.clip((end-ids)/(2.4*R),0,1); g*=np.clip(ids/(.4*R),0,1); bg=bed[ids%len(bed)]*g[:,None]; room=np.maximum(0,.97-np.abs(voice[i:j])); bg=np.clip(bg,-room,room); mixed=voice[i:j]+bg; peak=max(peak,float(np.max(abs(mixed)))); proc.stdin.write(mixed.astype('<f4').tobytes())
  proc.stdin.close(); assert proc.wait()==0; report[f'{typ}-{m}']={'duration':n/R,'peak':peak,'bytes':out.stat().st_size}; print(typ,m,report[f'{typ}-{m}'],flush=True)
 del voice,v,a,e,active,gain
Path('docs/V0691-AUDIO-AUDIT.json').write_text(json.dumps(report,indent=2))
