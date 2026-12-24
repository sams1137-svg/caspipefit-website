# Build entry (v7). Applies the About-Us product order and full product menu on top of
# build.py / pages2.py / pdata.py, then runs build.py. Usage: python3 build2.py dist
import os, sys, types
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.chdir(HERE)

import pdata
# Names as in the About Us product list. Order: SFN & Data Centre Piping first (user, 2026-12-11), then About Us order
REN = {'headers-manifolds': 'Headers', 'pipes-tubes': 'Stainless Steel Pipes &amp; Tubes'}
for p in pdata.PRODUCTS:
    p['name'] = REN.get(p['slug'], p['name'])
ORDER = ['sfn-data-centre', 'piping-spools', 'headers-manifolds', 'nozzles', 'strainers', 'flanges', 'buttweld-fittings', 'pipes-tubes', 'sanitary-fittings']
pdata.PRODUCTS.sort(key=lambda p: ORDER.index(p['slug']))

import pages2, art
from pages2 import PD, G, phero, crumbs

def products_hub(b):
    card = lambda p: b.pcard(p['slug'], p['name'], getattr(art, p['art']), p['lead'].split('. ')[0].rstrip('.') + '.', [v for _, v in p['tiles'][:3]], '/products/' + p['slug'])
    return b.head('Products | CAS Pipefit', 'SFN data centre piping, piping spools, headers, nozzles, strainers, flanges, buttweld fittings, stainless steel pipes and tubes and 3-A sanitary fittings from CAS Pipefit, Umbergaon.', '/products') + b.header('products') + phero(b, crumbs((None, 'Products')), 'Products',
      'Our product portfolio', 'SFN piping for data centre cooling, plus piping spools, headers, nozzles, strainers, flanges, buttweld fittings, stainless steel pipes and tubes, and 3-A sanitary fittings. Open any product for sizes, standards, grades and what to send us.') + f'''
<section class="sec"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>01</i> Portfolio</p><h2 class="h2">All products</h2></div><p>Fabricated in our Umbergaon workshop or supplied in the same grades, with EN 10204 3.1 certificates.</p></div>
 <div class="pcards rv" id="supply">{''.join(card(p) for p in PD)}</div>
</div></section>
<section class="sec sec--tint" id="materials"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>02</i> Materials</p><h2 class="h2">Grades we work in</h2></div><p>Chemistry, mechanical properties, equivalents and specifications for every grade.</p></div>
 <div class="rv">{b.mat_table()}</div>
 <div class="chips rv">{''.join(f'<a class="chip" href="/materials/{g["slug"]}">{g["name"]}</a>' for g in G)}</div>
 <div class="cta-row"><a class="btn btn--ghost" href="/materials">All materials</a><a class="link" href="/resources/weight-calculator">Pipe weight calculator &rarr;</a></div>
</div></section>
''' + b.band('Need a spool, header or complete assembly?', 'Send your drawing with grade, size and quantity, and we will reply with a technical quotation.') + b.FOOTER
pages2.products_hub = products_hub

NAVP = ''.join(f'<a href="/products/{p["slug"]}">{p["name"]}</a>' for p in pdata.PRODUCTS)
FOOTP = ''.join(f'\n    <li><a href="/products/{p["slug"]}">{p["name"]}</a></li>' for p in pdata.PRODUCTS)
OPTS = ''.join(f'<option>{p["name"]}</option>' for p in pdata.PRODUCTS) + '<option>Other</option>'

src = open(os.path.join(HERE, 'build.py'), encoding='utf-8').read()
def patch(a, b):
    global src
    assert a in src, 'patch target missing: ' + a[:60]
    src = src.replace(a, b, 1)
patch('<link rel="stylesheet" href="/assets/site.css?v=16">', '<link rel="stylesheet" href="/assets/site.css?v=16">\n<link rel="stylesheet" href="/assets/extra.css?v=10">')
patch("  {a('/products', 'Products', 'products')}", "  <div class=\"dd\">{a('/products', 'Products', 'products')}<div class=\"dd__menu\">" + NAVP.replace('{', '{{').replace('}', '}}') + "</div></div>")
i = src.index('<h4>Products</h4>\n   <ul>'); j = src.index('</ul>', i)
src = src[:i] + '<h4>Products</h4>\n   <ul>' + FOOTP + '\n   ' + src[j:]
patch("pcards = ''.join(pcard(*p) for p in PRODUCTS)", "pcards = ''.join(pcard(p['slug'], p['name'], getattr(art, p['art']), p['lead'].split('. ')[0].rstrip('.') + '.', [v for _, v in p['tiles'][:3]], '/products/' + p['slug']) for p in pdata.PRODUCTS)")
i = src.index(' <div class="callout rv">'); j = src.index('</div>\n</div></section>', i)
src = src[:i] + src[j + len('</div>\n'):]
i = src.index('<select id="f-prod" name="product">') + len('<select id="f-prod" name="product">'); j = src.index('</select>', i)
src = src[:i] + OPTS + src[j:]
src = 'import pdata\n' + src

m = types.ModuleType('build'); m.__file__ = os.path.join(HERE, 'build.py')
sys.modules['build'] = m
exec(compile(src, m.__file__, 'exec'), m.__dict__)
