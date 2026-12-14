/* Optional original landscapes; core sessions and their narration stay independent. */
const visualScenes=[
 {key:'coast',title:'sceneCoast',path:'/videos/coast-relax.webm',poster:'/videos/coast-relax.jpg'},
 {key:'forest',title:'sceneForest',path:'/videos/forest-relax.webm',poster:'/videos/forest-relax.jpg'},
 {key:'night',title:'sceneNight',path:'/videos/night-relax.webm',poster:'/videos/night-relax.jpg'}
];
const visualKeys=['sceneChoose','sceneSession','sceneCoast','sceneForest','sceneNight','sceneNote','sceneCard','wind','waterfall','videosTitle','videosNote'];
const visualCopy={
 pt:['Paisagem visual','Vídeo da meditação','Mar tranquilo','Bosque ao vento','Lago ao anoitecer','Animações artísticas sem áudio. Combine com os sons de natureza e ajuste o volume separadamente.','Paisagem para acompanhar sua prática','Vento suave','Cascata distante','Paisagens e pausas visuais','Escolha uma paisagem, uma voz e seu som de natureza.'],
 en:['Visual landscape','Meditation video','Quiet coast','Forest breeze','Lake at dusk','Silent artistic animations. Combine with nature sounds and adjust the volume separately.','A landscape for your practice','Gentle wind','Distant waterfall','Landscapes and visual pauses','Choose a landscape, a voice and your nature sound.'],
 fr:['Paysage visuel','Vidéo de la méditation','Mer tranquille','Brise en forêt','Lac au crépuscule','Animations artistiques silencieuses. Associez des sons de nature et réglez leur volume séparément.','Un paysage pour votre pratique','Vent doux','Cascade lointaine','Paysages et pauses visuelles','Choisissez un paysage, une voix et un son de nature.'],
 it:['Paesaggio visivo','Video della meditazione','Costa tranquilla','Brezza nel bosco','Lago al crepuscolo','Animazioni artistiche senza audio. Abbina suoni della natura e regola il volume separatamente.','Un paesaggio per la tua pratica','Vento leggero','Cascata lontana','Paesaggi e pause visive','Scegli un paesaggio, una voce e un suono della natura.'],
 es:['Paisaje visual','Vídeo de la meditación','Mar tranquilo','Brisa en el bosque','Lago al anochecer','Animaciones artísticas sin audio. Combínalas con sonidos de naturaleza y ajusta el volumen por separado.','Un paisaje para tu práctica','Viento suave','Cascada lejana','Paisajes y pausas visuales','Elige un paisaje, una voz y un sonido de naturaleza.']
};
for(const [locale,values] of Object.entries(visualCopy))visualKeys.forEach((key,i)=>copy[locale][key]=values[i]);
function chosenScene(){return visualScenes.find(scene=>scene.key===$('video-scene').value)}
currentVideoPath=function(){return chosenScene()?.path||current?.video_path};
function sceneOptions(){
 const old=$('video-scene').value;
 $('video-scene').innerHTML=(current?.video_path?`<option value="session">${esc(t('sceneSession'))}</option>`:'')+visualScenes.map(scene=>`<option value="${scene.key}">${esc(t(scene.title))}</option>`).join('');
 const saved=old||localStorage.getItem('serein-scene')||'session';
 $('video-scene').value=(saved==='session'&&current?.video_path)||visualScenes.some(scene=>scene.key===saved)?saved:'coast';
}
const beforeLandscapeVideo=setVideo;
setVideo=function(){sessionVideo.poster=chosenScene()?.poster||'';beforeLandscapeVideo()};
const beforeLandscapeOpen=openPlayer;
openPlayer=function(session){beforeLandscapeOpen(session);if(!session)return;sceneOptions();$('video-toggle').closest('label').classList.remove('hidden');setVideo()};
$('video-toggle').onchange=()=>setVideo();
$('video-scene').onchange=()=>{localStorage.setItem('serein-scene',$('video-scene').value);setVideo()};
const beforeLandscapeRender=renderVideos;
renderVideos=function(){
 beforeLandscapeRender();
 const cards=visualScenes.map(scene=>`<button class="video-card nature-video" data-scene="${scene.key}"><img class="scene-preview" src="${scene.poster}" alt="" loading="lazy" width="960" height="540"><span class="video-copy"><b>${esc(t(scene.title))}</b><small>${esc(t('sceneCard'))}</small></span><span class="video-play" aria-hidden="true">▶</span></button>`).join('');
 $('video-cards').insertAdjacentHTML('afterbegin',cards);
 document.querySelectorAll('[data-scene]').forEach(button=>button.onclick=()=>{
  const session=items.find(item=>item.slug==='respiracao-suave')||items[0];if(!session)return;
  openPlayer(session);$('video-scene').value=button.dataset.scene;$('video-toggle').checked=true;setVideo();
 });
 sceneOptions();
};
applyLang();
