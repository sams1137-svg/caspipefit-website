# Build entry (v9): runs build2.py (product order, menus), deep.py (type, grade x type and
# flange class pages + links into them), then extras.py (Industries, dropdowns, footer, in-text links).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
g = {'__file__': os.path.join(HERE, 'build2.py'), '__name__': 'build2'}
exec(compile(open(g['__file__'], encoding='utf-8').read(), g['__file__'], 'exec'), g)
import extras, deep, gdata
b = g['m']
urls = deep.run(b, b.OUT, g['pdata'].PRODUCTS, g['pages2'].G, gdata)
extras.run(b, b.OUT, g['pdata'].PRODUCTS, g['pages2'].G)
sm = os.path.join(b.OUT, 'sitemap.xml'); s = open(sm).read()
open(sm, 'w').write(s.replace('</urlset>', ''.join(f'<url><loc>{b.SITE}{u}</loc></url>' for u in urls) + '</urlset>'))
# final logo (2026-12-11): new aspect ratio
for root, _, files in os.walk(b.OUT):
    for fn in files:
        if fn.endswith('.html'):
            p = os.path.join(root, fn); h = open(p, encoding='utf-8').read()
            open(p, 'w', encoding='utf-8').write(h.replace('cas-logo.webp" alt="CAS Pipefit logo" width="420" height="143"', 'cas-logo.webp?v=9" alt="CAS Pipefit logo" width="420" height="137"').replace('cas-logo.webp" alt="CAS Pipefit" width="420" height="143"', 'cas-logo.webp?v=9" alt="CAS Pipefit" width="420" height="137"').replace('cas-logo.webp" alt="CAS Pipefit pipe logo" width="420" height="143"', 'cas-logo.webp?v=9" alt="CAS Pipefit pipe logo" width="420" height="137"'))
# "How we work" four-step section supplied by the user (2026-12-11), replaces the old one on the homepage
hw = open(os.path.join(HERE, 'how-we-work.html'), encoding='utf-8').read()
p = os.path.join(b.OUT, 'index.html'); h = open(p, encoding='utf-8').read()
import re
m = re.search(r'<section[^>]*id="how-we-work"[^>]*>', h)
if m:
    i = m.start(); j = h.index('</section>', i) + len('</section>')
else:
    i = j = h.index('</main>')
open(p, 'w', encoding='utf-8').write(h[:i] + hw + h[j:])
# final logo (2026-12-11): sent as base64 parts, checked, written over the old asset
import base64, hashlib, glob
data = base64.b64decode(''.join(open(f).read().strip() for f in sorted(glob.glob(os.path.join(HERE, 'logo', 'p*.b64')))))
assert hashlib.sha1(data).hexdigest() == 'ad70012c3b82cfaa8344134e9352b35217a6d7f9', 'logo parts corrupted'
open(os.path.join(b.OUT, 'assets', 'cas-logo.webp'), 'wb').write(data)
# hero video (2026-12-11): transparent CAS assembly animation replaces the hero diagram.
# Binaries are fetched at build time from MEDIA urls and checked by sha1.
import json, urllib.request
MEDIA = json.load(open(os.path.join(HERE, 'media.json')))
for name, m in MEDIA.items():
    d = urllib.request.urlopen(m['url'], timeout=120).read()
    if m.get('b64'): d = base64.b64decode(d)
    assert hashlib.sha1(d).hexdigest() == m['sha1'], name + ' corrupted'
    open(os.path.join(b.OUT, 'assets', name), 'wb').write(d)
VID = ('<div class="khero__art khero__vid">'
       '<video id="heroVid" muted playsinline autoplay preload="auto" poster="/assets/cas-logo-anim-poster.webp" aria-label="CAS logo assembling from pipes, flanges and a valve">'
       '<source src="/assets/cas-logo-anim.webm" type="video/webm"></video></div>'
       '<script>(function(){var v=document.getElementById("heroVid");if(!v)return;'
       'var ua=navigator.userAgent,saf=/^((?!chrome|chromium|crios|fxios|edg|android).)*safari/i.test(ua),'
       'rm=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;'
       'if(saf||rm||!v.canPlayType(\'video/webm; codecs="vp9"\')){var i=new Image();i.src=v.poster;i.alt="CAS Pipefit logo";v.replaceWith(i);}})();</script>')
CSS = '<style>.khero__vid{opacity:1;width:46%;max-width:760px;right:1%;top:44%;-webkit-mask-image:linear-gradient(90deg,transparent,#000 4%,#000 96%,transparent),linear-gradient(transparent,#000 8%,#000 90%,transparent);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,transparent,#000 4%,#000 96%,transparent),linear-gradient(transparent,#000 8%,#000 90%,transparent);mask-composite:intersect}.khero__vid video,.khero__vid img{display:block;width:100%;height:auto}@media(max-width:1100px){.khero__vid{opacity:.35;width:70%}}</style>'
p = os.path.join(b.OUT, 'index.html'); h = open(p, encoding='utf-8').read()
h2 = re.sub(r'<div class="khero__art">.*?</div>\s*(?=<div class="wrap khero__in">)', VID + '\n ', h, count=1, flags=re.S)
assert h2 != h, 'hero art not found'
open(p, 'w', encoding='utf-8').write(h2.replace('</head>', CSS + '</head>', 1))
