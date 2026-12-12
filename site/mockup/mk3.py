# Static HTML version of mockup v2: product pictures instead of live 3D, font switcher.
import os, re, shutil
SRC = '/mnt/project-files/website/mockup-v2'
OUT = '/mnt/project-files/website/mockup-html'
os.makedirs(OUT + '/assets', exist_ok=True)
for f in os.listdir(SRC + '/assets'):
    if f.endswith(('.png', '.webp', '.mp4')) and not f.startswith('3d-'):
        shutil.copy(f'{SRC}/assets/{f}', OUT + '/assets')

FONTS = [('Archivo', 'Archivo:wght@400..800'), ('Inter', 'Inter:wght@400..700')]
LINK = '<link href="https://fonts.googleapis.com/css2?' + '&'.join('family=' + q for _, q in FONTS) + '&display=swap" rel="stylesheet">'
FCSS = ':root{--d:"Archivo",system-ui,sans-serif!important;--b:"Inter",system-ui,sans-serif!important}h1,h2{letter-spacing:-.035em!important}'
FCSS += ('.hs .hv{position:relative}.hs .khero__vid{position:absolute;inset:0;display:flex;align-items:center;transition:opacity .9s;z-index:1}.hs .khero__vid canvas,.hs .khero__vid img{width:100%;height:auto;aspect-ratio:16/9;display:block}.hs .khero__vid img{position:absolute;left:0;top:50%;transform:translateY(-50%)}.hs .khero__vid img[hidden]{display:none}'
 '.hs .shots{opacity:0;transition:opacity .9s .2s}.hs.done .shots{opacity:1}.hs.done .khero__vid{opacity:0;pointer-events:none}.hs .picker,.hs .cap{transition:opacity .6s .4s}.hs:not(.done) .picker,.hs:not(.done) .cap{opacity:0;visibility:hidden}'
 '.hs .picker button{position:relative;overflow:hidden}.hs .picker button:after{content:"";position:absolute;left:0;bottom:0;height:3px;width:0;background:var(--acc)}.hs .picker button.run:after{width:100%;transition:width 4.5s linear}'
 '.hcap{display:grid;justify-items:center;gap:2px;margin-top:18px!important}.hcap b{font-family:var(--d);font-size:22px;color:#fff;letter-spacing:-.02em}.hcap span{color:#A9B9CD;font-size:15px}.hcap a{color:var(--acc);font-weight:600;font-size:14.5px;margin-top:4px}'
 '.khero__snd{position:absolute;left:8px;top:8px;z-index:3;width:42px;height:42px;border-radius:50%;border:1px solid rgba(255,255,255,.25);background:rgba(255,255,255,.08);color:#fff;display:grid;place-items:center;cursor:pointer}')
FCSS += ('h1,h2,h3{font-variation-settings:normal!important}'
         '.fsw{position:fixed;right:18px;bottom:18px;z-index:50;background:#fff;border-radius:16px;box-shadow:0 20px 50px -20px rgba(0,19,43,.6);padding:10px;display:flex;gap:6px;align-items:center;font:600 13px system-ui}'
         '.fsw span{color:#5A6A7E;padding:0 6px}.fsw button{border:1px solid #E2E6EB;background:#fff;border-radius:10px;padding:8px 11px;cursor:pointer;font-size:13px;color:#012550}.fsw button.on{background:#012550;color:#fff;border-color:#012550}'
         '.shots{position:relative;aspect-ratio:1/.82}.shots img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;opacity:0;transform:scale(.96) translateY(10px);transition:opacity .6s,transform .8s cubic-bezier(.2,.7,.2,1);filter:drop-shadow(0 40px 40px rgba(0,0,0,.35))}'
         '.shots img.on{opacity:1;transform:none}'
         '@media(max-width:600px){.fsw span{display:none}.fsw{left:10px;right:10px;justify-content:center;flex-wrap:wrap}}')
FSW = '<div class="fsw"><span>Font</span>' + ''.join(f'<button data-i="{i}"{" class=on" if i == 0 else ""} style="font-family:\'{n}\'">{n}</button>' for i, (n, _) in enumerate(FONTS)) + '</div>'
FJS = '''<script>
document.querySelectorAll('[data-pick]').forEach(bar=>{const box=document.querySelector(bar.dataset.pick),ims=box.querySelectorAll('img'),bs=bar.querySelectorAll('button');
 const cap=bar.parentNode.querySelector('.hcap');const go=k=>{ims.forEach((m,j)=>m.classList.toggle('on',j===k));bs.forEach((x,j)=>{x.classList.toggle('on',j===k);x.classList.remove('run')});if(bar.dataset.auto&&bar._t){void bs[k].offsetWidth;bs[k].classList.add('run')}if(cap&&ims[k].dataset.n){cap.querySelector('b').innerHTML=ims[k].dataset.n;cap.querySelector('span').textContent=ims[k].dataset.d}};
 bs.forEach((b,i)=>b.addEventListener('click',()=>{clearInterval(bar._t);bar._t=0;go(i)}));
 if(bar.dataset.auto){const run=()=>{let k=0;clearInterval(bar._t);bar._t=1;go(0);bar._t=setInterval(()=>{k=(k+1)%ims.length;go(k)},4500)};document.addEventListener('herodone',run)}});
</script>'''

def shots(id_, imgs):
    return f'<div class="shots" id="{id_}">' + ''.join(f'<img src="assets/{s}" alt="{a}"{" class=on" if i == 0 else ""}>' for i, (s, a) in enumerate(imgs)) + '</div>'

