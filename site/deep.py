# v9: deep Kaizen-style link chains.
#   Resources -> Flange dimensions -> Class 150 -> Weld neck -> SS 316 weld neck flanges
# Adds type pages for every product (/products/<p>/<type>), grade x type pages for supply
# products (/products/<p>/<type>/<grade>), class pages for flange dimensions, and links
# into them from product, grade, resources and flange-chart pages. Runs before extras.run.
import os, re
from pages2 import tbl, phero, crumbs, FAM

def tslug(n):
    n = re.sub(r'\([^)]*\)', '', n).replace('&amp;', ' ').replace('°', '')
    n = re.sub(r'[^a-z0-9]+', '-', n.lower()).strip('-')
    return {'elbows-90-45': 'elbows'}.get(n, n)

def tname(n):
    return re.sub(r'\s*\([^)]*\)', '', n).strip()

COMBO = {'flanges': 'Flanges', 'buttweld-fittings': 'Fittings', 'pipes-tubes': None}
CLASSES = [('class-150', 'Class 150'), ('class-300', 'Class 300')]
FLH = ['NPS', 'Flange OD mm', 'Thickness mm', 'Bolt circle mm', 'No. of bolts', 'Bolt size in']

def grades_for(p, G):
    s = p['slug']
    if s in ('sanitary-fittings', 'sfn-data-centre'):
        return [g for g in G if g['slug'] in ('304', '316')]
    return list(G)

def form_for(p, t):
    if p['slug'] == 'pipes-tubes':
        return 'Pipe' if 'pipe' in t[0].lower() else 'Tube'
    return COMBO.get(p['slug'])

def spec_of(g, form):
    for f, s in g['specs']:
        if f == form: return s
    return None

def combo_name(p, t, g):
    n = tname(t[0])
    if p['slug'] == 'flanges' and 'blind' not in n.lower():
        n += ' flanges'
    return f'{g["name"]} {n[0].upper() + n[1:]}'

def fl_tables(gd, link=True):
    out = ''
    for (cs, cn), rows in zip(CLASSES, (gd.FL150, gd.FL300)):
        h3 = f'<h3 class="h3" id="{cs}" style="margin-top:28px">ASME B16.5 {cn}</h3>'
        out += h3 + tbl(FLH, [[f'{r[0]}"', r[1], f'{r[2]:.1f}', f'{r[3]:.1f}', r[4], r[5]] for r in rows], 'tbl tbl--data tbl--num')
        if link:
            out += f'<p class="small"><a class="link" href="/resources/flange-dimensions/{cs}">Full {cn} chart and all flange types &rarr;</a></p>'
    return out

