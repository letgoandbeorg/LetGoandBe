#!/usr/bin/env python3
"""Make longer, crossfaded versions of the approved original soundscapes.
Run once against the original 36-second v0.5 assets (not already processed files).
No third-party audio; requires ffmpeg and numpy. Produces short continuous bell pilots.
"""
import pathlib, subprocess, numpy as np
ROOT=pathlib.Path(__file__).resolve().parents[1]; P=ROOT/'public'; RATE=22050

def decode(path):
    return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-ac','1','-ar',str(RATE),'-f','f32le','-']),dtype='<f4').copy()
def encode(x,path,rate='48k'):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(RATE),'-ac','1','-i','-','-b:a',rate,str(path)],input=np.asarray(x,dtype='<f4').tobytes(),check=True)
def circular(x,seconds=1.5):
    n=round(seconds*RATE); a=np.linspace(0,1,n,endpoint=False)
    # equal-power blend for largely uncorrelated ambient noise; no silent gap
    blend=x[-n:]*np.cos(a*np.pi/2)+x[:n]*np.sin(a*np.pi/2)
    y=np.concatenate((blend,x[n:-n])); return y.astype(np.float32)

def main():
    bell=decode(P/'chime.wav'); bell=bell*.85/max(np.max(np.abs(bell)),.001)
    out=P/'audio';out.mkdir(exist_ok=True)
    for name in ('water','fire','woodland','aum','bowl'):
        path=P/f'sound-{name}.mp3'; x=decode(path)
        if not 35*RATE<len(x)<37*RATE:raise ValueError('Expected original 36-second asset: '+name)
        if name in ('water','fire','woodland'):
            y=circular(x[RATE: -RATE]); y*=min(1,.90/max(np.max(np.abs(y)),.001))
        else:
            # Intentional rests in the AUM drone/bowl are part of the sound, not a gap to fill.
            y=x
        encode(np.tile(y,4),path)
        for minutes in (1,3,5):
            count=minutes*60*RATE; body=np.tile(y,int(np.ceil(count/len(y))))[:count].copy()
            # Lower the ambience under the closing bell; the bell is in the same file.
            body*=.65; n=2*RATE; body[:RATE]*=np.linspace(0,1,RATE);body[-n:]*=np.linspace(1,0,n)
            encode(np.concatenate([body,bell]),out/f'sound-{name}-{minutes}-bell.mp3','32k')
        print(name, 'loop seconds',round(4*len(y)/RATE,2))
    encode(np.concatenate([np.zeros(60*RATE),bell]),out/'quiet-1-bell.mp3','24k')
if __name__=='__main__':main()