from PIL import Image
def norm(src, dst, W=1200, H=980, m=0.07):
    im = Image.open(f'{SRC}/assets/{src}').convert('RGBA'); a = im.split()[3].point(lambda v: 255 if v > 40 else 0); im = im.crop(a.getbbox())
    k = min(W * (1 - 2 * m) / im.width, H * (1 - 2 * m) / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0)); c.paste(im, ((W - im.width) // 2, (H - im.height) // 2), im); c.save(f'{OUT}/assets/{dst}', optimize=True)
HI = [('t-sfn-data-centre.png', 'SFN &amp; Data Centre Piping', 'Supply and return headers with a valve at every rack.'), ('t-piping-spools.png', 'Piping Spools', 'Cut, welded and checked to your isometrics.'),
      ('t-headers-manifolds.png', 'Headers', 'Branches and connections set to your layout.'), ('t-strainers.png', 'Strainers', 'Y, T and basket types that protect your pumps.'),
      ('t-nozzles.png', 'Nozzles', 'Set-on, set-in and long weld neck nozzles.'), ('t-flanges.png', 'Flanges', 'WN, slip-on, blind, socket weld, threaded, lap joint.')]
for f, n, d in HI: norm(f, 'h-' + f[2:])
HERO0 = ('<div class="shots" id="hero3d">' + ''.join(f'<img src="assets/h-{f[2:]}" alt="{n}" data-n="{n}" data-d="{d}"{" class=on" if i == 0 else ""}>' for i, (f, n, d) in enumerate(HI)) + '</div>')
_unused = shots('hero3d', [('t-sfn-data-centre.png', 'SFN header'), ('t-piping-spools.png', 'Piping spool'), ('t-headers-manifolds.png', 'Header'), ('t-strainers.png', 'Strainer'), ('t-nozzles.png', 'Nozzle'), ('t-flanges.png', 'Flanges')])
HV = open('/home/user/build/herovid.js', encoding='utf-8').read().replace("'/assets/cas-logo-anim.mp4?v=3'", "'assets/cas-logo-anim.mp4'")
HERO = ('<div class="hv"><div class="khero__vid" role="img" aria-label="CAS logo assembling from pipes, flanges and a valve"><canvas id="heroCv" width="960" height="540"></canvas>'
        '<img id="heroImg" src="assets/cas-logo-anim-poster.webp" alt="" hidden></div>' + HERO0 + '</div>')
HOOK = '''<script>{const st=document.querySelector('.stage.hs');if(st){const v=st.querySelector('video'),b=st.querySelector('.khero__snd');let done=false;
const fin=()=>{if(done)return;done=true;st.classList.add('done');document.dispatchEvent(new Event('herodone'))};
if(v){v.addEventListener('ended',()=>setTimeout(fin,400));v.addEventListener('error',()=>setTimeout(fin,1500))}
setTimeout(()=>{if(!v||(v.paused&&!v.ended&&v.currentTime<0.1))fin()},6000);
if(b)b.addEventListener('click',()=>{done=false;st.classList.remove('done')})}}</script>'''
PROD = shots('p3d', [('t-piping-spools.png', 'Branch spool with elbow'), ('t-piping-spools-straight.png', 'Straight flanged spool')])

for name in ['home.html', 'spools.html']:
    h = open(f'{SRC}/{name}', encoding='utf-8').read()
    h = re.sub(r'<link href="https://fonts.googleapis.com/css2\?[^"]+" rel="stylesheet">', LINK, h)
    h = re.sub(r'(<title>.*?</title>)', r'\1<meta name="claude:search" content="A clickable website mockup for a stainless steel piping fabricator: a homepage and a product page with a dark navy hero, product pictures, a products menu, a materials picker and a font switcher. Similar to an industrial company website design draft.">', h, count=1)
    h = h.replace('<html lang="en">', '<html lang="en" data-f="0">')
    h = h.replace('</style></head>', FCSS + '</style></head>', 1)
    h = re.sub(r'<div class="cas3d" id="hero3d".*?<div class="cas3d__stage"></div></div>', lambda m: HERO, h, flags=re.S)
    h = h.replace('<div class="stage"><div class="ring"></div><div class="hv">', '<div class="stage hs"><div class="ring"></div><div class="hv">')
    h = re.sub(r'<div class="cas3d" id="p3d".*?<div class="cas3d__stage"></div></div>', PROD, h, flags=re.S)
    h = h.replace('<div class="cap">Real 3D. Drag to turn it.</div>', '<div class="cap hcap"><b>SFN &amp; Data Centre Piping</b><span>Supply and return headers with a valve at every rack.</span><a href="#">View product →</a></div>').replace('Drag to turn. Pick a type above.', 'Pick a type above.')
    # drop the 3D-driven picker script and the 3D bundle
    h = re.sub(r"document\.querySelectorAll\('\[data-pick\]'\)\.forEach\(bar=>\{.*?\}\}\);\n", '', h, flags=re.S)
    h = h.replace('<script src="assets/cas3d.js" defer></script>', '')
    h = h.replace('</body>', FJS + ('<script>' + HV + '</script>' + HOOK if 'stage hs' in h else '') + '</body>')
    h = h.replace('href="spools.html"', 'href="spools.html"').replace('<a class="lg" href="home.html">', '<a class="lg" href="index.html">').replace('href="home.html"', 'href="index.html"')
    open(f'{OUT}/{"index.html" if name == "home.html" else name}', 'w', encoding='utf-8').write(h)
print('ok', os.listdir(OUT))
