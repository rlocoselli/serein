"""Default-off ads, aggregate acquisition counters and discovery routes."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]

class GrowthTests(unittest.TestCase):
 def test_monetization_metrics_and_discovery(self):
  with tempfile.TemporaryDirectory(prefix='serein-growth-') as directory:
   env={key:value for key,value in os.environ.items() if not key.startswith(('SEREIN_ADSENSE','SEREIN_CMP','SEREIN_ADMOB','SEREIN_PLAY_STORE'))}
   env.update(SEREIN_DB=str(Path(directory)/'test.db'),SEREIN_UPLOADS=str(Path(directory)/'uploads'),SEREIN_AGGREGATE_METRICS='1')
   code=r'''
import os
from app import app,conn
from growth import settings
c=app.test_client()
assert settings()['adsEnabled'] is False and settings()['playStoreUrl']==''
r=c.get('/fr/');assert r.status_code==200 and r.text.count('src="/growth.js"')==1
assert '"adsEnabled": false' in r.text and 'pagead2.googlesyndication.com' not in r.text
assert '/fr/practices/breathing/' in r.text and '/fr/android/' in r.text
for lang in ['pt','en','fr','it','es']:
 for topic in ['breathing','relaxation','focus','sleep','stories']:
  p=c.get('/'+lang+'/practices/'+topic+'/');assert p.status_code==200 and 'rel="canonical"' in p.text
assert 'Google Play n’est pas encore publiée' in c.get('/fr/android/').text
stories=c.get('/en/practices/stories/').text
assert '/en/meditations/historia-mar/' in stories and '/en/meditations/historia-jardim/' in stories
assert '/en/meditations/respirar/' not in stories
assert c.get('/en/practices/missing/').status_code==404
assert c.get('/privacy/').status_code==200 and 'AdMob' in c.get('/privacy/').text
assert 'google.com,' not in c.get('/ads.txt').text and 'google.com,' not in c.get('/app-ads.txt').text
headers={'Origin':'http://localhost'}
assert c.post('/api/growth/event',json={'event':'share','lang':'fr'},headers=headers).status_code==204
assert c.post('/api/growth/event',json={'event':'share','lang':'fr'},headers={'Origin':'https://evil.example'}).status_code==403
assert c.post('/api/growth/event',json={'event':'health_profile','lang':'fr'},headers=headers).status_code==400
assert c.get('/api/admin/growth').status_code==401
with c.session_transaction() as session:session['admin']=True
report=c.get('/api/admin/growth').json
assert report['unique_visitors'] is False and report['retention_days']==90
assert any(row['event']=='share' and row['count']==1 for row in report['rows'])
before=sum(row['count'] for row in report['rows']);c.get('/',headers={'User-Agent':'Googlebot'})
assert before==sum(row['count'] for row in c.get('/api/admin/growth').json['rows'])
with conn() as db:
 assert {row['name'] for row in db.execute('PRAGMA table_info(growth_daily)')}=={'day','event','lang','source','count'}
 db.execute("INSERT INTO growth_daily VALUES('2000-01-01','page_view','pt','direct',1)")
c.get('/')
with conn() as db:assert db.execute("SELECT count(*) FROM growth_daily WHERE day='2000-01-01'").fetchone()[0]==0
os.environ['SEREIN_ADSENSE_CLIENT']='ca-pub-1111111111111111';os.environ['SEREIN_ADSENSE_SLOT']='1234567890'
assert settings()['adsEnabled'] is False
os.environ['SEREIN_CMP_URL']='https://evil.example/i/pub-1111111111111111';assert settings()['adsEnabled'] is False
os.environ['SEREIN_CMP_URL']='https://fundingchoicesmessages.google.com/i/pub-2222222222222222';assert settings()['adsEnabled'] is False
os.environ['SEREIN_CMP_URL']='https://fundingchoicesmessages.google.com/i/pub-1111111111111111?ers=1';assert settings()['adsEnabled'] is True
assert 'google.com, pub-1111111111111111, DIRECT' in c.get('/ads.txt').text
os.environ['SEREIN_ADMOB_PUBLISHER']='pub-3940256099942544';assert 'google.com,' not in c.get('/app-ads.txt').text
os.environ['SEREIN_PLAY_STORE_URL']='https://play.google.com/store/apps/details?id=io.serein.app';assert settings()['playStoreUrl']
os.environ['SEREIN_PLAY_STORE_URL']='https://evil.example/store/apps/details?id=io.serein.app';assert not settings()['playStoreUrl']
print('Monetization defaults, aggregate metrics and discovery pages verified.')
'''
   result=subprocess.run([sys.executable,'-c',code],cwd=ROOT,env=env,capture_output=True,text=True,timeout=40)
   self.assertEqual(result.returncode,0,result.stdout+result.stderr)

if __name__=='__main__':unittest.main()
