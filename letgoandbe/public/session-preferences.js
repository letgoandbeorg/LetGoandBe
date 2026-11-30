(function(){'use strict';
const $=id=>document.getElementById(id), fields=['med-kind','med-duration','med-custom','environment','rhythm','direction','soundscape','sound-volume','narration-volume','med-voice','med-bell'], key='lgb-session-v1';
function read(){try{return JSON.parse(localStorage.getItem(key)||'null')}catch{return null}}
function set(id,val){const e=$(id);if(e.type==='checkbox'){if(typeof val==='boolean')e.checked=val;}else if(e.tagName==='SELECT'){if(Array.from(e.options).some(o=>o.value===val))e.value=val;}else if(Number.isFinite(Number(val))&&val!==null){e.value=Math.max(Number(e.min),Math.min(Number(e.max),Number(val)));}e.dispatchEvent(new Event('change'));}
const saved=read();if(saved&&typeof saved==='object'){for(const id of fields)if(Object.hasOwn(saved,id))set(id,saved[id]);$('session-pref-status').textContent='Your saved setup is ready. Nothing was sent to a server.';}
$('save-session').onclick=()=>{try{const values=Object.fromEntries(fields.map(id=>[id,$(id).type==='checkbox'?$(id).checked:$(id).value]));localStorage.setItem(key,JSON.stringify(values));$('session-pref-status').textContent='Setup saved on this browser.';}catch{$('session-pref-status').textContent='Browser storage unavailable.';}};
$('forget-session').onclick=()=>{try{localStorage.removeItem(key);$('session-pref-status').textContent='Saved setup removed. Current selections are unchanged.';}catch{$('session-pref-status').textContent='Browser storage unavailable.';}};
function focus(on){document.body.classList.toggle('session-focus',on);$('focus-session').setAttribute('aria-pressed',String(on));$('focus-session').textContent=on?'Exit immersive view':'Immersive view';if(on)$('meditate').scrollIntoView({block:'start'});}
$('focus-session').onclick=()=>focus(!document.body.classList.contains('session-focus'));
$('hide-clock').onclick=()=>{const on=$('meditate').classList.toggle('clock-hidden');$('hide-clock').setAttribute('aria-pressed',String(on));$('hide-clock').textContent=on?'Show clock':'Hide clock';};
window.addEventListener('hashchange',()=>{if(location.hash!=='#meditate')focus(false)});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&document.body.classList.contains('session-focus'))focus(false)});
})();
