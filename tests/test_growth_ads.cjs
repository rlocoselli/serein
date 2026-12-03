const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');

async function page(enabled){
 const scripts=[],timers=[],adChildren=[];let consentListener,reloads=0;
 const config={adsEnabled:enabled,publisher:'ca-pub-1111111111111111',slot:'1234567890',cmpUrl:'https://fundingchoicesmessages.google.com/i/pub-1111111111111111',locale:'fr',text:{}};
 const ad={hidden:true},container={append:node=>adChildren.push(node)};
 const document={querySelectorAll:()=>[],getElementById:id=>id==='serein-growth-config'?{textContent:JSON.stringify(config)}:id==='serein-ad'?container:null,
  querySelector:selector=>selector==='.web-ad'?ad:null,
  createElement:tag=>({tag,dataset:{},style:{}}),head:{append:node=>scripts.push(node)}};
 const context=vm.createContext({document,URL,URLSearchParams,navigator:{},location:{origin:'https://serein.example',reload:()=>reloads++},
  fetch:()=>{throw Error('No analytics fetch on page initialization')},
  setInterval:callback=>{timers.push(callback);return 1},clearInterval(){}});
 context.window=context;
 context.__tcfapi=(command,version,listener)=>{assert.equal(command,'addEventListener');assert.equal(version,2);consentListener=listener};
 await vm.runInContext(fs.readFileSync(path.join(__dirname,'../static/growth.js'),'utf8'),context);
 return {scripts,adChildren,ad,context,listen:()=>timers[0](),consent:tc=>consentListener(tc,true),reloads:()=>reloads};
}
test('no publisher configuration loads no CMP or advertising script',async()=>{const p=await page(false);assert.equal(p.scripts.length,0)});
test('TCF denial or an incomplete signal never loads AdSense',async()=>{
 const p=await page(true);assert.equal(p.scripts.length,1);p.listen();
 p.consent({eventStatus:'tcloaded',gdprApplies:true,purpose:{consents:{1:false}},vendor:{consents:{755:true}}});
 p.consent({eventStatus:'tcloaded',purpose:{consents:{1:true}},vendor:{consents:{755:true}}});
 assert.equal(p.scripts.length,1);assert.equal(p.ad.hidden,true);
});
test('valid consent creates one non-personalized ad and revocation reloads safely',async()=>{
 const p=await page(true);p.listen();const allowed={eventStatus:'useractioncomplete',gdprApplies:true,purpose:{consents:{1:true}},vendor:{consents:{755:true}}};
 p.consent(allowed);p.consent(allowed);assert.equal(p.scripts.length,2);assert.equal(p.adChildren.length,1);
 p.scripts[1].onload();assert.equal(p.context.adsbygoogle.requestNonPersonalizedAds,1);
 p.consent({...allowed,purpose:{consents:{1:false}}});assert.equal(p.reloads(),1);
});
