"""Original synthetic soundscapes; no third-party audio samples. Requires numpy, scipy, ffmpeg."""
import numpy as np, scipy.signal as sig, subprocess, pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'public'; sr=22050; dur=36; n=sr*dur; t=np.arange(n)/sr; rng=np.random.default_rng(420)
def noise(lo,hi):
    x=rng.normal(size=n); x=sig.sosfiltfilt(sig.butter(2,[lo,hi],btype='bandpass',fs=sr,output='sos'),x); return x/(np.std(x)+1e-8)
def save(name,x):
    # Fade 1 second at either edge for a gentle loop transition; avoid clipping.
    f=np.minimum(1,np.minimum(t,dur-t)); x=x*f; x=.55*x/(max(np.max(np.abs(x)),.5)); b=(x*32767).astype('<i2').tobytes(); subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','s16le','-ar',str(sr),'-ac','1','-i','pipe:0','-b:a','48k',str(p/('sound-'+name+'.mp3'))],input=b,check=True)
water=(noise(120,2300)*.075+noise(40,240)*.06)*(.35+.65*(.5-.5*np.cos(2*np.pi*t/9))**1.4); save('water',water)
fire=noise(80,1300)*.035+noise(55,180)*.035
for start in rng.uniform(.1,dur-.15,105):
    i=int(start*sr); k=min(int(.09*sr),n-i); z=np.arange(k)/sr; fire[i:i+k]+=rng.normal(size=k)*np.exp(-z*90)*rng.uniform(.025,.16)
save('fire',fire)
woods=noise(100,1800)*.045*(.7+.3*np.sin(2*np.pi*t/12))
for start in [3,3.4,12,20,20.4,30]:
    i=int(start*sr); k=int(.26*sr); z=np.arange(k)/sr; woods[i:i+k]+=.05*np.sin(2*np.pi*(1800*z+700*z*z))*np.sin(np.pi*z/.26)**2
save('woodland',woods)
# Aum-inspired instrumental drone, not a recording of a sacred chant or an asserted healing frequency.
amp=.5-.5*np.cos(2*np.pi*t/9); aum=sum((.12/(i**1.3))*np.sin(2*np.pi*110*i*t+0.02*np.sin(2*np.pi*.17*t)) for i in range(1,7))*amp; save('aum',aum)
bowl=np.zeros(n)
for start in [0.5,18]:
    i=int(start*sr); z=t[:n-i]; bowl[i:]+=sum(.11/(j+1)*np.sin(2*np.pi*f*z)*np.exp(-z/(4.8-j*.7)) for j,f in enumerate([196,442,742,1123]))*np.minimum(1,z/.08)
save('bowl',bowl)