def run(b, OUT, PD, G, gd):
    urls = []
    def write(rel, html):
        path = os.path.join(OUT, rel + '.html')
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, 'w', encoding='utf-8').write(html); urls.append('/' + rel)
    GG = {g['slug']: g for g in G}
    FL = next(p for p in PD if p['slug'] == 'flanges')
    fltypes = [t for t in FL['types'] if 'spectacle' not in t[0].lower()]

    # ---- type pages and grade x type pages ----
    for p in PD:
        gl = grades_for(p, G)
        for t in p['types']:
            ts = tslug(t[0]); form = form_for(p, t); tn = tname(t[0])
            base = f'/products/{p["slug"]}/{ts}'
            combo_ok = [g for g in gl if form and spec_of(g, form)]
            if combo_ok:
                gt = ''.join(f'<a class="gtile" href="{base}/{g["slug"]}"><small>{spec_of(g, form)}</small><b>{combo_name(p, t, g)}</b><span>UNS {g["uns"]}</span></a>' for g in combo_ok)
                gnote = 'Open a grade for the specification, chemistry, properties and dimensions of this item in that grade.'
            else:
                gt = ''.join(f'<a class="gtile" href="/materials/{g["slug"]}"><small>{FAM[g["fam"]][0]}</small><b>{g["name"]}</b><span>UNS {g["uns"]}</span></a>' for g in gl)
                gnote = 'Open a grade for chemistry, mechanical properties, equivalents and specifications.'
            dims = ''
            if p['slug'] == 'flanges' and 'spectacle' not in t[0].lower():
                dims = f'''<section class="sec" id="dimensions"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>03</i> Dimensions</p><h2 class="h2">{tn} flange dimensions</h2></div>
 <div class="rv">{fl_tables(gd)}<p class="small">Thickness excludes the raised face. Reference values from ASME B16.5; check the current edition for design.</p></div>
</div></section>'''
            elif p['slug'] in ('pipes-tubes', 'buttweld-fittings', 'piping-spools', 'sfn-data-centre', 'headers-manifolds'):
                dims = '''<section class="sec" id="dimensions"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>03</i> Sizes</p><h2 class="h2">Sizes and wall thickness</h2></div>
 <div class="chips rv"><a class="chip" href="/resources/pipe-schedules">Pipe schedule chart</a><a class="chip" href="/resources/weight-calculator">Pipe weight calculator</a><a class="chip" href="/resources/flange-dimensions">Flange dimensions</a></div>
</div></section>'''
            others = ''.join(f'<a class="chip" href="/products/{p["slug"]}/{tslug(o[0])}">{tname(o[0])}</a>' for o in p['types'] if o is not t)
            glance = tbl(['Item', 'Range'], p['glance'])
            write(f'products/{p["slug"]}/{ts}', b.head(f'{tn} | {p["name"]} | CAS Pipefit'.replace('&amp;', '&').replace('&', '&amp;'), f'{tn}: {t[1]} {p["name"]} from CAS Pipefit to {t[2]}, in stainless steel, duplex and nickel alloys.'[:160], base) + b.header('products')
              + phero(b, crumbs(('/products', 'Products'), (f'/products/{p["slug"]}', p['name']), (None, tn)), p['name'], tn, f'{t[1]} Standard: {t[2]}.',
                      f'<div class="cta-row"><a class="btn btn--light" href="/contact">Request a quotation <span class="arr">&rarr;</span></a><a class="btn btn--line-light" href="#grades">Choose a grade</a></div>') + f'''
<section class="sec sec--tint" id="range"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>01</i> Range</p><h2 class="h2">{p['name']} range</h2></div><p>{tn} is one of the {p['name'].lower()} we {'make' if p['made'] else 'supply'}. <a class="link" href="/products/{p['slug']}">All {p['name'].lower()} &rarr;</a></p></div>
 <div class="rv">{glance}</div>
</div></section>
<section class="sec" id="grades"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>02</i> Grades</p><h2 class="h2">{tn} by grade</h2></div><p>{gnote}</p></div>
 <div class="gtiles rv">{gt}</div>
</div></section>
{dims}
<section class="sec sec--tint"><div class="wrap"><div class="sec__head rv"><p class="num"><i>&mdash;</i> Other types</p><h2 class="h2">More {p['name'].lower()}</h2></div><div class="chips rv">{others}</div></div></section>
''' + b.band(f'Request {tn.lower()}', 'Send the size, class or schedule, grade and quantity. We reply with a technical quotation.') + b.FOOTER)

            for g in combo_ok:
                spec = spec_of(g, form); cn = combo_name(p, t, g)
                chem = tbl(['Element', 'Min %', 'Max %'], [(e, mn or '–', mx or '–') for e, mn, mx in g['chem']], 'tbl tbl--data')
                ts_, ys, el = g['mech']
                mech = tbl(['Property', 'Minimum'], [('Tensile strength', f'{ts_} MPa'), ('Yield strength (0.2 % proof)', f'{ys} MPa'), ('Elongation in 50 mm', f'{el} %'), ('Density', f'{g["dens"]:.2f} g/cm³'), ('PREN', g['pren'])])
                if p['slug'] == 'flanges' and 'spectacle' not in t[0].lower():
                    dsec = f'<div class="rv">{fl_tables(gd)}</div>'
                    dh = 'Dimensions, ASME B16.5'
                elif p['slug'] == 'pipes-tubes' and form == 'Pipe':
                    dsec = f'<div class="chips rv"><a class="chip" href="/resources/pipe-schedules">Pipe schedule chart (OD and wall)</a><a class="chip" href="/resources/weight-calculator?g={g["slug"]}">{g["name"]} weight calculator</a></div>'
                    dh = 'Sizes and weights'
                else:
                    dsec = f'<div class="chips rv"><a class="chip" href="/resources/pipe-schedules">Pipe schedule chart</a><a class="chip" href="/resources/weight-calculator?g={g["slug"]}">{g["name"]} weight calculator</a><a class="chip" href="/resources/flange-dimensions">Flange dimensions</a></div>'
                    dh = 'Sizes'
                same_t = ''.join(f'<a class="chip" href="{base}/{x["slug"]}">{x["name"]}</a>' for x in combo_ok if x is not g)
                same_g = ''.join(f'<a class="chip" href="/products/{p["slug"]}/{tslug(o[0])}/{g["slug"]}">{tname(o[0])}</a>' for o in p['types'] if o is not t and form_for(p, o) and spec_of(g, form_for(p, o)))
                other_p = ''.join(f'<a class="chip" href="/products/{q["slug"]}/{tslug(o[0])}/{g["slug"]}">{combo_name(q, o, g)}</a>' for q in PD if q is not p and q['slug'] in COMBO for o in q['types'][:2] if form_for(q, o) and spec_of(g, form_for(q, o)))
                write(f'products/{p["slug"]}/{ts}/{g["slug"]}', b.head(f'{cn} | {spec} | CAS Pipefit'.replace('&amp;', '&').replace('&', '&amp;'), f'{cn} to {spec} and {t[2]}: chemical composition, mechanical properties and dimensions. Supplied with EN 10204 3.1 certificates by CAS Pipefit.'[:160], f'{base}/{g["slug"]}') + b.header('products')
                  + phero(b, crumbs(('/products', 'Products'), (f'/products/{p["slug"]}', p['name']), (base, tn), (None, g['name'])), f'{p["name"]} · {g["name"]}', cn,
                          f'{t[1]} Made to {spec} and {t[2]}, supplied with EN 10204 3.1 certificates.',
                          f'<div class="cta-row"><a class="btn btn--light" href="/contact">Request {cn} <span class="arr">&rarr;</span></a><a class="btn btn--line-light" href="/materials/{g["slug"]}">{g["name"]} grade data</a></div>') + f'''
<section class="sec"><div class="wrap two two--top">
 <div class="rv"><p class="num"><i>00</i> Summary</p><h2 class="h2">At a glance</h2><hr class="rule"></div>
 <div class="rv">{tbl(['Item', 'Detail'], [('Specification', spec), ('Dimensional standard', t[2]), ('Grade', g['name']), ('UNS', g['uns']), ('W.Nr.', g['wnr']), ('Certificates', 'EN 10204 3.1')])}</div>
</div></section>
<section class="sec sec--tint" id="chem"><div class="wrap two two--top">
 <div class="rv"><p class="num"><i>01</i> Chemistry</p><h2 class="h2">{g['name']} chemical composition</h2><hr class="rule"><p style="margin-top:24px">Limits per {spec}. If these figures and your mill certificate differ, the certificate applies. <a class="link" href="/materials/{g['slug']}">Full {g['name']} data &rarr;</a></p></div>
 <div class="rv">{chem}</div>
</div></section>
<section class="sec" id="mech"><div class="wrap two two--top">
 <div class="rv"><p class="num"><i>02</i> Mechanical</p><h2 class="h2">Mechanical and physical properties</h2><hr class="rule"><p style="margin-top:24px">Minimum room-temperature values for annealed material.</p></div>
 <div class="rv">{mech}</div>
</div></section>
<section class="sec sec--tint" id="dimensions"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>03</i> Dimensions</p><h2 class="h2">{dh}</h2></div>
 {dsec}
</div></section>
<section class="sec"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>04</i> Related</p><h2 class="h2">Related items</h2></div>
 <h3 class="h3">{tn} in other grades</h3><div class="chips rv">{same_t}</div>
 <h3 class="h3" style="margin-top:28px">Other {p['name'].lower()} in {g['name']}</h3><div class="chips rv">{same_g}</div>
 <h3 class="h3" style="margin-top:28px">More in {g['name']}</h3><div class="chips rv">{other_p}<a class="chip" href="/materials/{g['slug']}">{g['name']} grade data</a></div>
</div></section>
''' + b.band(f'Request {cn}', 'Send size, class or schedule and quantity. We reply with a technical quotation and EN 10204 3.1 certificates.') + b.FOOTER)

    # ---- flange class pages ----
    for (cs, cn), rows in zip(CLASSES, (gd.FL150, gd.FL300)):
        other = [c for c in CLASSES if c[0] != cs][0]
        tcards = ''.join(f'<a class="tcard" href="/products/flanges/{tslug(t[0])}#{cs}"><h3>{tname(t[0])} flange, {cn}</h3><p>{t[1]}</p><span>{t[2]} {cn}</span></a>' for t in fltypes)
        gch = ''.join(f'<a class="chip" href="/products/flanges/weld-neck/{g["slug"]}">{g["name"]} weld neck</a>' for g in G)
        write(f'resources/flange-dimensions/{cs}', b.head(f'ASME B16.5 {cn} Flange Dimensions (mm) | CAS Pipefit', f'ASME B16.5 {cn} flange dimensions in mm: outside diameter, thickness, bolt circle, number and size of bolts, NPS 1/2 to 24, with weld neck, slip-on, blind and other types.', f'/resources/flange-dimensions/{cs}') + b.header('resources')
          + phero(b, crumbs(('/resources', 'Resources'), ('/resources/flange-dimensions', 'Flange dimensions'), (None, cn)), 'ASME B16.5', f'{cn} flange dimensions', f'Outside diameter, thickness, bolt circle and bolting for ASME B16.5 {cn} flanges, NPS ½" to 24". Pick a flange type below for that type in every grade.') + f'''
<section class="sec"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>01</i> Chart</p><h2 class="h2">ASME B16.5 {cn}</h2></div><p><a class="link" href="/resources/flange-dimensions/{other[0]}">{other[1]} chart &rarr;</a></p></div>
 {tbl(FLH, [[f'{r[0]}"', r[1], f'{r[2]:.1f}', f'{r[3]:.1f}', r[4], r[5]] for r in rows], 'tbl tbl--data tbl--num')}
 <p class="small">Thickness excludes the raised face. Reference values; check the current edition of ASME B16.5 for design.</p>
</div></section>
<section class="sec sec--tint"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>02</i> Flange types</p><h2 class="h2">{cn} flanges by type</h2></div>
 <div class="tcards rv">{tcards}</div>
</div></section>
<section class="sec"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>03</i> Grades</p><h2 class="h2">{cn} weld neck flanges by grade</h2></div>
 <div class="chips rv">{gch}</div>
</div></section>''' + b.band(f'Need {cn} flanges?', 'Tell us the type, size, facing and grade.') + b.FOOTER)

    # ---- link existing pages into the chains ----
    def edit(rel, fn):
        path = os.path.join(OUT, rel)
        h = open(path, encoding='utf-8').read(); h2 = fn(h)
        assert h2 != h, 'no change: ' + rel
        open(path, 'w', encoding='utf-8').write(h2)

    def prod_edit(p):
        def f(h):
            for t in p['types']:
                a = f'<div class="tcard"><h3>{t[0]}</h3><p>{t[1]}</p><span>{t[2]}</span></div>'
                h = h.replace(a, f'<a class="tcard" href="/products/{p["slug"]}/{tslug(t[0])}"><h3>{t[0]}</h3><p>{t[1]}</p><span>{t[2]} &nbsp;&rarr;</span></a>', 1)
            return h
        return f
    for p in PD:
        edit(f'products/{p["slug"]}.html', prod_edit(p))

    def fl_main(h):
        for cs, cn in CLASSES:
            h = h.replace(f'<h2 class="h2">ASME B16.5 {cn}</h2></div>', f'<h2 class="h2">ASME B16.5 {cn}</h2></div>\n <div class="chips" style="margin-bottom:24px"><a class="chip" href="/resources/flange-dimensions/{cs}">Open {cn} chart</a>' + ''.join(f'<a class="chip" href="/products/flanges/{tslug(t[0])}#{cs}">{tname(t[0])}</a>' for t in fltypes) + '</div>', 1)
        return h
    edit('resources/flange-dimensions.html', fl_main)

    def res_hub(h):
        add = ''.join(f'<a class="card" href="/resources/flange-dimensions/{cs}"><h3>{cn} flange chart</h3><p>ASME B16.5 {cn}: dimensions, then every flange type and grade.</p><span class="more">Open &rarr;</span></a>' for cs, cn in CLASSES)
        return h.replace('<div class="cards cards--3 rv">', '<div class="cards cards--3 rv">', 1).replace('</div></div></section>', add + '</div></div></section>', 1)
    edit('resources/index.html', res_hub)

    for g in G:
        rows = ''
        for p in PD:
            if p['slug'] not in COMBO: continue
            ch = ''.join(f'<a class="chip" href="/products/{p["slug"]}/{tslug(t[0])}/{g["slug"]}">{tname(t[0])}</a>' for t in p['types'] if form_for(p, t) and spec_of(g, form_for(p, t)))
            if ch: rows += f'<h3 class="h3" style="margin-top:24px"><a href="/products/{p["slug"]}">{g["name"]} {p["name"].lower()}</a></h3><div class="chips">{ch}</div>'
        sec = f'''<section class="sec" id="items"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>&mdash;</i> Products</p><h2 class="h2">{g['name']} flanges, fittings and pipe</h2></div>
 <div class="rv">{rows}</div>
</div></section>
'''
        edit(f'materials/{g["slug"]}.html', lambda h, sec=sec: h.replace('<section class="sec" id="weld">', sec + '<section class="sec sec--tint" id="weld">', 1))
    return urls
