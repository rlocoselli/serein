/* Promotional artwork, not Android screenshots. Reuses the real vector identity. */
const fs=require('node:fs'),path=require('node:path');
const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas');
const root=path.resolve(__dirname,'..');
GlobalFonts.registerFromPath(path.join(root,'static/fonts/DejaVuSans.ttf'),'Serein Sans');
GlobalFonts.registerFromPath(path.join(root,'static/fonts/DejaVuSerif.ttf'),'Serein Serif');
const copy={
 'pt-BR':{lang:'pt',tag:'Uma pausa. Um novo fôlego.',items:[['breathing','Respire no seu ritmo','Uma pausa guiada para o seu dia.'],['stories','Imagine um lugar de calma','Histórias originais com voz e sons.'],['focus','Volte ao presente','Práticas curtas, um passo de cada vez.'],['sleep','Desacelere a sua noite','Escolha uma pausa antes de descansar.']]},
 'en-US':{lang:'en',tag:'A pause. A fresh breath.',items:[['breathing','Breathe at your own pace','A guided pause for your day.'],['stories','Imagine a quiet place','Original stories with voice and sounds.'],['focus','Return to the present','Short practices, one step at a time.'],['sleep','Let your evening slow down','Choose a pause before you rest.']]},
 'fr-FR':{lang:'fr',tag:'Une pause. Un nouveau souffle.',items:[['breathing','Respirez à votre rythme','Une pause guidée dans votre journée.'],['stories','Imaginez un lieu paisible','Des histoires originales en voix et sons.'],['focus','Retrouvez le présent','Des pratiques courtes, pas à pas.'],['sleep','Ralentissez votre soirée','Une pause avant le repos.']]},
 'it-IT':{lang:'it',tag:'Una pausa. Un nuovo respiro.',items:[['breathing','Respira al tuo ritmo','Una pausa guidata nella tua giornata.'],['stories','Immagina un luogo tranquillo','Storie originali con voce e suoni.'],['focus','Ritorna al presente','Pratiche brevi, un passo alla volta.'],['sleep','Rallenta la tua serata','Scegli una pausa prima del riposo.']]},
 'es-ES':{lang:'es',tag:'Una pausa. Un nuevo aliento.',items:[['breathing','Respira a tu ritmo','Una pausa guiada para tu día.'],['stories','Imagina un lugar tranquilo','Historias originales con voz y sonidos.'],['focus','Vuelve al presente','Prácticas cortas, paso a paso.'],['sleep','Baja el ritmo de tu noche','Elige una pausa antes del descanso.']]}
};
function lines(ctx,text,x,y,width,step){let line='';for(const word of text.split(' ')){const next=(line?line+' ':'')+word;if(ctx.measureText(next).width>width&&line){ctx.fillText(line,x,y);y+=step;line=word;}else line=next;}ctx.fillText(line,x,y);return y+step;}
(async()=>{
 const mascot=await loadImage(fs.readFileSync(path.join(root,'static/assets/lumi.svg')));
 const out=path.join(root,'play-store/social');fs.mkdirSync(out,{recursive:true});const manifest=[];
 for(const [locale,local] of Object.entries(copy))for(const [topic,title,subtitle] of local.items){
  const c=createCanvas(1080,1350),x=c.getContext('2d');
  x.fillStyle='#e5eddf';x.fillRect(0,0,1080,1350);x.fillStyle='#eddeb5';x.beginPath();x.arc(830,160,280,0,7);x.fill();
  x.fillStyle='#cadabf';x.beginPath();x.ellipse(700,1500,1000,550,-.1,0,7);x.fill();x.fillStyle='#315341';x.font='64px "Serein Serif"';x.fillText('serein.',86,145);
  x.font='72px "Serein Serif"';let y=lines(x,title,86,300,900,94);
  x.fillStyle='#536b5b';x.font='30px "Serein Sans"';lines(x,subtitle,86,y+35,880,47);
  x.drawImage(mascot,300,555,480,480);x.fillStyle='#315341';x.font='34px "Serein Serif"';lines(x,local.tag,86,1135,900,50);
  x.font='25px "Serein Sans"';x.fillText('serein.audeladedonnees.fr',86,1250);
  const filename=`${locale}-${topic}-1080x1350.png`;fs.writeFileSync(path.join(out,filename),c.toBuffer('image/png'));
  const url=`https://serein.audeladedonnees.fr/${local.lang}/practices/${topic}/?utm_source=social&utm_medium=organic&utm_campaign=launch_13`;
  const caption=title+'. '+subtitle+' '+local.tag+'\n'+url;
  fs.writeFileSync(path.join(out,`${locale}-${topic}.txt`),caption+'\n');manifest.push({locale,topic,image:filename,width:1080,height:1350,url,caption,kind:'promotional-artwork-not-device-screenshot'});
 }
 fs.writeFileSync(path.join(out,'manifest.json'),JSON.stringify(manifest,null,2)+'\n');console.log('Created 20 localized promotional cards and captions.');
})();
