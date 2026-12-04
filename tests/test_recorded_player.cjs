const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');

function player(session,{native=false,mobile=false}={}){
 const elements=new Map(),calls={audio:[],speech:[],focus:[],held:false};
 const element=id=>{if(!elements.has(id))elements.set(id,{value:'',checked:true,textContent:'',innerHTML:'',classList:{toggle(){},add(){},remove(){}},closest(){return {classList:{toggle(){},add(){},remove(){}}}},onchange(){}});return elements.get(id)};
 const audio={src:'',paused:true,currentTime:0,duration:20,volume:1,getAttribute(){return this.src},pause(){this.paused=true;this.onpause?.()},play(){this.paused=false;if(calls.held)context.sereinPause?.();calls.audio.push({path:this.src,offset:this.currentTime});this.onplay?.();return Promise.resolve()}};
 const voice={voiceURI:'local',name:'Local voice',lang:'en-US',localService:true};
 const context=vm.createContext({current:session,activeStep:0,elapsed:0,playing:true,lang:'en',nativeApp:native,music:[],soundKey:'ocean',previewKey:null,narration:audio,bg:{src:'',paused:true,volume:0,pause(){this.paused=true},play(){this.paused=false;if(calls.held)context.sereinPause?.();return Promise.resolve()}},$:element,copy:{pt:{},en:{},fr:{},it:{},es:{}},esc:String,t(key){return context.copy.en[key]||key},localStorage:{getItem(){return null},setItem(){}},document:{documentElement:{classList:{add(){}}},querySelectorAll(){return []},addEventListener(){}},IntersectionObserver:class{observe(){}},navigator:{},speechSynthesis:{getVoices(){return [voice]},cancel(){},addEventListener(){},speak(speech){calls.speech.push(speech.text)}},SpeechSynthesisUtterance:class{constructor(text){this.text=text}},setTimeout(){return 1},clearTimeout(){},setInterval(){return 1},clearInterval(){},requestAnimationFrame(){return 1},cancelAnimationFrame(){},performance:{now(){return 0}},applyLang(){},render(){},speak(){},play(){context.playing=true;context.setVoice();context.setMusic()},resetAudio(){context.playing=false;audio.pause()},renderSounds(){},openPlayer(){},previewSound(){},selectedSound(){},setMusic(){}});
 context.window=context;
 if(native)context.SereinNative={
  requestAudioFocus(){calls.focus.push('request');calls.held=true;return true},
  releaseAudioFocus(){calls.focus.push('release');calls.held=false},
  stopSpeech(){},cancelVibration(){},configureVoice(){return true},
  getVoices(){return JSON.stringify([{id:'native',name:'Native',lang:'en-US'}])},
  speakWithId(text){calls.speech.push(text);return true}
 };
 if(mobile){delete context.nativeApp;vm.runInContext(fs.readFileSync(path.join(__dirname,'../static/mobile.js'),'utf8'),context,{filename:'mobile.js'})}

 for(const file of ['audio-core.js','natural-voice.js','sound-studio.js'])vm.runInContext(fs.readFileSync(path.join(__dirname,'../static',file),'utf8'),context,{filename:file});
 return {calls,audio,context,element,run:code=>vm.runInContext(code,context)};
}

test('missing recordings never fall back to browser speech',()=>{const p=player({script:'Breathe.',protocol:{steps:[{text:'Breathe.',seconds:30}]}});p.run('setVoice(); speak("Breathe.")');assert.equal(p.calls.speech.length,0);assert.equal(p.calls.audio.length,0);assert.equal(p.element('tts-preview').disabled,true)});
test('natural step narration seeks within the step and stops on pause',()=>{const p=player({protocol:{steps:[{text:'One.',seconds:30,audio_path:'/one.mp3'},{text:'Two.',seconds:30,audio_path:'/two.mp3'}]}});p.run('setVoice();activeStep=1;elapsed=35;speak("Two.")');p.audio.onloadedmetadata();assert.equal(p.audio.src,'/two.mp3');assert.equal(p.audio.currentTime,5);const late=p.audio.onloadedmetadata;p.run('resetAudio()');late();assert.equal(p.audio.paused,true);assert.equal(p.calls.speech.length,0);assert.equal(p.calls.audio.length,2)});
test('a full uploaded recording suppresses device speech at step changes',()=>{const p=player({audio_path:'/full.mp3',protocol:{steps:[{text:'One.',seconds:30}]}});p.run('setVoice();speak("One.")');assert.equal(p.calls.audio.length,1);assert.equal(p.calls.speech.length,0)});
test('recording previews and volume changes cannot invoke device TTS',()=>{const p=player({audio_path:'/full.mp3'});p.context.playing=false;p.element('tts-preview').onclick();p.run('changeVoice()');assert.equal(p.calls.audio.length,2);assert.equal(p.calls.speech.length,0)});
test('device speech requires explicitly choosing the device source',()=>{const p=player({script:'Breathe.'});p.element('voice-source').onchange({target:{value:'device'}});assert.deepEqual(p.calls.speech,['Breathe.'])});

// Model Android's competing native/WebView focus owners: starting HTML media
// while a separate native request is held delivers the old loss callback.
test('Android recorded playback keeps running when the WebView takes audio focus',()=>{
 const p=player({audio_path:'/full.mp3'},{native:true,mobile:true});
 p.context.playing=false;p.run('play()');
 assert.equal(p.context.playing,true);assert.equal(p.audio.paused,false);
 assert.equal(p.calls.focus.includes('request'),false);
});
test('Android sound previews let WebView own focus instead of pausing themselves',async()=>{
 const p=player({audio_path:'/full.mp3'},{native:true,mobile:true});
 p.context.playing=false;p.context.music=[{key:'ocean',audio_path:'/ocean.mp3'}];
 await p.run('previewSound("ocean")');
 assert.equal(p.context.bg.paused,false);assert.equal(p.run('previewKey'),'ocean');
 assert.equal(p.calls.focus.includes('request'),false);
});
test('standalone native TTS requests focus and releases it before HTML sound starts',async()=>{
 const p=player({script:'Breathe.'},{native:true});
 p.element('voice-source').onchange({target:{value:'device'}});
 assert.equal(p.calls.held,true);assert.deepEqual(p.calls.speech,['Breathe.']);
 await p.run('startBackground({audio_path:"/ocean.mp3"})');
 assert.equal(p.calls.held,false);assert.equal(p.context.bg.paused,false);
});
test('native TTS mixed with an existing soundscape does not compete for focus',()=>{
 const p=player({script:'Breathe.'},{native:true});p.context.bg.paused=false;
 p.element('voice-source').onchange({target:{value:'device'}});
 assert.deepEqual(p.calls.speech,['Breathe.']);assert.equal(p.calls.focus.includes('request'),false);
});

test('a delayed recorded-audio pause does not release the current native voice focus',()=>{
 const p=player({script:'Breathe.'},{native:true});
 p.element('voice-source').onchange({target:{value:'device'}});
 p.audio.onpause();p.audio.ended=true;p.audio.onended();
 assert.equal(p.calls.held,true);assert.equal(p.run('voiceActive'),true);
});
