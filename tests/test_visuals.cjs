const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
function landscape(){
 const nodes=new Map(),storage=new Map(),seen=[];
 const $=id=>{if(!nodes.has(id))nodes.set(id,{value:'',checked:false,innerHTML:'',classList:{remove(){}},closest(){return this},insertAdjacentHTML(where,html){this.html=html}});return nodes.get(id)};
 const context=vm.createContext({$,copy:{pt:{},en:{},fr:{},it:{},es:{}},lang:'en',current:null,items:[{slug:'respiracao-suave',title:'Breathing'}],sessionVideo:{},esc:String,t(key){return context.copy[context.lang][key]||key},localStorage:{getItem:key=>storage.get(key),setItem:(k,v)=>storage.set(k,v)},document:{querySelectorAll(){return []}},setVideo(){seen.push({path:context.currentVideoPath(),enabled:$('video-toggle').checked})},openPlayer(session){context.current=session;$('video-toggle').checked=false},renderVideos(){},applyLang(){context.renderVideos()}});
 vm.runInContext(fs.readFileSync(require.resolve('../static/visuals.js'),'utf8'),context);
 return {$,context,seen,storage,run:code=>vm.runInContext(code,context)};
}
test('all meditations can opt into a local nature video without autoplay',()=>{
 const p=landscape();p.context.openPlayer({slug:'body-scan'});
 assert.equal(p.context.currentVideoPath(),'/videos/coast-relax.webm');
 assert.equal(p.$('video-toggle').checked,false);
 p.$('video-scene').value='forest';p.$('video-scene').onchange();
 assert.equal(p.context.currentVideoPath(),'/videos/forest-relax.webm');
 assert.equal(p.storage.get('serein-scene'),'forest');
 assert.equal(p.seen.at(-1).enabled,false);
});
test('session video and custom landscape remain separate choices',()=>{
 const p=landscape();p.context.openPlayer({video_path:'/videos/respirar.webm'});
 p.$('video-scene').value='session';assert.equal(p.context.currentVideoPath(),'/videos/respirar.webm');
 p.$('video-scene').value='night';p.$('video-toggle').checked=true;p.$('video-scene').onchange();
 assert.equal(p.seen.at(-1).path,'/videos/night-relax.webm');assert.equal(p.context.sessionVideo.poster,'/videos/night-relax.jpg');
});
test('landscape files exist and every interface locale has complete copy',()=>{
 const p=landscape();
 for(const scene of p.run('visualScenes'))for(const file of [scene.path,scene.poster])assert.ok(fs.statSync(require('node:path').join(__dirname,'../static',file)).size>1000);
 const keys=p.run('visualKeys');for(const locale of ['pt','en','fr','it','es'])for(const key of keys)assert.ok(p.context.copy[locale][key],locale+':'+key);
 assert.match(p.$('video-cards').html,/data-scene="coast"/);
});
