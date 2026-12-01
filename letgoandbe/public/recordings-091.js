// Uploaded Lewis masters and offline mixed presets.
window.SANCTUARY_RECORDINGS={"guided":{"bell":"audio/lewis/guided-bell.mp3"},"overwhelmed":{"bell":"audio/lewis/overwhelmed-bell.mp3"},"overthinking":{"bell":"audio/lewis/overthinking-bell.mp3"},"anxious":{"bell":"audio/lewis/anxious-bell.mp3"},"lonely":{"bell":"audio/lewis/lonely-bell.mp3"},"grief":{"bell":"audio/lewis/grief-bell.mp3"},"powerless":{"bell":"audio/lewis/powerless-bell.mp3"},"tired":{"bell":"audio/lewis/tired-bell.mp3"},"peace":{"bell":"audio/lewis/peace-bell.mp3"},"session-1":{"bell":"audio/lewis/session-1-bell.mp3"},"session-3":{"bell":"audio/lewis/session-3-bell.mp3"},"session-5":{"bell":"audio/lewis/session-5-bell.mp3"},"session-10":{"bell":"audio/lewis/session-10-bell.mp3"},"session-15":{"bell":"audio/lewis/session-15-bell.mp3"},"session-30":{"bell":"audio/lewis/session-30-bell.mp3"},"preview":{"plain":"audio/lewis/preview.mp3"}};
window.SANCTUARY_PRESETS=[1,3,5,10,15,30];
window.SANCTUARY_SOUNDS=["water","fire","woodland","aum","bowl"];
window.sanctuaryAudioPath=({kind,minutes,sound="",id})=>{if(kind==="minute")return window.SANCTUARY_RECORDINGS[id]?.bell||null;if(!window.SANCTUARY_PRESETS.includes(minutes))return null;const valid=window.SANCTUARY_SOUNDS.includes(sound);if(kind==="guided"&&sound==="aum")return `audio/field-091/guided-${minutes}-bell.mp3`;if(kind==="guided"&&sound==="woodland")return `audio/woodland-091/guided-${minutes}-bell.mp3`;if(kind==="guided")return valid?`audio/guided-${sound}-${minutes}-bell.mp3`:window.SANCTUARY_RECORDINGS[`session-${minutes}`]?.bell||null;if(kind==="sound"&&sound==="aum")return null; // assembled continuously from the versioned field assets
if(kind==="sound"&&valid)return `audio/sound-${sound}-${minutes}-bell.mp3`;if(kind==="silent"||kind==="sound")return `audio/quiet-${minutes}-bell.mp3`;return null;};

// Sound-only sessions and non-preset quiet timers use one frame-aligned MP3.
// AUM uses a 34.08-second loop with phase-matched final tails; no minute reset.
(function(){
 const ready=new Map(),pending=new Map(),B=192,L=1420,T=100,END=240;
 const keyFor=(kind,sound)=>kind==='sound'&&window.SANCTUARY_SOUNDS.includes(sound)?sound:'quiet';
 const load=async(path,size)=>{const r=await fetch(path+'?rev=091');if(!r.ok)throw Error('Audio download failed');const b=await r.arrayBuffer();if(b.byteLength!==size)throw Error('Incomplete custom audio');return new Blob([b]);};
 window.customSessionAudio={
  keyFor,
  prepare(kind,sound){const key=keyFor(kind,sound);if(ready.has(key))return Promise.resolve();if(pending.has(key))return pending.get(key);
   const p=(key==='aum'?Promise.all([load('audio/field-069/loop.mp3',L*B),load('audio/field-069/tails.mp3',71*END*B)]):Promise.all([load(key==='woodland'?'audio/woodland-091/minute.mp3':`audio/custom/${key}-minute.mp3`,480000),load(key==='woodland'?'audio/woodland-091/final.mp3':`audio/custom/${key}-final.mp3`,506880)])).then(([minute,final])=>ready.set(key,{minute,final})).finally(()=>pending.delete(key));pending.set(key,p);return p;
  },
  make(kind,sound,minutes){if(!Number.isInteger(minutes)||minutes<1||minutes>180)return null;const key=keyFor(kind,sound),b=ready.get(key);if(!b)return null;
   let parts;if(key==='aum'){const frames=minutes*2500-T,whole=Math.floor(frames/L),remain=frames%L,phase=minutes%71;parts=[...Array(whole).fill(b.minute),b.minute.slice(0,remain*B),b.final.slice(phase*END*B,(phase+1)*END*B)];}else parts=[...Array(minutes-1).fill(b.minute),b.final];
   return URL.createObjectURL(new Blob(parts,{type:'audio/mpeg'}));
  }
 };
})();
