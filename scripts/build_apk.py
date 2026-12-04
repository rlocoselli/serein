"""Build the Gradle Android project, including native advertising dependencies."""
import argparse
import os
import re
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
VERSION = re.search(r"versionName\s+'([^']+)'", (ROOT/'android/app/build.gradle').read_text()).group(1)
parser = argparse.ArgumentParser()
parser.add_argument('--output')
parser.add_argument('--bundle', action='store_true', help='Build a release AAB; signing uses SEREIN_UPLOAD_* variables')
args = parser.parse_args()
env = os.environ.copy()
env.setdefault('JAVA_HOME', '/usr/lib/jvm/java-17-openjdk-amd64')
env.setdefault('ANDROID_HOME', str(Path.home() / 'Android/Sdk'))
subprocess.run([sys.executable, str(ROOT/'scripts/export_android_assets.py')], cwd=ROOT, env=env, check=True)
key = ROOT/'.local-signing/serein-debug.jks'
if not args.bundle and not key.exists():
    key.parent.mkdir(exist_ok=True, mode=0o700)
    subprocess.run([str(Path(env['JAVA_HOME'])/'bin/keytool'), '-genkeypair', '-keystore', str(key),
        '-storepass','android','-keypass','android','-alias','androiddebugkey','-dname','CN=Android Debug,O=Serein,C=PT',
        '-keyalg','RSA','-keysize','2048','-validity','10000','-noprompt'], check=True)
    key.chmod(0o600)
task = ':app:bundleRelease' if args.bundle else ':app:assembleDebug'
subprocess.run(['bash', str(ROOT/'android/gradlew'), '-p', str(ROOT/'android'), '--no-daemon', task], env=env, check=True)
source = ROOT/('android/app/build/outputs/bundle/release/app-release.aab' if args.bundle else 'android/app/build/outputs/apk/debug/app-debug.apk')
target = ROOT/(args.output or (f'dist/serein-{VERSION}-release.aab' if args.bundle else f'dist/serein-{VERSION}-debug.apk'))
target.parent.mkdir(parents=True,exist_ok=True)
shutil.copy2(source,target)
print('Android artifact:',target,'bytes:',target.stat().st_size)
if args.bundle and not env.get('SEREIN_UPLOAD_KEYSTORE'):
    print('This release bundle is unsigned. Configure SEREIN_UPLOAD_* before Play Console upload.')
