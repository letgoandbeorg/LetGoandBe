#!/usr/bin/env python3
"""Local audition mix; supply a legitimately acquired, licensed vocal source.
No third-party sound included. Produces a 15s stereo loop, not a real congregation.
Requires numpy, ffmpeg. Choose an appropriate 7–9s vocal section by listening first.
"""
import argparse, subprocess, pathlib
import numpy as np
RATE=44100
p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=pathlib.Path);p.add_argument('--start',type=float,default=0);p.add_argument('--length',type=float,default=8.5);p.add_argument('--output',type=pathlib.Path,default=pathlib.Path('aum-audition.mp3'));a=p.parse_args()
if not 5<=a.length<=9:p.error('Choose 5–9 seconds of vocal sound, leaving space for the reverb tail')
def read(filter='anull'):
    return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(a.start),'-i',str(a.source),'-t',str(a.length),'-af','aresample=44100,'+filter,'-ac','1','-ar',str(RATE),'-f','f32le','-']),dtype='<f4').copy()
x=read();
if len(x)<RATE*4 or np.max(np.abs(x))<.001:raise ValueError('Source section is too short or silent')
N=RATE*15; voice_end=RATE*10; y=np.zeros((N,2)); rng=np.random.default_rng(34)
def layer(x,delay,gain,pan):
    d=int(delay*RATE);v=x[:max(0,voice_end-d)].copy();n=min(len(v)//2,int(.35*RATE));v[:n]*=np.linspace(0,1,n);v[-n:]*=np.linspace(1,0,n);y[d:d+len(v),0]+=v*gain*np.sqrt((1-pan)/2);y[d:d+len(v),1]+=v*gain*np.sqrt((1+pan)/2)
layer(x,0,.9,0)
for semitones,delay,gain,pan in [(-12,.16,.20,-.38),(-.23,.10,.30,-.85),(.24,.23,.30,.8),(12,.34,.09,.45)]:
    factor=2**(semitones/12); shifted=read(f'asetrate={int(RATE*factor)},aresample={RATE},atempo={1/factor:.7f}')
    layer(shifted,delay,gain,pan)
t=np.arange(voice_end)/RATE;env=np.sin(np.pi*t/10)**1.3;drone=(np.sin(2*np.pi*55*t)+.24*np.sin(2*np.pi*110*t))*env*.035;y[:voice_end]+=drone[:,None]
dry=y.copy()
for delay,gain in [(.093,.16),(.157,.12),(.271,.10),(.43,.08),(.69,.055),(1.01,.035)]:
    d=int(delay*RATE);y[d:voice_end]+=dry[:voice_end-d,::-1]*gain
n=int(.6*RATE);y[voice_end-n:voice_end]*=np.linspace(1,0,n)[:,None];y[voice_end:]=0
peak=np.max(np.abs(y));y*=.78/max(peak,.001)
a.output.parent.mkdir(parents=True,exist_ok=True);subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(RATE),'-ac','2','-i','-','-b:a','128k',str(a.output)],input=y.astype('<f4').tobytes(),check=True)
print('15-second audition written; first ten seconds vocal layers, five seconds silence. Review source rights, listening and attribution before publishing.')
