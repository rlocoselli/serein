"""Optional monetization and aggregate acquisition counts without visitor IDs."""
import json
import os
import re
import sqlite3
from contextlib import closing
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

from flask import Response, abort, jsonify, request

ROOT = Path(__file__).parent
COPY = json.loads((ROOT / 'static/growth-copy.json').read_text())
EVENTS = {'page_view', 'share', 'android_click', 'session_open', 'session_complete'}
BOT = re.compile(r'bot|spider|crawl|headless|preview|facebookexternalhit|lighthouse', re.I)


def settings():
    publisher = os.getenv('SEREIN_ADSENSE_CLIENT', '')
    slot = os.getenv('SEREIN_ADSENSE_SLOT', '')
    cmp = os.getenv('SEREIN_CMP_URL', '')
    parsed = urlsplit(cmp)
    enabled = bool(re.fullmatch(r'ca-pub-\d{16}', publisher) and re.fullmatch(r'\d{8,16}', slot)
                   and parsed.scheme == 'https' and parsed.hostname == 'fundingchoicesmessages.google.com'
                   and parsed.path == '/i/' + publisher.removeprefix('ca-') and not parsed.username)
    store = os.getenv('SEREIN_PLAY_STORE_URL', '')
    store_url = urlsplit(store)
    if store_url.scheme != 'https' or store_url.hostname != 'play.google.com' or store_url.path != '/store/apps/details' or store_url.query != 'id=io.serein.app':
        store = ''
    return {'adsEnabled': enabled, 'publisher': publisher if enabled else '', 'slot': slot if enabled else '',
            'cmpUrl': cmp if enabled else '', 'playStoreUrl': store}


def setup_growth(app, connect, admin_required):
    with closing(connect()) as db, db:
        db.execute('''CREATE TABLE IF NOT EXISTS growth_daily (
            day TEXT NOT NULL, event TEXT NOT NULL, lang TEXT NOT NULL, source TEXT NOT NULL,
            count INTEGER NOT NULL DEFAULT 0, PRIMARY KEY(day,event,lang,source))''')

    def record(event, lang, source='direct'):
        if os.getenv('SEREIN_AGGREGATE_METRICS', '1') != '1' or BOT.search(request.user_agent.string):
            return
        if lang not in COPY:
            lang = 'pt'
        try:
            with closing(connect()) as db, db:
                db.execute('PRAGMA busy_timeout=50')
                db.execute('''INSERT INTO growth_daily(day,event,lang,source,count) VALUES(date('now'),?,?,?,1)
                    ON CONFLICT(day,event,lang,source) DO UPDATE SET count=count+1''', (event, lang, source))
                db.execute("DELETE FROM growth_daily WHERE day < date('now','-90 days')")
        except sqlite3.Error:
            app.logger.warning('Aggregate counter unavailable; public content remains accessible')

    @app.post('/api/growth/event')
    def event():
        if request.headers.get('Sec-Fetch-Site') == 'cross-site':
            abort(403)
        allowed_origins = {request.host_url.rstrip('/'), os.getenv('SEREIN_SITE_URL', 'https://serein.audeladedonnees.fr').rstrip('/')}
        if request.headers.get('Origin') not in allowed_origins or not request.is_json or request.content_length and request.content_length > 512:
            abort(403)
        data = request.get_json(silent=True) or {}
        if data.get('event') not in EVENTS - {'page_view'} or data.get('lang') not in COPY:
            abort(400)
        record(data['event'], data['lang'])
        return '', 204

    @app.get('/api/admin/growth')
    @admin_required
    def report():
        with closing(connect()) as db, db:
            rows = db.execute("SELECT day,event,lang,source,count FROM growth_daily WHERE day>=date('now','-29 days') ORDER BY day DESC,event,lang").fetchall()
        return jsonify(days=30, retention_days=90, unique_visitors=False, rows=[dict(row) for row in rows])

    @app.get('/ads.txt')
    @app.get('/app-ads.txt')
    def authorized_sellers():
        value = os.getenv('SEREIN_ADSENSE_CLIENT' if request.path == '/ads.txt' else 'SEREIN_ADMOB_PUBLISHER', '')
        if re.fullmatch(r'(ca-)?pub-\d{16}', value) and '3940256099942544' not in value:
            return Response(f'google.com, {value.removeprefix("ca-")}, DIRECT, f08c47fec0942fa0\n', mimetype='text/plain')
        return Response('# No advertising seller configured for this deployment.\n', mimetype='text/plain')

    @app.get('/privacy/')
    def privacy():
        return app.send_static_file('privacy.html')

    @app.after_request
    def public_extras(response):
        if response.status_code != 200 or response.mimetype != 'text/html' or request.endpoint not in {'home', 'localized_home', 'meditation_page', 'topic_page', 'android_page'}:
            return response
        locale = (request.view_args or {}).get('lang', 'pt')
        text = COPY.get(locale, COPY['pt'])
        config = settings()
        cfg = json.dumps({**config, 'locale': locale, 'text': text}, ensure_ascii=False).replace('<', '\\u003c')
        privacy = '<a href="/privacy/">' + escape(text['privacy']) + '</a>'
        links = '<div class="growth-links">' + privacy + '<button type="button" data-privacy-options>' + escape(text['privacyOptions']) + '</button></div>'
        extras = '<aside class="web-ad" hidden aria-label="' + escape(text['advertisement']) + '"><small>' + escape(text['advertisement']) + '</small><div id="serein-ad"></div></aside>'
        extras += '<script type="application/json" id="serein-growth-config">' + cfg + '</script>'
        if 'src="/growth.js"' not in response.get_data(as_text=True):
            extras += '<script src="/growth.js" defer></script>'
        html = response.get_data(as_text=True).replace('</footer>', links + '</footer>').replace('</body>', extras + '</body>')
        response.set_data(html)
        if request.args.get('utm_medium') == 'share':
            source = 'share'
        elif request.args.get('utm_source') == 'social' and request.args.get('utm_medium') == 'organic':
            source = 'social'
        else:
            host = (urlsplit(request.referrer or '').hostname or '').lower()
            source = 'search' if any(x in host for x in ['google.', 'bing.', 'duckduckgo.']) else ('referral' if host and host != request.host.split(':')[0] else 'direct')
        record('page_view', locale, source)
        return response
