#!/usr/bin/env python3
"""One-time local audio production. No API calls during website playback.
Python 3.10/3.11 recommended for Kokoro dependencies. Requires ffmpeg, numpy,
soundfile; generation additionally requires kokoro, torch, espeak-ng and model weights.
Unpublished audition output by default; --publish explicitly copies reviewed tracks.
"""
import argparse, json, pathlib, shutil, subprocess, tempfile
import numpy as np
import soundfile as sf
ROOT=pathlib.Path(__file__).resolve().parents[1]
RATE=24000

def decode(path):
    b=subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-f','f32le','-ac','1','-ar',str(RATE),'-'])
    return np.frombuffer(b,dtype='<f4').copy()

def mp3(samples,path):
    path.parent.mkdir(parents=True,exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(RATE),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','48k',str(path)],input=np.asarray(samples,dtype='<f4').tobytes(),check=True)

def fade(x,ms=30):
    x=np.asarray(x,dtype=np.float32).copy(); n=min(len(x)//2,int(ms*RATE/1000))
    if n: x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n)
    peak=float(np.max(np.abs(x))) if len(x) else 0
    if not np.isfinite(peak) or peak<.001: raise ValueError('Missing or invalid speech audio')
    return x*min(1,.8/peak)

def groups():
    allc=json.loads((ROOT/'docs/narration-cues.json').read_text()); result={}
    for c in allc: result.setdefault(c['key'].rsplit('-',1)[0],[]).append(c)
    return result

def build(group, cues, source, out):
    seconds=int(group.split('-')[1])*60 if group.startswith('session-') else 60
    track=np.zeros(seconds*RATE,dtype=np.float32)
    for i,c in enumerate(cues):
        x=fade(source(c)); offset=round(c['offset']*RATE); end=round((cues[i+1]['offset'] if i+1<len(cues) else seconds)*RATE)
        if len(x)>end-offset: raise ValueError(f"{c['key']}: spoken cue exceeds available time; re-record or revise timing, never truncate speech")
        track[offset:offset+len(x)]=x
    mp3(track,out/f'{group}.mp3')
    bell=decode(ROOT/'public/chime.wav')
    mp3(np.concatenate([track,bell]),out/f'{group}-bell.mp3')
    print(f'{group}: {seconds}s plus optional closing bell')

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--group',default='guided');p.add_argument('--speed',type=float,default=1.0);p.add_argument('--clips',type=pathlib.Path,help='Use existing reviewed WAV/MP3 files named by cue key instead of generating');p.add_argument('--phrase-clips',type=pathlib.Path,help='Use reviewed external clips named cue-key-p01.wav, p02.wav etc; insert explicit pauses');p.add_argument('--output',type=pathlib.Path,default=ROOT/'audio-auditions');p.add_argument('--publish',action='store_true',help='Publish existing audition files only, after listening and checking rights; no generation');a=p.parse_args()
    g=groups(); chosen=list(g) if a.group=='all' else [a.group]
    if any(k not in g for k in chosen):p.error('Unknown group. Available: '+', '.join(g))
    if not .75<=a.speed<=1.15:p.error('Speed outside supported audition range')
    if a.publish:
        manifest_path=ROOT/'public/recordings.js'; text=manifest_path.read_text(); manifest=json.loads(text.split('window.SANCTUARY_RECORDINGS = ',1)[1].strip().rstrip(';'))
        for k in chosen:
            duration=int(k.split('-')[1])*60 if k.startswith('session-') else 60
            expected={'plain':(f'{k}.mp3',duration),'bell':(f'{k}-bell.mp3',duration+len(decode(ROOT/'public/chime.wav'))/RATE)}
            for name,seconds in expected.values():
                src=a.output/name
                actual=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1',str(src)]))
                if abs(actual-seconds)>.2 or src.stat().st_size>24*1024*1024:raise ValueError(f'{name}: duration or size invalid')
            dest=ROOT/'public/audio';dest.mkdir(exist_ok=True)
            for name,_ in expected.values():shutil.copy2(a.output/name,dest/name)
            manifest[k]={kind:'audio/'+name for kind,(name,_) in expected.items()}
        if 'guided' in manifest: manifest['preview']={'plain':manifest['guided']['plain']}
        manifest_path.write_text('// Reviewed bundled continuous recordings only.\nwindow.SANCTUARY_RECORDINGS = '+json.dumps(manifest,indent=2)+';\n')
        print('Published selected reviewed files. Update service worker cache revision before deploying.');return
    if a.clips and a.phrase_clips: p.error('Choose cue clips OR phrase clips')
    if a.phrase_clips:
        def source(c):
            parts=[]
            for i,phrase in enumerate(c['phrases'],1):
                stem=f"{c['key']}-p{i:02d}"
                path=next((a.phrase_clips/(stem+ext) for ext in ('.wav','.mp3') if (a.phrase_clips/(stem+ext)).is_file()),None)
                if path is None: raise FileNotFoundError(stem)
                if parts: parts.append(np.zeros(round(RATE*c.get('pause_seconds',1.5)),dtype=np.float32))
                parts.append(fade(decode(path)))
            return np.concatenate(parts)
    elif a.clips:
        def source(c):
            for ext in ('.wav','.mp3'):
                path=a.clips/(c['key']+ext)
                if path.is_file():return decode(path)
            raise FileNotFoundError(c['key'])
    else:
        from kokoro import KPipeline
        pipeline=KPipeline(lang_code='b',repo_id='hexgrad/Kokoro-82M')
        def source(c):
            phrases=c.get('phrases') or [c['text']]; chunks=[]
            for phrase in phrases:
                part=[np.asarray(audio,dtype=np.float32) for _,_,audio in pipeline(phrase,voice='bm_lewis',speed=a.speed) if audio is not None]
                if not part: raise ValueError('No audio for '+c['key'])
                if chunks: chunks.append(np.zeros(round(RATE*c.get('pause_seconds',1.5)),dtype=np.float32))
                chunks.append(fade(np.concatenate(part)))
            return np.concatenate(chunks)
    for k in chosen:build(k,g[k],source,a.output)
    print('Audition output only. Listen and review redistribution rights before --publish.')
if __name__=='__main__':main()
