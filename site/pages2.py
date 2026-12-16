import json, math
import art
from pdata import PRODUCTS as PD
from gdata import G, FAM, PIPE, SCHED, FL150, FL300

GBY = {g['slug']: g for g in G}
PBY = {p['slug']: p for p in PD}

def crumbs(*parts):
    out = ['<a href="/">Home</a>']
    for href, label in parts:
        out.append(f'<a href="{href}">{label}</a>' if href else label)
    return '<div class="crumbs">' + ' &nbsp;/&nbsp; '.join(out) + '</div>'

def faq(items):
    if not items: return ''
    d = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
    return f'<section class="sec" id="faq"><div class="wrap"><div class="sec__head rv"><p class="num"><i>?</i> Questions</p><h2 class="h2">Your questions, answered</h2></div><div class="faq rv">{d}</div></div></section>'

def faq_ld(items):
    if not items: return ''
    import re
    strip = lambda s: re.sub('<[^>]+>', '', s).replace('&amp;', '&')
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': strip(q), 'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}} for q, a in items]}
    return '<script type="application/ld+json">' + json.dumps(ld) + '</script>'

def tbl(head, rows, cls='tbl'):
    th = ''.join(f'<th>{h}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="scroll"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

def phero(b, crumb, eyebrow, h1, lead, extra=''):
    return f'''<section class="phero grid-bg" style="background-color:#012550"><div class="wrap">
 {crumb}<p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p>{lead}</p>{extra}
</div></section>'''

# ---------------- PRODUCTS HUB ----------------
def products_hub(b):
    made = [p for p in PD if p['made']]
    sup = [p for p in PD if not p['made']]
    card = lambda p: b.pcard(p['slug'], p['name'], getattr(art, p['art']), p['lead'].split('. ')[0].rstrip('.') + '.', [v for _, v in p['tiles'][:3]], '/products/' + p['slug'])
    return b.head('Products | CAS Pipefit', 'Piping spools, headers, nozzles, strainers, SFN data centre piping, flanges, buttweld fittings, pipes, tubes and 3-A sanitary fittings from CAS Pipefit, Umbergaon.', '/products') + b.header('products') + phero(b, crumbs((None, 'Products')), 'Products',
      'Piping products, made to your drawing', 'Spools, headers, nozzles and strainers fabricated in-house, with flanges, fittings, pipes and tubes to complete the package. Open any product for sizes, standards, grades and what to send us.') + f'''
<section class="sec"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>01</i> Fabricated in-house</p><h2 class="h2">Made in our Umbergaon workshop</h2></div><p>Cut, welded, checked and documented under one roof, ready to fit, bolt and go.</p></div>
 <div class="pcards rv">{''.join(card(p) for p in made)}</div>
</div></section>
<section class="sec sec--tint" id="supply"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>02</i> Supply range</p><h2 class="h2">Flanges, fittings, pipes &amp; tubes</h2></div><p>Supplied loose or built into your spools, in the same grades, with EN 10204 3.1 certificates.</p></div>
 <div class="pcards rv">{''.join(card(p) for p in sup)}</div>
</div></section>
<section class="sec" id="materials"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>03</i> Materials</p><h2 class="h2">Grades we work in</h2></div><p>Chemistry, mechanical properties, equivalents and specifications for every grade.</p></div>
 <div class="rv">{b.mat_table()}</div>
 <div class="chips rv">{''.join(f'<a class="chip" href="/materials/{g["slug"]}">{g["name"]}</a>' for g in G)}</div>
 <div class="cta-row"><a class="btn btn--ghost" href="/materials">All materials</a><a class="link" href="/resources/weight-calculator">Pipe weight calculator &rarr;</a></div>
</div></section>
''' + b.band('Need a spool, header or complete assembly?', 'Send your drawing with grade, size and quantity, and we will reply with a technical quotation.') + b.FOOTER

# ---------------- PRODUCT DETAIL ----------------
def product_page(b, p):
    tiles = ''.join(f'<div><small>{k}</small><b>{v}</b></div>' for k, v in p['tiles'])
    intro = ''.join(f'<p>{x}</p>' for x in p['intro'])
    glance = tbl(['Item', 'Range'], p['glance'])
    types = ''.join(f'<div class="tcard"><h3>{n}</h3><p>{d}</p><span>{s}</span></div>' for n, d, s in p['types'])
    grades = ''.join(f'<a class="gtile" href="/materials/{g["slug"]}"><small>{FAM[g["fam"]][0]}</small><b>{g["name"]}</b><span>UNS {g["uns"]}</span></a>' for g in G if not (p['slug'] == 'sanitary-fittings' and g['slug'] not in ('304', '316')) and not (p['slug'] == 'sfn-data-centre' and g['slug'] not in ('304', '316')))
    stds = tbl(['Standard', 'Scope'], p['standards'])
    make = ''.join(f'<li><h3>{a}</h3><p>{c}</p></li>' for a, c in p['make'])
    chk = ''.join(f'<li>{c}</li>' for c in p['checklist'])
    ref = f'<a class="link" href="{p["ref"][0]}">{p["ref"][1]} &rarr;</a>' if p.get('ref') else '<a class="link" href="/resources/weight-calculator">Pipe weight calculator &rarr;</a>'
    others = ''.join(f'<a class="chip" href="/products/{o["slug"]}">{o["name"]}</a>' for o in PD if o is not p)
    plain = p['name'].replace('&amp;', '&')
    inds = ['Oil &amp; Gas', 'Chemical &amp; Petrochemical', 'Pharmaceutical', 'Food &amp; Dairy', 'Process &amp; EPC', 'Data Centre Cooling']
    ld = {'@context': 'https://schema.org', '@type': 'Product', 'name': plain, 'description': p['lead'].replace('&amp;', '&'), 'brand': {'@type': 'Brand', 'name': 'CAS Pipefit'}, 'manufacturer': {'@type': 'Organization', 'name': 'CAS Pipefit Pvt. Ltd.'}}
    return b.head(f'{plain} | Stainless Steel {plain} Manufacturer, India | CAS Pipefit'.replace('&', '&amp;'), p['lead'][:155], '/products/' + p['slug']) + b.header('products') + f'''
<section class="phero phero--split grid-bg" style="background-color:#012550"><div class="wrap">
 <div>{crumbs(('/products', 'Products'), (None, p['name']))}
  <p class="eyebrow">{'Manufacturer · Umbergaon, India' if p['made'] else 'Supply · with EN 10204 3.1'}</p>
  <h1>{p['title']}</h1><p>{p['lead']}</p>
  <div class="cta-row"><a class="btn btn--light" href="/contact">Request a quotation <span class="arr">&rarr;</span></a><a class="btn btn--line-light" href="#glance">See the range</a></div>
 </div>
 <div class="phero__art">{getattr(art, p['art'])}</div>
</div>
<div class="wrap"><div class="tiles">{tiles}</div></div></section>

<section class="sec"><div class="wrap two two--top">
 <div class="rv"><p class="num"><i>01</i> Overview</p><h2 class="h2">{p['name']} from CAS Pipefit</h2><hr class="rule"></div>
 <div class="prose rv">{intro}</div>
</div></section>

<section class="sec sec--tint" id="glance" style="scroll-margin-top:90px"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>02</i> At a glance</p><h2 class="h2">Range and specification</h2></div><p>The ranges below are a guide. We check each line against your specification when you send an enquiry.</p></div>
 <div class="rv">{glance}</div>
</div></section>

<section class="sec"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>03</i> Types</p><h2 class="h2">What we {'make' if p['made'] else 'supply'}</h2></div>
 <div class="tcards rv">{types}</div>
</div></section>

<section class="sec sec--tint"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>04</i> Materials</p><h2 class="h2">Grades available</h2></div><p>Open a grade for chemistry, mechanical properties, equivalents and specifications.</p></div>
 <div class="gtiles rv">{grades}</div>
</div></section>

<section class="sec"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>05</i> Standards</p><h2 class="h2">Codes and standards</h2></div>
 <div class="rv">{stds}</div>
 <p class="small rv">We work to the edition and the supplementary requirements named in your specification. {ref}</p>
</div></section>

<section class="sec sec--tint"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>06</i> How we {'make it' if p['made'] else 'supply it'}</p><h2 class="h2">From your drawing to dispatch</h2></div>
 <ol class="osteps osteps--{len(p['make'])} rv">{make}</ol>
</div></section>

<section class="sec"><div class="wrap two two--top">
 <div class="rv"><p class="num"><i>07</i> Enquiry</p><h2 class="h2">What to send us</h2><hr class="rule"><p style="margin-top:24px">The more of this we have, the faster and more accurate your quotation.</p>
  <p class="small" style="margin-top:14px">Detailed catalogues, dimension tables, tolerances and drawings for your item are shared once we have your enquiry. Drawings you send us stay confidential and are used only for your quotation and order. We will sign an NDA on request.</p>
  <div class="cta-row" style="justify-content:flex-start"><a class="btn" href="/contact">Send your enquiry <span class="arr">&rarr;</span></a><a class="btn btn--ghost" href="{b.WA}">WhatsApp</a></div></div>
 <ul class="ticks ticks--2 rv">{chk}</ul>
</div></section>

<section class="sec sec--navy grid-bg"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>08</i> Industries</p><h2 class="h2">Where it is used</h2></div>
 <div class="chips chips--dark rv">{''.join(f'<a class="chip" href="/#industries">{i}</a>' for i in inds)}</div>
</div></section>
{faq(p['faq'])}
<section class="sec sec--tint"><div class="wrap"><div class="sec__head rv"><p class="num"><i>&mdash;</i> More products</p></div><div class="chips rv">{others}</div></div></section>
''' + faq_ld(p['faq']) + '<script type="application/ld+json">' + json.dumps(ld) + '</script>' + b.band(f'Quote for {p["name"].lower()}: send us your list', 'Send your drawing or list with grade, size and quantity. We reply with a technical quotation.') + b.FOOTER

# ---------------- MATERIALS ----------------
def g_ys(g): return int(g['mech'][1].split(' / ')[-1])
def materials_hub(b):
    fams = ''
    for k, (fn, fd) in FAM.items():
        cards = ''.join(f'<a class="gtile" href="/materials/{g["slug"]}"><small>UNS {g["uns"]}</small><b>{g["name"]}</b><span>PREN {g["pren"]} · {g["dens"]:.2f} g/cm³</span></a>' for g in G if g['fam'] == k)
        fams += f'<div class="fam rv"><div><h3>{fn}</h3><p>{fd}</p></div><div class="gtiles">{cards}</div></div>'
    rows = [(f'<a href="/materials/{g["slug"]}">{g["name"]}</a>', g['uns'], g['wnr'], g['pren'], g['mech'][1], g['mech'][0], f'{g["dens"]:.2f}') for g in G]
    cmp = json.dumps({g['slug']: {'n': g['name'], 'uns': g['uns'], 'wnr': g['wnr'], 'pren': g['pren'], 'ys': g['mech'][1], 'ts': g['mech'][0], 'el': g['mech'][2], 'd': g['dens'], 'chem': {e: (mn + '–' + mx if mn and mx else ('≥ ' + mn if mn else '≤ ' + mx)) for e, mn, mx in g['chem']}, 'pipe': g['specs'][0][1]} for g in G})
    opts = ''.join(f'<option value="{g["slug"]}">{g["name"]}</option>' for g in G)
    return b.head('Materials | Stainless, Duplex &amp; Nickel Alloy Grades | CAS Pipefit', 'Grades CAS Pipefit fabricates: SS 304/304L, 316/316L, duplex 2205, super duplex 2507 and S32760, Alloy 625, C276, C22, 400 and 600. Chemistry, properties and specs.', '/materials') + b.header('materials') + phero(b, crumbs((None, 'Materials')), 'Materials',
      'Stainless, duplex and nickel alloy grades', 'Ten grades, each with chemistry, mechanical and physical properties, international equivalents and the ASTM specifications for pipe, fittings, flanges and plate.') + f'''
<section class="sec"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>01</i> Families</p><h2 class="h2">Choose by family</h2></div>
 {fams}
</div></section>
<section class="sec sec--tint"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>02</i> Grade index</p><h2 class="h2">Key properties side by side</h2></div><p>Minimum room-temperature values for annealed pipe. Your mill certificate takes precedence.</p></div>
 <div class="rv">{tbl(['Grade', 'UNS', 'W.Nr.', 'PREN', 'Yield min (MPa)', 'Tensile min (MPa)', 'Density (g/cm³)'], rows, 'tbl tbl--data')}</div>
</div></section>
<section class="sec" id="compare"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>03</i> Compare</p><h2 class="h2">Compare two grades</h2></div>
 <div class="cmp rv"><div class="cmp__sel"><label>Grade A<select id="ga">{opts}</select></label><label>Grade B<select id="gb">{opts}</select></label></div><div id="cmpout"></div></div>
</div></section>
<script>
(function(){{var D={cmp},a=document.getElementById('ga'),b=document.getElementById('gb'),o=document.getElementById('cmpout');b.value='316';a.value='2205';
function r(){{var x=D[a.value],y=D[b.value],rows=[['UNS','uns'],['W.Nr.','wnr'],['PREN','pren'],['Yield min, MPa','ys'],['Tensile min, MPa','ts'],['Elongation min, %','el'],['Density, g/cm³','d'],['Pipe spec','pipe']];
var el={{}};Object.keys(x.chem).concat(Object.keys(y.chem)).forEach(function(k){{el[k]=1}});
var h='<div class="scroll"><table class="tbl tbl--data"><thead><tr><th>Property</th><th>'+x.n+'</th><th>'+y.n+'</th></tr></thead><tbody>';
rows.forEach(function(q){{h+='<tr><td>'+q[0]+'</td><td>'+x[q[1]]+'</td><td>'+y[q[1]]+'</td></tr>'}});
Object.keys(el).forEach(function(k){{h+='<tr><td>'+k+' %</td><td>'+(x.chem[k]||'–')+'</td><td>'+(y.chem[k]||'–')+'</td></tr>'}});
o.innerHTML=h+'</tbody></table></div>'}}a.onchange=b.onchange=r;r()}})();
</script>
''' + b.band('Not sure which grade you need?', 'Tell us the fluid, temperature, pressure and chloride level. We will suggest a grade and quote for it.') + b.FOOTER

def grade_page(b, g):
    fam = FAM[g['fam']][0]
    chem = tbl(['Element', 'Min %', 'Max %'], [(e, mn or '–', mx or '–') for e, mn, mx in g['chem']], 'tbl tbl--data')
    ts, ys, el = g['mech']
    mech = tbl(['Property', 'Minimum'], [('Tensile strength', f'{ts} MPa'), ('Yield strength (0.2 % proof)', f'{ys} MPa'), ('Elongation in 50 mm', f'{el} %')])
    phys = tbl(['Property', 'Value'], [('Density', f'{g["dens"]:.2f} g/cm³'), ('PREN (Cr + 3.3 Mo + 16 N)', g['pren']), ('Typical service temperature', g['temp'])])
    eq = tbl(['System', 'Designation'], [r for r in [('UNS', g['uns']), ('W.Nr. / EN number', g['wnr']), ('EN name', g['en']), ('JIS', g['jis'])] if r[1]])
    prodmap = {'Pipe': '/products/pipes-tubes', 'Tube': '/products/pipes-tubes', 'Fittings': '/products/buttweld-fittings', 'Flanges': '/products/flanges', 'Plate': '/contact'}
    specs = tbl(['Product form', 'Specification', ''], [(f, s, f'<a href="{prodmap[f]}">View &rarr;</a>') for f, s in g['specs']], 'tbl tbl--data')
    apps = ''.join(f'<li>{a}</li>' for a in g['apps'])
    rel = ''.join(f'<a class="gtile" href="/materials/{x["slug"]}"><small>{FAM[x["fam"]][0]}</small><b>{x["name"]}</b><span>PREN {x["pren"]}</span></a>' for x in G if x is not g and x['fam'] == g['fam'])
    spools = ''.join(f'<a class="chip" href="/products/{p["slug"]}">{p["name"]}</a>' for p in PD if p['made'] and not (p['slug'] == 'sfn-data-centre' and g['slug'] not in ('304', '316')))
    gf = g['faq'] + [('Do you supply certificates for this grade?', f'Yes. Every {g["name"]} item is supplied with EN 10204 3.1 inspection certificates and traced by heat number from the mill certificate to the finished spool.')]
    plain = g['name']
    return b.head(f'{plain} Pipe, Fittings &amp; Spools | Chemical Composition &amp; Properties | CAS Pipefit', f'{plain} (UNS {g["uns"]}, W.Nr. {g["wnr"]}): chemical composition, mechanical properties, equivalents and specifications. Spools, pipe, fittings and flanges from CAS Pipefit.', '/materials/' + g['slug']) + b.header('materials') + f'''
<section class="phero grid-bg" style="background-color:#012550"><div class="wrap gh">
 <div>{crumbs(('/materials', 'Materials'), (None, plain))}
  <p class="eyebrow">{fam}</p><h1>{plain}</h1><p>{g['about']}</p>
  <div class="cta-row"><a class="btn btn--light" href="/contact">Request {plain} <span class="arr">&rarr;</span></a></div></div>
 <dl class="sumbox"><div><dt>UNS</dt><dd>{g['uns']}</dd></div><div><dt>W.Nr.</dt><dd>{g['wnr']}</dd></div><div><dt>EN</dt><dd>{g['en']}</dd></div><div><dt>Density</dt><dd>{g['dens']:.2f} g/cm³</dd></div><div><dt>PREN</dt><dd>{g['pren']}</dd></div><div><dt>Yield min</dt><dd>{ys} MPa</dd></div></dl>
</div></section>
<nav class="jump" aria-label="On this page"><div class="wrap"><a href="#chem">Chemistry</a><a href="#mech">Mechanical</a><a href="#phys">Physical</a><a href="#specs">Specifications</a><a href="#weld">Welding</a><a href="#eq">Equivalents</a><a href="#faq">FAQ</a></div></nav>
<section class="sec" id="chem"><div class="wrap two two--top">
 <div class="rv"><p class="num"><i>01</i> Chemistry</p><h2 class="h2">Chemical composition</h2><hr class="rule"><p style="margin-top:24px">Limits per the ASTM pipe specification ({g['specs'][0][1]}). A single value is a maximum unless shown as a minimum.{' Where two values are shown, the first is for the standard grade and the second for the L grade.' if '/' in g['name'] else ''}</p></div>
 <div class="rv">{chem}</div>
</div></section>
<section class="sec sec--tint" id="mech"><div class="wrap two two--top">
 <div class="rv"><p class="num"><i>02</i> Mechanical</p><h2 class="h2">Mechanical properties</h2><hr class="rule"><p style="margin-top:24px">Minimum room-temperature values for annealed pipe. If these figures and your mill certificate differ, the certificate applies.</p></div>
 <div class="rv">{mech}</div>
</div></section>
<section class="sec" id="phys"><div class="wrap two two--top">
 <div class="rv"><p class="num"><i>03</i> Physical</p><h2 class="h2">Physical data</h2><hr class="rule"><p style="margin-top:24px">Use the density in our <a href="/resources/weight-calculator?g={g['slug']}">weight calculator</a> to estimate pipe, tube, bar and plate weights in this grade.</p></div>
 <div class="rv">{phys}</div>
</div></section>
<section class="sec sec--tint" id="specs"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>04</i> Specifications</p><h2 class="h2">Forms we supply, by specification</h2></div>
 <div class="rv">{specs}</div>
 <p class="small rv">Fabricated in this grade:</p><div class="chips rv">{spools}</div>
</div></section>
<section class="sec" id="weld"><div class="wrap two two--top">
 <div class="rv"><p class="num"><i>05</i> Fabrication</p><h2 class="h2">Welding and fabrication</h2><hr class="rule"><p style="margin-top:24px">{g['weld']}</p><p>All welding at CAS Pipefit is carried out to qualified procedures, with inert gas back-purging on stainless, duplex and nickel alloys.</p></div>
 <div class="rv"><h3 class="h3">Where it is used</h3><ul class="ticks">{apps}</ul></div>
</div></section>
<section class="sec sec--tint" id="eq"><div class="wrap two two--top">
 <div class="rv"><p class="num"><i>06</i> Equivalents</p><h2 class="h2">Standards and equivalents</h2><hr class="rule"></div>
 <div class="rv">{eq}</div>
</div></section>
<section class="sec"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>07</i> Related</p><h2 class="h2">Similar grades to consider</h2></div>
 <div class="gtiles rv">{rel}</div><div class="cta-row" style="justify-content:flex-start"><a class="link" href="/materials#compare">Compare grades side by side &rarr;</a></div>
</div></section>
{faq(gf)}{faq_ld(gf)}''' + b.band(f'Get a price for {plain}', 'Pipe, fittings, flanges or fabricated spools, with EN 10204 3.1 certificates.') + b.FOOTER

# ---------------- RESOURCES ----------------
def kgm(od, t, d=8.0): return math.pi * t * (od - t) * d / 1000

def resources_hub(b):
    items = [('/resources/weight-calculator', 'Weight calculator', 'Pipe, tube, bar and plate weights in every grade we work in, with a list you can send us.'),
             ('/resources/pipe-schedules', 'Pipe schedules', 'OD and wall thickness for NPS ⅛" to 48", every schedule from 5S to XXS.'),
             ('/resources/flange-dimensions', 'Flange dimensions', 'ASME B16.5 Class 150 and 300: OD, thickness, bolt circle and bolting.'),
             ('/materials#compare', 'Compare grades', 'Two grades side by side: chemistry, strength, PREN and density.'),
             ('/materials', 'Material data', 'Chemistry, properties and specifications for ten grades.')]
    c = ''.join(f'<a class="card" href="{h}"><h3>{t}</h3><p>{d}</p><span class="more">Open &rarr;</span></a>' for h, t, d in items)
    return b.head('Resources | Pipe Weight Calculator, Schedules &amp; Flange Charts | CAS Pipefit', 'Free engineering tools from CAS Pipefit: pipe, tube, bar and plate weight calculator, pipe schedule chart and ASME B16.5 flange dimensions.', '/resources') + b.header('resources') + phero(b, crumbs((None, 'Resources')), 'Resources', 'Engineering tools and reference charts', 'Calculators and charts we use every day, free to use for your own estimates.') + f'''
<section class="sec"><div class="wrap"><div class="cards cards--3 rv">{c}</div></div></section>''' + b.band('Got a line list to price?', 'Send it to us. We will check sizes and weights and reply with a quotation.') + b.FOOTER

def calc_page(b):
    pipe = [[n, dn, od, {s: w for s, w in sch.items()}] for n, dn, od, sch in PIPE]
    grades = [[g['slug'], g['name'], g['dens']] for g in G]
    data = json.dumps({'pipe': pipe, 'order': SCHED, 'g': grades}, separators=(',', ':'))
    gopts = ''.join(f'<option value="{g["slug"]}">{g["name"]} ({g["dens"]:.2f} g/cm³)</option>' for g in G)
    cols = ['5S', '10S', '40S', '80S', '160']
    rows = []
    for n, dn, od, sch in PIPE[:24]:
        if n in ('1/8', '1/4', '3/8', '3-1/2'): continue
        rows.append([f'{n}"', dn, f'{od:.1f}'] + [f'{kgm(od, sch[c]):.2f}' if c in sch else '–' for c in cols])
    ref = tbl(['NPS', 'DN', 'OD mm'] + [f'Sch {c}' for c in cols], rows, 'tbl tbl--data tbl--num')
    q = [('How is pipe weight calculated?', 'Weight per metre = π × wall × (OD − wall) × density ÷ 1000, with OD and wall in mm and density in g/cm³, giving kg/m. Example, NPS 4 Schedule 10S in SS 304L: π × 3.05 × (114.3 − 3.05) × 8.00 ÷ 1000 = 8.53 kg/m.'),
         ('Why does the actual weight differ?', 'Calculated weights use nominal dimensions. Mill tolerances on OD and wall mean actual weight can differ by a few per cent. Actual weights are confirmed at dispatch.'),
         ('Which density should I use for stainless steel?', '8.00 g/cm³ is standard for 304/304L and 316/316L. Duplex grades are lighter (about 7.8) and nickel alloys heavier (8.4 to 8.9).'),
         ('What do 5S, 10S, 40S and 80S mean?', 'They are the stainless pipe schedules of ASME B36.19M. Up to NPS 10, 40S and 80S match Schedule 40 and 80 of ASME B36.10M.')]
    return b.head('Pipe Weight Calculator | Stainless, Duplex &amp; Nickel Alloy | CAS Pipefit', 'Free pipe, tube, bar and plate weight calculator for stainless steel, duplex and nickel alloys. NPS and schedule or OD x wall, kg/m, lb/ft and totals.', '/resources/weight-calculator') + b.header('resources') + phero(b, crumbs(('/resources', 'Resources'), (None, 'Weight calculator')), 'Resources · Calculator', 'Steel weight calculator for pipe, tube, bar and plate', 'Calculated weights in stainless, duplex and nickel alloy grades. Choose a shape, a grade and a size, then add lines to a list you can copy or send to us.') + f'''
<section class="sec"><div class="wrap"><div class="calc" id="calc">
 <form class="calc__in" onsubmit="return false">
  <fieldset class="seg" id="shape"><legend>Shape</legend>
   <label><input type="radio" name="sh" value="pipe" checked><span>Pipe</span></label><label><input type="radio" name="sh" value="tube"><span>Tube</span></label><label><input type="radio" name="sh" value="round"><span>Round bar</span></label><label><input type="radio" name="sh" value="square"><span>Square bar</span></label><label><input type="radio" name="sh" value="hex"><span>Hex bar</span></label><label><input type="radio" name="sh" value="flat"><span>Flat bar</span></label><label><input type="radio" name="sh" value="plate"><span>Plate / sheet</span></label>
  </fieldset>
  <label>Grade<select id="cg">{gopts}</select></label>
  <div class="f-pipe"><label>Size (NPS)<select id="cn"></select></label><label>Schedule<select id="cs"></select></label></div>
  <div class="f-od"><label><span id="l1">OD (mm)</span><input id="c1" type="number" step="any" min="0" value="60.3"></label><label class="f-t"><span id="l2">Wall (mm)</span><input id="c2" type="number" step="any" min="0" value="3.91"></label></div>
  <div class="f-len"><label><span id="l3">Length (m)</span><input id="cl" type="number" step="any" min="0" value="6"></label><label>Quantity (pcs)<input id="cq" type="number" step="1" min="1" value="1"></label></div>
 </form>
 <div class="calc__out" aria-live="polite">
  <p class="calc__lbl">Total weight</p><p class="calc__big"><span id="rt">–</span> <small>kg</small></p>
  <dl class="calc__dl"><div><dt>Per metre</dt><dd id="rkm">–</dd></div><div><dt>Per foot</dt><dd id="rlf">–</dd></div><div><dt>Per piece</dt><dd id="rpc">–</dd></div><div><dt>Total (lb)</dt><dd id="rlb">–</dd></div><div><dt>ID</dt><dd id="rid">–</dd></div><div><dt>Section area</dt><dd id="rar">–</dd></div></dl>
  <p class="calc__f" id="rf"></p>
  <div class="cta-row" style="justify-content:flex-start"><button class="btn btn--light" id="add" type="button">Add to list</button></div>
 </div>
</div>
<div class="mto" id="mto" hidden>
 <h3 class="h3">Your list</h3>
 <div class="scroll"><table class="tbl tbl--data"><thead><tr><th>Item</th><th>Grade</th><th>Length</th><th>Qty</th><th>kg</th><th></th></tr></thead><tbody id="mtob"></tbody><tfoot><tr><td colspan="4">Total</td><td id="mtot"></td><td></td></tr></tfoot></table></div>
 <div class="cta-row" style="justify-content:flex-start"><a class="btn" id="mwa" href="#" target="_blank" rel="noopener">Send list for quotation on WhatsApp</a><button class="btn btn--ghost" id="mcp" type="button">Copy list</button><button class="link" id="mclr" type="button">Clear</button></div>
</div>
<p class="small">These are calculated from nominal sizes. Mill tolerances mean the delivered weight can differ slightly; we record the real weight on the packing list when your order ships.</p></div></section>

<section class="sec sec--tint"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>01</i> Reference</p><h2 class="h2">Stainless pipe weight, kg per metre</h2></div><p>SS 304/304L and 316/316L (density 8.00 g/cm³), ASME B36.19M stainless schedules. For other grades, multiply by density ÷ 8.00.</p></div>
 <div class="rv">{ref}</div>
 <p class="small"><a href="/resources/pipe-schedules">Full pipe schedule chart, all schedules &rarr;</a></p>
</div></section>
<section class="sec"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>02</i> How to use it</p><h2 class="h2">Five steps</h2></div>
 <ol class="osteps osteps--5 rv"><li><h3>Pick a shape</h3><p>Pipe by NPS and schedule; tube, bar and plate by dimensions.</p></li><li><h3>Pick a grade</h3><p>Density is set from the grade.</p></li><li><h3>Enter the size</h3><p>For pipe choose NPS and schedule, or pick Custom to type OD and wall.</p></li><li><h3>Length and quantity</h3><p>Length per piece in metres; plate length in mm.</p></li><li><h3>Build a list</h3><p>Add lines, then copy or send the list to us for a quotation.</p></li></ol>
</div></section>
{faq(q)}{faq_ld(q)}
<script>window.CALC={data};</script><script src="/assets/calc.js" defer></script>
''' + b.band('Want this priced?', 'Send your list and we will reply with a quotation for pipe, fittings or fabricated spools.') + b.FOOTER

def schedules_page(b):
    s1 = ['5S', '10S', '40S', '80S']
    s2 = ['10', '20', '30', 'STD', '40', '60', 'XS', '80', '100', '120', '140', '160', 'XXS']
    r1 = [[f'{n}"', dn, f'{od:.1f}'] + [f'{sch[c]:.2f}' if c in sch else '' for c in s1] for n, dn, od, sch in PIPE if any(c in sch for c in s1)]
    r2 = [[f'{n}"', dn, f'{od:.1f}'] + [f'{sch[c]:.2f}' if c in sch else '' for c in s2] for n, dn, od, sch in PIPE]
    return b.head('Pipe Schedule Chart | NPS, OD &amp; Wall Thickness (mm) | CAS Pipefit', 'Pipe schedule chart in mm: outside diameter and wall thickness for NPS 1/8 to 48, schedules 5S, 10S, 40S, 80S, 10 to 160, STD, XS and XXS.', '/resources/pipe-schedules') + b.header('resources') + phero(b, crumbs(('/resources', 'Resources'), (None, 'Pipe schedules')), 'Resources · Reference chart', 'Pipe schedule chart', 'Outside diameter and wall thickness in millimetres, per ASME B36.19M (stainless) and ASME B36.10M (welded and seamless wrought steel pipe).') + f'''
<section class="sec"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>01</i> ASME B36.19M</p><h2 class="h2">Stainless steel schedules</h2></div><p>Wall thickness in mm. Blank cells: not listed for that size.</p></div>
 {tbl(['NPS', 'DN', 'OD mm'] + [f'Sch {c}' for c in s1], r1, 'tbl tbl--data tbl--num')}
</div></section>
<section class="sec sec--tint"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>02</i> ASME B36.10M</p><h2 class="h2">All schedules</h2></div><p>Wall thickness in mm. Scroll sideways on small screens.</p></div>
 {tbl(['NPS', 'DN', 'OD mm'] + [c if c in ('STD', 'XS', 'XXS') else f'Sch {c}' for c in s2], r2, 'tbl tbl--data tbl--num tbl--wide')}
 <p class="small">Values from ASME B36.10M and B36.19M as commonly published, for reference. Check the current edition of the standard for design. <a href="/resources/weight-calculator">Calculate weights for any size &rarr;</a></p>
</div></section>''' + b.band('Need pipe or spools in these sizes?', 'Send your sizes, schedules and grades and we will quote.') + b.FOOTER

def flanges_page(b):
    h = ['NPS', 'Flange OD mm', 'Thickness mm', 'Bolt circle mm', 'No. of bolts', 'Bolt size in']
    return b.head('ASME B16.5 Flange Dimensions | Class 150 &amp; 300 (mm) | CAS Pipefit', 'ASME B16.5 flange dimensions in mm for Class 150 and Class 300: outside diameter, thickness, bolt circle diameter, number and size of bolts, NPS 1/2 to 24.', '/resources/flange-dimensions') + b.header('resources') + phero(b, crumbs(('/resources', 'Resources'), (None, 'Flange dimensions')), 'Resources · Reference chart', 'ASME B16.5 flange dimensions', 'Key dimensions for Class 150 and Class 300 flanges, NPS ½" to 24", in millimetres.') + f'''
<section class="sec"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>01</i> Class 150</p><h2 class="h2">ASME B16.5 Class 150</h2></div>
 {tbl(h, [[f'{r[0]}"', r[1], f'{r[2]:.1f}', f'{r[3]:.1f}', r[4], r[5]] for r in FL150], 'tbl tbl--data tbl--num')}
</div></section>
<section class="sec sec--tint"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>02</i> Class 300</p><h2 class="h2">ASME B16.5 Class 300</h2></div>
 {tbl(h, [[f'{r[0]}"', r[1], f'{r[2]:.1f}', f'{r[3]:.1f}', r[4], r[5]] for r in FL300], 'tbl tbl--data tbl--num')}
 <p class="small">Thickness excludes the raised face. Reference values; check the current edition of ASME B16.5 for design. <a href="/products/flanges">Flanges we supply &rarr;</a></p>
</div></section>''' + b.band('Need flanges or flanged spools?', 'Tell us the type, size, class, facing and grade.') + b.FOOTER

def pages(b):
    P = {'products/index.html': lambda: products_hub(b), 'materials/index.html': lambda: materials_hub(b), 'resources/index.html': lambda: resources_hub(b),
         'resources/weight-calculator.html': lambda: calc_page(b), 'resources/pipe-schedules.html': lambda: schedules_page(b), 'resources/flange-dimensions.html': lambda: flanges_page(b)}
    for p in PD: P[f'products/{p["slug"]}.html'] = (lambda p=p: product_page(b, p))
    for g in G: P[f'materials/{g["slug"]}.html'] = (lambda g=g: grade_page(b, g))
    return P
