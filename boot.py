# Vercel build: fetch the site source from GitHub and build it into dist/.
import io, os, subprocess, sys, tarfile, urllib.request
REPO = 'sams1137-svg/caspipefit-website'; REF = os.environ.get('SITE_REF', 'main')
data = urllib.request.urlopen(f'https://codeload.github.com/{REPO}/tar.gz/{REF}', timeout=120).read()
tarfile.open(fileobj=io.BytesIO(data)).extractall('_src')
root = os.path.join('_src', os.listdir('_src')[0], 'site')
out = os.path.abspath('dist')
subprocess.run([sys.executable, 'build3.py', out], cwd=root, check=True)
print('built', sum(len(f) for _, _, f in os.walk(out)), 'files')
