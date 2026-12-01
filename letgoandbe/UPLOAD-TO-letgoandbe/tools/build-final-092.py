from pathlib import Path
import subprocess as sp,numpy as np, scipy.ndimage as nd, json
P=Path('public'); D=P/'audio/field-092'; W=P/'audio/woodland-092'; D.mkdir(exist_ok=True); W.mkdir(exist_ok=True)
R=48000; F=1152; B=192
def dec(p):return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-ar',str(R),'-ac','2','-f','f32le','-']),dtype='<f4').reshape(-1,2).copy()
def enc(x,p=None,raw=False):
 cmd=['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','64k']
 cmd+=['-reservoir','0','-write_xing','0','-id3v2_version','0','-f','mp3','-'] if raw else [str(p)]
 return sp.run(cmd,input=np.asarray(x,dtype='<f4').tobytes(),stdout=sp.PIPE,check=True).stdout
x=dec(P/'audio/field-069/loop.mp3'); N=len(x); print('AUM loop',N,flush=True)
rng=np.random.default_rng(692); M=60*R; t=np.arange(M)/R; freq=np.fft.rfftfreq(M,1/R)
def noise(lo,hi):
 z=rng.standard_normal(M).astype(np.float32); s=np.fft.rfft(z); weight=(freq/np.maximum(freq+lo,1))**2/(1+(freq/hi)**4)**.5; y=np.fft.irfft(s*weight,n=M).astype(np.float32); return y/(np.std(y)+1e-8)
air=noise(1800,3900); side=noise(2400,4800)
wood=np.stack([.0035*air+.0018*side,.0035*air-.0018*side],axis=1).astype(np.float32)
for at,sec,pan,amp in [(3.2,1.1,.2,.013),(8.4,.7,.8,.010),(16.7,1.8,.65,.012),(22.9,.8,.2,.009),(30.6,1.3,.75,.013),(39.2,.9,.4,.010),(47.6,1.5,.15,.012),(55.4,1.1,.8,.010)]:
 n=int(sec*R); q=np.arange(n)/R; leaf=rng.standard_normal(n); ff=np.fft.rfftfreq(n,1/R); leaf=np.fft.irfft(np.fft.rfft(leaf)*(ff/(ff+2200))**4/(1+(ff/6500)**8)**.5,n=n); leaf=leaf/np.std(leaf)*np.sin(np.pi*q/sec)**2*(.65+.35*np.sin(2*np.pi*13*q)**2); i=int(at*R);wood[i:i+n]+=amp*leaf[:,None]*np.array([np.sqrt(1-pan),np.sqrt(pan)])
for at,f0,pan in [(5.8,2450,.25),(14.2,3300,.76),(26.8,2150,.35),(35.2,2850,.7),(44.2,2550,.2),(51.4,3200,.7)]:
 for k in range(2 if at!=26.8 else 3):
  l=int(R*(.12+.04*k));q=np.arange(l)/R; f=f0+180*k; phase=2*np.pi*(f*q+450*q*q-1600*q*q*q)+.38*np.sin(2*np.pi*23*q); bird=.044*(np.sin(phase)+.15*np.sin(2*phase))*np.sin(np.pi*np.arange(l)/l)**2;i=int((at+.22*k)*R);wood[i:i+l]+=bird[:,None]*np.array([np.sqrt(1-pan),np.sqrt(pan)])
raw=enc(np.tile(wood,(3,1)),raw=True); (W/'minute.mp3').write_bytes(raw[2500*B:5000*B]); w=dec(W/'minute.mp3'); assert len(w)==M
bell=dec(P/'chime.wav'); final=np.zeros((2640*F,2),np.float32);final[:M]=w; final[M-R*2:M]*=np.linspace(1,0,R*2)[:,None]; final[M:M+min(len(bell),140*F)]=bell[:140*F]; prefix=w[-2*F:]; raw=enc(np.concatenate((prefix,final,np.zeros((2*F,2),np.float32))),raw=True); (W/'final.mp3').write_bytes(raw[2*B:2642*B]); enc(w,P/'sound-woodland-092.mp3')
report={}
for m in [1,3,5,10,15,30]:
 voice=dec(P/f'audio/lewis/session-{m}-bell.mp3'); n=len(voice); end=m*60*R; step=960; v=voice[:end,0]; a=np.pad(v,(0,(-len(v))%step)).reshape(-1,step); e=np.sqrt(np.mean(a*a,axis=1)); active=nd.maximum_filter1d(e,size=45)>0.0045
 for typ,bed,outdir,low,high in [('aum',x,D,.46,.46),('woodland',w,W,.90,.90)]:
  gain=np.full(len(active),high,dtype=np.float32); scale=min(1,.94/(float(np.max(abs(voice[:end])))+high*float(np.max(abs(bed))))); out=outdir/f'guided-{m}-bell.mp3'; proc=sp.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','64k',str(out)],stdin=sp.PIPE); peak=0
  for i in range(0,n,R*10):
   j=min(n,i+R*10); ids=np.arange(i,j); g=np.interp(ids,np.arange(len(gain))*step,gain).astype(np.float32); g*=np.clip((end-ids)/(2.4*R),0,1); g*=np.clip(ids/(.4*R),0,1); bg=bed[ids%len(bed)]*g[:,None]; mixed=(voice[i:j]+bg)*scale; peak=max(peak,float(np.max(abs(mixed)))); proc.stdin.write(mixed.astype('<f4').tobytes())
  proc.stdin.close(); assert proc.wait()==0; report[f'{typ}-{m}']={'duration':n/R,'peak':peak,'constant_bed_gain':high,'fixed_master_gain':scale,'bytes':out.stat().st_size}; print(typ,m,report[f'{typ}-{m}'],flush=True)
 del voice,v,a,e,active,gain
Path('docs/V0692-AUDIO-AUDIT.json').write_text(json.dumps(report,indent=2))
