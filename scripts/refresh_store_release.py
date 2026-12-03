"""Refresh ASO copy to match the bundled Kokoro catalog and optional native ads."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COPY = {
'pt-BR': ('Serein: meditação guiada', 'Meditações, histórias e vozes naturais em cinco idiomas, também offline',
'''Uma pausa para respirar, ouvir e voltar ao presente. Serein reúne 16 sessões de meditação, exercícios guiados e histórias originais com o mascote Lumi.

ESCOLHA SUA PAUSA
Respiração suave, atenção ao corpo, relaxamento muscular progressivo abreviado, escuta e pausas para o trabalho ou a noite. Veja a duração, o roteiro e as referências de cada prática antes de começar.

HISTÓRIAS E AMBIENTES SONOROS
Visite A enseada tranquila e O jardim depois da chuva, com capítulos e pausas. Combine a narração com mar, chuva, floresta, riacho, lareira, noite, ruído contínuo e opções musicais sintetizadas. Ajuste o fundo separadamente da voz.

VOZES NATURAIS, TAMBÉM SEM CONEXÃO
O catálogo inicial inclui narrações sintéticas Kokoro já gravadas em português brasileiro, inglês, francês, italiano e espanhol. Textos, áudios, vídeos e sons ficam dentro do aplicativo; não é necessário carregar o site para praticar. A voz offline do aparelho é uma opção adicional.

FEITO PARA O CELULAR
Menus adaptados ao toque, controles de pausa e progresso, vídeos suaves opcionais e vibrações táteis facultativas. Compartilhe o link de uma meditação com quem quiser, quando você decidir.

ACESSO E PRIVACIDADE
Sem cadastro e sem compras no aplicativo nesta versão. Banners publicitários, quando habilitados, ficam fora das sessões. Os conteúdos continuam disponíveis offline. Publicidade precisa de conexão e pode tratar dados conforme as escolhas de privacidade. A política e as opções aplicáveis ficam acessíveis no app.

REFERÊNCIAS E LIMITES
As práticas explicam suas adaptações e incluem referências de serviços de saúde. Não foram validadas clinicamente como programa. Serein é um recurso de bem-estar e não diagnostica, trata, cura ou previne condições médicas. Não substitui aconselhamento, diagnóstico ou tratamento profissional. As vibrações não são estimulação médica do nervo vago. Pare se houver desconforto.''',
'Versão 1.3: narrações Kokoro incluídas nos cinco idiomas, compartilhamento de sessões, privacidade atualizada e preparação de publicidade fora do leitor. Conteúdos continuam disponíveis offline.'),
'en-US': ('Serein: guided meditation', 'Meditations, stories and natural voices in five languages, available offline',
'''Make room to breathe, listen and return to the present. Serein brings together 16 sessions, guided practices and original stories with Lumi.

CHOOSE YOUR PAUSE
Explore gentle breathing, body awareness, a brief adaptation of progressive muscle relaxation, mindful listening, work breaks and evening wind-downs. Read each practice’s duration, script and references before starting.

STORIES AND SOUNDSCAPES
Visit The quiet cove and The garden after the rain through narrated chapters and pauses. Choose ocean, rain, forest, stream, fireplace, night, continuous noise and synthesized music options. Adjust background sound independently from narration.

NATURAL VOICES, ALSO OFFLINE
The initial catalog includes prerecorded synthetic Kokoro narration in Brazilian Portuguese, English, French, Italian and Spanish. Text, audio, video and soundscapes are bundled in the app; practice does not load the public website. An installed offline device voice remains an optional alternative.

MADE FOR YOUR PHONE
Touch-friendly menus, pause and progress controls, optional gentle videos and tactile vibration cues. Share a meditation link with someone when you choose.

ACCESS AND PRIVACY
No registration or in-app purchases in this version. Advertising banners, when enabled, appear outside meditation sessions. Content remains available offline. Advertising requires a connection and may process data according to privacy choices. The policy and applicable privacy options are accessible in the app.

SOURCES AND LIMITS
Practices explain adaptations and include health-service references. They have not been clinically validated as a program. Serein is a wellbeing tool and does not diagnose, treat, cure or prevent medical conditions. It does not replace professional advice, diagnosis or treatment. Vibrations are not medical vagus nerve stimulation. Stop if uncomfortable.''',
'Version 1.3 includes Kokoro narration in five languages, session sharing, updated privacy information and advertising support outside the player. Content stays available offline.'),
'fr-FR': ('Serein : méditation guidée', 'Méditations, histoires et voix naturelles en cinq langues, même hors ligne',
'''Un moment pour respirer, écouter et retrouver le présent. Serein réunit 16 séances, des pratiques guidées et des histoires originales avec Lumi.

CHOISISSEZ VOTRE PAUSE
Respiration douce, attention au corps, relaxation musculaire progressive abrégée, écoute, pauses au travail et détente du soir. Consultez la durée, le texte et les références avant de commencer.

HISTOIRES ET AMBIANCES
Découvrez La crique paisible et Le jardin après la pluie, avec chapitres et pauses. Choisissez mer, pluie, forêt, ruisseau, feu, nuit, bruit continu et options musicales synthétisées. Réglez séparément la voix et le fond sonore.

VOIX NATURELLES, AUSSI HORS LIGNE
Le catalogue initial inclut des voix synthétiques Kokoro préenregistrées en portugais brésilien, anglais, français, italien et espagnol. Textes, audios, vidéos et sons sont inclus dans l’application, sans charger le site public pour pratiquer. La voix hors ligne installée de l’appareil reste facultative.

PENSÉ POUR LE MOBILE
Menus tactiles, pause et progression, vidéos douces et repères vibratoires facultatifs. Partagez le lien d’une méditation quand vous le souhaitez.

ACCÈS ET CONFIDENTIALITÉ
Sans inscription ni achat intégré dans cette version. Les bannières publicitaires, lorsqu’elles sont activées, restent hors des séances. Les contenus restent disponibles hors ligne. La publicité exige une connexion et peut traiter des données selon les choix de confidentialité. La politique et les options applicables sont accessibles dans l’application.

SOURCES ET LIMITES
Les pratiques expliquent leurs adaptations et présentent des références de services de santé. Ce programme n’a pas été validé cliniquement. Serein est un outil de bien-être : il ne diagnostique, ne traite, ne guérit et ne prévient aucune affection. Il ne remplace pas un avis, diagnostic ou traitement professionnel. Les vibrations ne sont pas une stimulation médicale du nerf vague. Arrêtez en cas de gêne.''',
'Version 1.3 : voix Kokoro incluses en cinq langues, partage de séances, confidentialité mise à jour et préparation de bannières hors du lecteur. Contenus toujours disponibles hors ligne.'),
'it-IT': ('Serein: meditazione guidata', 'Meditazioni, storie e voci naturali in cinque lingue, anche senza connessione',
'''Una pausa per respirare, ascoltare e tornare al presente. Serein riunisce 16 sessioni, pratiche guidate e storie originali con Lumi.

SCEGLI LA TUA PAUSA
Respiro dolce, attenzione al corpo, rilassamento muscolare progressivo abbreviato, ascolto, pause al lavoro e momenti serali. Leggi durata, testo e riferimenti prima di cominciare.

STORIE E PAESAGGI SONORI
Scopri La baia tranquilla e Il giardino dopo la pioggia con capitoli e pause. Scegli mare, pioggia, foresta, ruscello, camino, notte, rumore continuo e musica sintetizzata. Regola voce e fondo separatamente.

VOCI NATURALI, ANCHE OFFLINE
Il catalogo iniziale include voci sintetiche Kokoro preregistrate in portoghese brasiliano, inglese, francese, italiano e spagnolo. Testi, audio, video e suoni sono inclusi nell’app: la pratica non carica il sito pubblico. La voce offline installata sul dispositivo è un’opzione aggiuntiva.

PENSATO PER IL TELEFONO
Menu adatti al tocco, pausa e avanzamento, video delicati e vibrazioni tattili facoltative. Condividi il link di una meditazione quando vuoi.

ACCESSO E PRIVACY
Nessuna registrazione o acquisto in-app in questa versione. I banner pubblicitari, quando abilitati, restano fuori dalle sessioni. I contenuti restano disponibili offline. La pubblicità richiede connessione e può trattare dati secondo le scelte privacy. Informativa e opzioni applicabili sono disponibili nell’app.

FONTI E LIMITI
Le pratiche spiegano gli adattamenti e includono riferimenti sanitari. Il programma non è stato validato clinicamente. Serein è uno strumento di benessere e non diagnostica, tratta, cura o previene condizioni mediche. Non sostituisce consigli, diagnosi o trattamenti professionali. Le vibrazioni non sono stimolazione medica del nervo vago. Interrompi in caso di disagio.''',
'Versione 1.3: voci Kokoro incluse in cinque lingue, condivisione delle sessioni, privacy aggiornata e preparazione dei banner fuori dal lettore. Contenuti sempre disponibili offline.'),
'es-ES': ('Serein: meditación guiada', 'Meditaciones, historias y voces naturales en cinco idiomas, también sin conexión',
'''Una pausa para respirar, escuchar y volver al presente. Serein reúne 16 sesiones, prácticas guiadas e historias originales con Lumi.

ELIGE TU PAUSA
Respiración suave, atención al cuerpo, relajación muscular progresiva abreviada, escucha, pausas en el trabajo y momentos para la noche. Lee la duración, el texto y las referencias antes de empezar.

HISTORIAS Y AMBIENTES SONOROS
Descubre La cala tranquila y El jardín después de la lluvia, con capítulos y pausas. Elige mar, lluvia, bosque, arroyo, chimenea, noche, ruido continuo y opciones musicales sintetizadas. Ajusta voz y fondo por separado.

VOCES NATURALES, TAMBIÉN SIN CONEXIÓN
El catálogo inicial incluye voces sintéticas Kokoro pregrabadas en portugués brasileño, inglés, francés, italiano y español. Textos, audios, vídeos y sonidos están incluidos: practicar no requiere cargar el sitio público. La voz sin conexión instalada en el dispositivo es una alternativa opcional.

HECHO PARA EL MÓVIL
Menús táctiles, pausa y progreso, vídeos suaves y vibraciones opcionales. Comparte el enlace de una meditación cuando decidas.

ACCESO Y PRIVACIDAD
Sin registro ni compras dentro de la app en esta versión. Los banners publicitarios, cuando están activados, quedan fuera de las sesiones. El contenido sigue disponible sin conexión. La publicidad requiere conexión y puede tratar datos según las opciones de privacidad. La política y las opciones aplicables están disponibles en la app.

FUENTES Y LÍMITES
Las prácticas explican las adaptaciones e incluyen referencias sanitarias. El programa no se ha validado clínicamente. Serein es una herramienta de bienestar: no diagnostica, trata, cura ni previene condiciones médicas. No sustituye consejos, diagnósticos o tratamientos profesionales. Las vibraciones no son estimulación médica del nervio vago. Para si hay molestias.''',
'Versión 1.3: voces Kokoro incluidas en cinco idiomas, enlaces para compartir, privacidad actualizada y preparación de banners fuera del lector. Contenidos siempre disponibles sin conexión.')}

meta = {}
for locale, (title, short, full, notes) in COPY.items():
    assert len(title) <= 30 and len(short) <= 80 and len(full) <= 4000 and len(notes) <= 500, locale
    target = ROOT / 'play-store/listings' / locale
    target.mkdir(parents=True, exist_ok=True)
    for name, value in [('title',title),('short-description',short),('full-description',full),('release-notes',notes)]:
        (target/(name+'.txt')).write_text(value+'\n')
    meta[locale] = {'title':title,'short_description':short,'full_description':full,'release_notes':notes,
        'lengths':{'title':len(title),'short_description':len(short),'full_description':len(full)}}
(ROOT/'play-store/listings/metadata.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
(ROOT/'play-store/listings/release-notes-play-console.txt').write_text('\n'.join(f'<{locale}>\n{values[3]}\n</{locale}>' for locale,values in COPY.items())+'\n')
print('Updated five Play Store listings for version 1.3.0; all character limits passed.')
index='<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Serein · Kit de lançamento 1.3</title><style>body{font:16px/1.7 system-ui;background:#f7f6f1;color:#315341;margin:0}main{max-width:1050px;margin:auto;padding:2rem}article{background:#fff;border-radius:1rem;padding:1.5rem;margin:2rem 0}img{max-width:100%}.social{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem}a{color:#315341}.note{padding:1rem;border:1px solid #bcccb5;border-radius:1rem}@media(max-width:600px){.social{grid-template-columns:1fr}}</style></head><body><main><img src="graphics/icon-512.png" width="96" height="96" alt="Lumi"><h1>Serein · Lançamento 1.3.0</h1><p><a href="LEIA-ME.md">Guia de publicação</a> · <a href="policy/privacy-policy.html">Privacidade</a> · <a href="policy/play-console-respostas.md">Formulários</a></p><p class="note">Materiais preparados em 25/11/2026. Publicidade não está monetizando: faltam contas e IDs reais. APK debug para testes; AAB sem chave de upload não pode ser enviado à loja. Cartões abaixo são arte promocional, não screenshots de aparelho.</p>'
for locale,data in meta.items():
    index+=f'<article lang="{locale}"><h2>{escape(data["title"])}</h2><p>{escape(data["short_description"])}</p><img src="graphics/feature-{locale}-1024x500.png" alt="Imagem de destaque {locale}"><p><a href="listings/{locale}/full-description.txt">Descrição completa</a> · <a href="listings/{locale}/release-notes.txt">Notas da versão</a></p><div class="social">'
    for topic in ['breathing','stories','focus','sleep']:
        index+=f'<div><img loading="lazy" src="social/{locale}-{topic}-1080x1350.png" width="1080" height="1350" alt="Arte promocional {locale} {topic}"><a href="social/{locale}-{topic}.txt">Legenda e link</a></div>'
    index+='</div></article>'
index+='<footer>Audela · Identidade vetorial original do Serein. Nenhuma submissão ou aprovação Google Play foi realizada.</footer></main></body></html>'
(ROOT/'play-store/index.html').write_text(index+'\n')
