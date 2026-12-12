# Product photos supplied by the user (2026-12-12). Renders, so each carries a
# "Representative image" note. apply() swaps the line drawings for photos on the
# product cards and product page heroes; post() adds a small gallery where we have
# more than one photo for a product.
import os
PH = {  # art name -> (file, alt, w, h)
    'SPOOL': ('ph-piping-spool.webp', 'Stainless steel piping spool with flanges, branch and laser marking', 960, 662),
    'FLANGE': ('ph-flange-trio.webp', 'Stainless steel slip-on, blind and weld neck flanges with CAS marking', 960, 753),
    'FITTINGS': ('ph-buttweld-fittings.webp', 'Stainless steel buttweld tee, 45 degree elbow and concentric reducer with CAS marking', 960, 701),
}
GALLERY = {  # product slug -> extra photos
    'piping-spools': [('ph-flanged-tee-spool.webp', 'Fabricated stainless steel flanged tee spool with welded branch', 960, 615)],
    'flanges': [('ph-blind-flanges.webp', 'Stainless steel blind flanges, raised face', 960, 926),
                ('ph-slip-on-flanges.webp', 'Stainless steel slip-on flanges, raised face', 960, 935)],
}
NOTE = 'Representative image'

def fig(f, alt, w, h, cls='ph'):
    return (f'<figure class="{cls}"><img src="/assets/{f}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async">'
            f'<figcaption>{NOTE}</figcaption></figure>')

def apply(art):
    for k, v in PH.items():
        setattr(art, k, fig(*v))

def post(OUT):
    for slug, items in GALLERY.items():
        p = os.path.join(OUT, 'products', slug + '.html')
        if not os.path.exists(p):
            p = os.path.join(OUT, 'products', slug, 'index.html')
        h = open(p, encoding='utf-8').read()
        i = h.index('id="glance"'); i = h.rindex('<section', 0, i)
        g = ''.join(fig(*it, cls='ph ph--g') for it in items)
        sec = f'<section class="sec sec--photos"><div class="wrap"><div class="phgrid rv">{g}</div></div></section>\n'
        open(p, 'w', encoding='utf-8').write(h[:i] + sec + h[i:])
