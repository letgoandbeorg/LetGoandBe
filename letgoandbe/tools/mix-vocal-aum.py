#!/usr/bin/env python3
"""One-time stereo arrangement of CarlosCarty's CC BY 4.0 AUM vocal.
Supply the licensed original WAV. No network or AI calls. Requires ffmpeg and numpy.
"""
import pathlib, subprocess, sys, numpy as np
ROOT=pathlib.Path(__file__).resolve().parents[1]; P=ROOT/'public'; R=44100
source=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else P/'sound-aum.mp3'
def decode(path,filters='anull',channels=1):
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-af',filters,'-ar',str(R),'-ac',str(channels),'-f','f32le','-']),dtype='<f4').copy().reshape(-1,channels)
def encode(x,path,bitrate='96k'):
 path.parent.mkdir(parents=True,exist_ok=True);subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','2','-i','-','-c:a','libmp3lame','-b:a',bitrate,str(path)],input=x.astype('<f4').tobytes(),check=True)
def make(deep=False):
 # Keep the original vowel-to-hum contour, including its decay, time-compressed to fit.
 y=np.zeros((15*R,2)); end=10*R
 def layer(semitones,delay,gain,pan):
  factor=2**(semitones/12); x=decode(source,f'aresample={R},asetrate={round(R*factor)},aresample={R},atempo={1.85/factor:.8f},highpass=f=32')[:,0]
  d=round(delay*R); x=x[:end-d].copy(); n=min(round(.3*R),len(x)//2); x[:n]*=np.linspace(0,1,n); n=min(round(.8*R),len(x)//2);x[-n:]*=np.linspace(1,0,n)
  y[d:d+len(x),0]+=x*gain*np.sqrt((1-pan)/2);y[d:d+len(x),1]+=x*gain*np.sqrt((1+pan)/2)
 layer(0,0,1,0)
 for params in [(-.20,.13,.29,-.8),(.17,.23,.27,.8),(-12,.27,.24 if deep else .14,-.45),(-12,.36,.17 if deep else .09,.45),(12,.19,.045,-.2)]:layer(*params)
 dry=y.copy()
 for delay,gain in [(.071,.13),(.109,.11),(.171,.09),(.239,.07),(.397,.055),(.65,.04),(.93,.025)]:
  d=round(delay*R); y[d:end]+=dry[:end-d,::-1]*gain
 t=np.arange(end)/R; envelope=np.sin(np.pi*t/10)**1.5; drone=(np.sin(2*np.pi*58.2705*t)+.20*np.sin(2*np.pi*116.541*t))*envelope*(.034 if deep else .018);y[:end]+=drone[:,None]
 y[:int(.18*R)]*=np.linspace(0,1,int(.18*R))[:,None];y[end-int(.9*R):end]*=np.linspace(1,0,int(.9*R))[:,None];y[end:]=0
 y*=.78/max(np.max(np.abs(y)),.001);return y
base=make();encode(np.tile(base,(10,1)),out);encode(base,out.parent/'aum-circle-audition.mp3');encode(make(True),out.parent/'aum-deep-audition.mp3')
# Embedded closing bell is independent of JavaScript when playback continues on lock.
bell=decode(P/'chime.wav',channels=2);bell*=.75/max(np.max(np.abs(bell)),.001)
for n in (1,3,5,10,15,30):
 path=P/'audio'/f'sound-aum-{n}-bell.mp3'
 proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','48k',str(path)],stdin=subprocess.PIPE)
 chunk=(base*.72).astype('<f4').tobytes()
 for _ in range(n*4): proc.stdin.write(chunk)
 proc.stdin.write(bell.astype('<f4').tobytes());proc.stdin.close()
 if proc.wait(): raise RuntimeError('Encoding failed: '+str(path))
print('Created 15-second auditions, 150-second ambient file and six continuous preset bell tracks.')
