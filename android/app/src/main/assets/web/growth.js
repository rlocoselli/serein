/* No third-party tags without configured account IDs and a CMP decision. */
(async () => {
  const native = typeof SereinNative !== 'undefined';
  let config, nativeLabels;
  if (native) {
    nativeLabels = await fetch('/growth-copy.json').then(r => r.json());
    config = {text: nativeLabels[typeof lang === 'string' ? lang : 'pt'], locale: typeof lang === 'string' ? lang : 'pt'};
  } else {
    const node = document.getElementById('serein-growth-config');
    if (!node) return;
    config = JSON.parse(node.textContent);
  }
  let text = config.text;
  function track(event) {
    if (native) return;
    fetch('/api/growth/event', {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({event,lang:config.locale}), keepalive:true}).catch(() => {});
  }
  async function share(slug, title, button) {
    if (native) { SereinNative.shareSession(typeof lang === 'string' ? lang : config.locale, slug); return; }
    const url = new URL(`/${config.locale}/meditations/${slug}/`, location.origin);
    url.searchParams.set('utm_source','serein'); url.searchParams.set('utm_medium','share');
    try {
      if (navigator.share) await navigator.share({title,url:url.href});
      else { await navigator.clipboard.writeText(url.href); button.textContent = text.copied; }
      track('share');
    } catch (_) { /* Cancelling the share sheet is not a conversion. */ }
  }
  document.querySelectorAll('[data-share-session]').forEach(button => {
    button.onclick = () => share(button.dataset.shareSession, document.title, button);
  });
  document.querySelectorAll('[data-android-link]').forEach(link => link.addEventListener('click',()=>track('android_click')));

  const player = document.getElementById('player');
  if (player && typeof openPlayer === 'function') {
    const button = document.createElement('button');
    button.type = 'button'; button.className = 'text-btn session-share'; button.textContent = text.share; button.dataset.growthKey='share';
    button.onclick = () => { if (current) share(current.slug, current.title, button); };
    document.querySelector('.player-info').append(button);
    const previousOpen = openPlayer;
    openPlayer = function(item) { previousOpen(item); if (item) track('session_open'); };
    if (current && !player.classList.contains('hidden')) track('session_open');
    const previousSync = sync;
    sync = function() { const before = completed; previousSync(); if (!before && completed) track('session_complete'); };
    const observe = () => {
      const active = !player.classList.contains('hidden');
      if (native) SereinNative.setSessionActive(active);
      document.body.classList.toggle('meditation-active', active);
    };
    new MutationObserver(observe).observe(player, {attributes:true,attributeFilter:['class']}); observe();
  }

  document.querySelectorAll('[data-privacy-options]').forEach(button => {
    button.hidden = !native && !config.adsEnabled;
    button.onclick = () => {
      if (native) SereinNative.openPrivacyOptions();
      else if (typeof window.googlefc?.showRevocationMessage === 'function') window.googlefc.showRevocationMessage();
    };
  });
  if (native) {
    const footer = document.querySelector('footer');
    const privacy = document.createElement('a'); privacy.href = '/privacy.html'; privacy.textContent = text.privacy;privacy.dataset.growthKey='privacy';
    const choices = document.createElement('button'); choices.type='button'; choices.textContent=text.privacyOptions;choices.dataset.growthKey='privacyOptions';
    choices.hidden=!SereinNative.hasPrivacyOptions();
    choices.onclick=()=>SereinNative.openPrivacyOptions();
    footer?.append(privacy,choices);
    document.getElementById('language')?.addEventListener('change',()=>{
      text=nativeLabels[lang]||nativeLabels.pt;
      document.querySelectorAll('[data-growth-key]').forEach(node=>node.textContent=text[node.dataset.growthKey]);
    });
    const privacyPoll=setInterval(()=>{choices.hidden=!SereinNative.hasPrivacyOptions();},1500);
    window.addEventListener('pagehide',()=>clearInterval(privacyPoll),{once:true});
    return;
  }
  if (typeof refreshAdmin === 'function') {
    const oldRefresh = refreshAdmin;
    refreshAdmin = async function() {
      await oldRefresh();
      const response = await fetch('/api/admin/growth');
      if (!response.ok) return;
      const report = await response.json();
      let panel = document.getElementById('growth-report');
      if (!panel) { panel=document.createElement('section');panel.id='growth-report';document.getElementById('admin-content').append(panel); }
      panel.replaceChildren();
      const heading=document.createElement('h3');heading.textContent=text.metrics;panel.append(heading);
      for (const key of ['page_view','session_open','session_complete','android_click','share']) {
        const line=document.createElement('p');
        line.textContent=`${text[key==='share'?'shareMetric':key]}: ${report.rows.filter(row=>row.event===key).reduce((sum,row)=>sum+row.count,0)}`;panel.append(line);
      }
      const note=document.createElement('small');note.textContent=text.metricsNote;panel.append(note);
    };
  }
  if (!config.adsEnabled) return;
  let adsLoaded = false, listenerRegistered = false;
  function allowed(tc, success) {
    return success && ['tcloaded','useractioncomplete'].includes(tc.eventStatus) &&
      (tc.gdprApplies === false || (tc.gdprApplies === true && tc.purpose?.consents?.[1] === true && tc.vendor?.consents?.[755] === true));
  }
  function consentChanged(tc, success) {
    if (!allowed(tc, success)) { if (adsLoaded) location.reload(); return; }
    if (adsLoaded) return;
    adsLoaded = true;
    const ad=document.querySelector('.web-ad');
    const block=document.createElement('ins');block.className='adsbygoogle';block.style.display='block';
    block.dataset.adClient=config.publisher;block.dataset.adSlot=config.slot;block.dataset.adFormat='auto';block.dataset.fullWidthResponsive='true';
    document.getElementById('serein-ad').append(block);ad.hidden=false;
    const script=document.createElement('script');script.async=true;script.crossOrigin='anonymous';
    script.src='https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client='+encodeURIComponent(config.publisher);
    script.onload=()=>{window.adsbygoogle=window.adsbygoogle||[];window.adsbygoogle.requestNonPersonalizedAds=1;window.adsbygoogle.push({});};
    script.onerror=()=>{ad.hidden=true;};document.head.append(script);
  }
  const cmp=document.createElement('script');cmp.async=true;cmp.src=config.cmpUrl;document.head.append(cmp);
  let tries=0;
  const timer=setInterval(()=>{
    if (typeof window.__tcfapi==='function' && !listenerRegistered) {
      listenerRegistered=true;clearInterval(timer);window.__tcfapi('addEventListener',2,consentChanged);
    } else if (++tries>=60) clearInterval(timer);
  },250);
})();
