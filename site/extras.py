# v8: Industries page, dropdown menus, bigger footer and automatic in-text links.
# Runs after build.py has written the site: extras.run(build_module, OUT)
import os, re

IND = [
 ('oil-gas', 'Oil &amp; Gas', 'Upstream, midstream and refinery piping where chlorides and high pressure demand the right alloy and full traceability. For sour service, materials are selected and certified to NACE MR0175 / ISO 15156 when the project requires it.',
  ['Produced water, seawater and firewater lines', 'Chemical injection and utility headers', 'Strainers protecting pumps and metering skids'],
  ['piping-spools', 'headers-manifolds', 'strainers', 'flanges', 'buttweld-fittings', 'pipes-tubes'], ['2205', '2507', 's32760', '625', '316']),
 ('chemical', 'Chemical &amp; Petrochemical', 'Corrosion-resistant piping for acids, solvents, chlorides and high temperatures, fabricated in stainless steel and nickel alloys.',
  ['Acid and solvent transfer lines', 'Reactor and vessel nozzles', 'Process headers and manifolds'],
  ['piping-spools', 'headers-manifolds', 'nozzles', 'strainers', 'flanges', 'buttweld-fittings', 'pipes-tubes'], ['316', 'c276', 'c22', '625', '400', '600', '2205']),
 ('pharma', 'Pharmaceutical &amp; Biotech', 'Clean, documented stainless piping for process, utility and purified water systems, built to approved drawings. SS 316L is used for product-contact lines; SS 304L for utilities.',
  ['Process and utility spools', 'Purified water and clean steam lines', 'Hygienic fittings and orbital-welded tube'],
  ['piping-spools', 'headers-manifolds', 'nozzles', 'pipes-tubes', 'sanitary-fittings'], ['316', '304', 'c22']),
 ('food', 'Food, Dairy &amp; Beverage', 'Hygienic stainless piping and 3-A sanitary fittings that are smooth, cleanable and easy to maintain.',
  ['Milk, juice and product transfer lines', 'CIP supply and return headers', 'Sanitary bends, tees and ferrules'],
  ['piping-spools', 'headers-manifolds', 'pipes-tubes', 'sanitary-fittings'], ['304', '316']),
 ('process-epc', 'Process Industries &amp; EPC', 'Prefabricated spools and assemblies that cut site welding and keep EPC schedules on track, delivered to your line list.',
  ['Spool packages to isometrics and line lists', 'Headers, nozzles and strainers in one order', 'Pipes, flanges and fittings to complete the package'],
  ['piping-spools', 'headers-manifolds', 'nozzles', 'strainers', 'flanges', 'buttweld-fittings', 'pipes-tubes'], ['304', '316', '2205', '625']),
 ('data-centre', 'Data Centre Cooling', 'Secondary Fluid Network (SFN) spools, headers, manifolds and skids in stainless steel for liquid-cooled data halls.',
  ['SFN supply and return headers', 'Spools between CDUs, rows and racks', 'Prefabricated SFN skids'],
  ['sfn-data-centre', 'piping-spools', 'headers-manifolds', 'pipes-tubes'], ['304', '316']),
]
CHIPMAP = {'Oil &amp; Gas': 'oil-gas', 'Chemical &amp; Petrochemical': 'chemical', 'Pharmaceutical': 'pharma', 'Food &amp; Dairy': 'food', 'Process &amp; EPC': 'process-epc', 'Data Centre Cooling': 'data-centre'}

RES = [('/resources/weight-calculator', 'Weight calculator'), ('/resources/pipe-schedules', 'Pipe schedule chart'), ('/resources/flange-dimensions', 'Flange dimensions'), ('/materials#compare', 'Compare grades')]

def industries_page(b, PD, G):
    P = {p['slug']: p for p in PD}; GG = {g['slug']: g for g in G}
    jump = ''.join(f'<a href="#{s}">{n}</a>' for s, n, *_ in IND)
    secs = ''
    for k, (s, n, d, uses, prods, grades) in enumerate(IND):
        pl = ''.join(f'<a class="chip" href="/products/{x}">{P[x]["name"]}</a>' for x in prods)
        gl = ''.join(f'<a class="chip" href="/materials/{x}">{GG[x]["name"]}</a>' for x in grades)
        ul = ''.join(f'<li>{u}</li>' for u in uses)
        secs += f'''<section class="sec{' sec--tint' if k % 2 else ''}" id="{s}"><div class="wrap two two--top">
 <div class="rv"><p class="num"><i>{k+1:02d}</i> Industry</p><h2 class="h2">{n}</h2><hr class="rule"><p style="margin-top:24px">{d}</p><ul class="ticks">{ul}</ul></div>
 <div class="rv"><h3 class="h3">Products for {n.lower()}</h3><div class="chips">{pl}</div><h3 class="h3" style="margin-top:36px">Typical grades</h3><div class="chips">{gl}</div>
 <p class="small" style="margin-top:28px"><a class="link" href="/contact">Discuss your {n.lower()} project &rarr;</a></p></div>
</div></section>'''
    return b.head('Industries | Piping Spools for Oil &amp; Gas, Chemical, Pharma, Food &amp; Data Centres | CAS Pipefit', 'CAS Pipefit supplies piping spools, headers, nozzles, strainers, flanges, fittings, pipes and tubes to oil & gas, chemical, pharmaceutical, food, EPC and data centre projects.', '/industries') + b.header('industries') + f'''<section class="phero grid-bg" style="background-color:#002569"><div class="wrap">
 <div class="crumbs"><a href="/">Home</a> &nbsp;/&nbsp; Industries</div><p class="eyebrow">Industries</p><h1>Serving every industry that runs on pipe</h1>
 <p>The same fabrication discipline, applied to the service conditions of each sector. Pick your industry to see the products and grades we supply for it.</p>
</div></section>
<nav class="jump" aria-label="Industries"><div class="wrap">{jump}</div></nav>
{secs}''' + b.band('Tell us about your project', 'Share the service, grade and line list. We will reply with a technical quotation.') + b.FOOTER

def menus(PD, G):
    prod = ''.join(f'<a href="/products/{p["slug"]}">{p["name"]}</a>' for p in PD)
    fams = [('Austenitic stainless', ['304', '316']), ('Duplex &amp; super duplex', ['2205', '2507', 's32760']), ('Nickel alloys', ['625', 'c276', 'c22', '400', '600'])]
    GG = {g['slug']: g for g in G}
    mat = ''.join(f'<span class="dd__lbl">{f}</span>' + ''.join(f'<a href="/materials/{x}">{GG[x]["name"]}</a>' for x in xs) for f, xs in fams) + '<a class="dd__all" href="/materials#compare">Compare grades &rarr;</a>'
    ind = ''.join(f'<a href="/industries#{s}">{n}</a>' for s, n, *_ in IND)
    res = ''.join(f'<a href="{h}">{t}</a>' for h, t in RES)
    return prod, mat, ind, res

def dd(href, label, menu, cur, wide=False):
    c = ' aria-current="page"' if cur else ''
    return f'<div class="dd"><a href="{href}"{c}>{label}</a><div class="dd__menu{" dd__menu--wide" if wide else ""}">{menu}</div></div>'

def footer_cols(PD, G):
    mats = ''.join(f'\n    <li><a href="/materials/{g["slug"]}">{g["name"]}</a></li>' for g in G)
    res = ''.join(f'\n    <li><a href="{h}">{t}</a></li>' for h, t in RES)
    comp = '\n    <li><a href="/about">About CAS Pipefit</a></li>\n    <li><a href="/industries">Industries</a></li>\n    <li><a href="/#quality">Quality</a></li>\n    <li><a href="/#how-we-work">How we work</a></li>\n    <li><a href="/contact">Contact</a></li>'
    return f'<h4>Company</h4>\n   <ul>{comp}\n   </ul>\n  </div>\n  <div>\n   <h4>Materials</h4>\n   <ul>{mats}\n   </ul>\n  </div>\n  <div>\n   <h4>Resources</h4>\n   <ul>{res}\n   </ul>'

# ---- automatic in-text links ----
def T(words, url, ci=False):
    return [(w, url, ci) for w in words]
TERMS = (T(['Super Duplex 2507', 'super duplex 2507', 'SS 2507', '2507'], '/materials/2507') + T(['UNS S32760', 'S32760'], '/materials/s32760') +
 T(['Duplex 2205', 'duplex 2205', '2205'], '/materials/2205') + T(['SS 316L', 'SS 316 / 316L', '316 / 316L', '316L'], '/materials/316') + T(['SS 304L', 'SS 304 / 304L', '304 / 304L', '304L'], '/materials/304') +
 T(['Alloy 625', 'Alloy C276', 'Alloy C22', 'Alloy 400', 'Alloy 600'], None) +
 T(['nickel alloys', 'nickel alloy'], '/materials', True) + T(['super duplex'], '/materials/2507', True) + T(['stainless steel grades', 'grades'], '/materials') +
 T(['piping spools', 'piping spool', 'spools'], '/products/piping-spools', True) + T(['headers and manifolds', 'headers'], '/products/headers-manifolds', True) +
 T(['nozzles'], '/products/nozzles', True) + T(['strainers'], '/products/strainers', True) + T(['buttweld fittings'], '/products/buttweld-fittings', True) +
 T(['flanges', 'flange'], '/products/flanges', True) + T(['pipes and tubes', 'pipes &amp; tubes', 'pipe and tube'], '/products/pipes-tubes', True) +
 T(['3-A sanitary fittings', 'sanitary fittings'], '/products/sanitary-fittings', True) + T(['Secondary Fluid Network', 'SFN'], '/products/sfn-data-centre') +
 T(['ASME B16.5'], '/resources/flange-dimensions') + T(['ASME B36.19M', 'ASME B36.10M', 'B36.19M', 'B36.10M'], '/resources/pipe-schedules') +
 T(['weight calculator', 'pipe weight'], '/resources/weight-calculator', True) + T(['EN 10204 3.1'], '/#quality') + T(['linear checking'], '/#quality', True) +
 T(['oil &amp; gas', 'oil and gas'], '/industries#oil-gas', True) + T(['petrochemical'], '/industries#chemical', True) + T(['pharmaceutical'], '/industries#pharma', True) +
 T(['food, dairy', 'dairy'], '/industries#food', True) + T(['EPC'], '/industries#process-epc') + T(['data centre'], '/industries#data-centre', True) +
 T(['About Us'], '/about'))
TERMS = [(w, u or '/materials/' + w.split()[-1].lower(), ci) for w, u, ci in TERMS]
SKIPT = {'a', 'h1', 'h2', 'h3', 'h4', 'button', 'summary', 'label', 'option', 'select', 'script', 'style', 'svg', 'th', 'dt', 'title', 'textarea', 'legend', 'small', 'b', 'strong'}
SKIPC = ('ticker', 'crumbs', 'tiles', 'sumbox', 'nlist', 'num', 'eyebrow', 'cas-step', 'dd', 'calc', 'trust', 'flow', 'stat', 'ws__card', 'band__note', 'cta-row', 'jump', 'quote')
VOID = {'br', 'img', 'input', 'hr', 'meta', 'link', 'source', 'wbr', 'col'}
MAXL = 14
def autolink(html, self_path):
    i0 = html.find('<main'); i1 = html.find('</main>')
    if i0 < 0: return html
    body = html[i0:i1]
    toks = re.split(r'(<[^>]+>)', body)
    stack = []; skip = 0; used = set(); n = 0
    pats = [(re.compile(r'(?<![\w/#.-])' + re.escape(w) + r'(?![\w-])', re.I if ci else 0), u) for w, u, ci in TERMS if u.split('#')[0] != self_path]
    for k, t in enumerate(toks):
        if t.startswith('<'):
            m = re.match(r'<(/?)([a-zA-Z0-9]+)', t)
            if not m or t.startswith('<!') : continue
            name = m.group(2).lower()
            if m.group(1):
                while stack:
                    nm, sk = stack.pop(); skip -= sk
                    if nm == name: break
            elif name not in VOID and not t.endswith('/>'):
                cls = re.search(r'class="([^"]*)"', t)
                sk = 1 if (name in SKIPT or (cls and any(c in cls.group(1) for c in SKIPC))) else 0
                stack.append((name, sk)); skip += sk
            continue
        if skip or not t.strip() or n >= MAXL: continue
        for p, u in pats:
            if u in used or n >= MAXL: continue
            mm = p.search(t)
            if mm:
                t = t[:mm.start()] + f'<a class="il" href="{u}">{mm.group(0)}</a>' + t[mm.end():]
                used.add(u); n += 1
                # re-split so later terms don't match inside the new tag
                parts = re.split(r'(<a class="il"[^>]*>.*?</a>)', t)
                for q, u2 in pats:
                    if u2 in used or n >= MAXL: continue
                    for j in range(0, len(parts), 2):
                        m2 = q.search(parts[j])
                        if m2:
                            parts[j] = parts[j][:m2.start()] + f'<a class="il" href="{u2}">{m2.group(0)}</a>' + parts[j][m2.end():]
                            used.add(u2); n += 1; break
                t = ''.join(parts)
                break
        toks[k] = t
    return html[:i0] + ''.join(toks) + html[i1:]

def run(b, OUT, PD, G):
    open(os.path.join(OUT, 'industries.html'), 'w', encoding='utf-8').write(industries_page(b, PD, G))
    prod, mat, ind, res = menus(PD, G)
    fcols = footer_cols(PD, G)
    for root, _, files in os.walk(OUT):
        for fn in files:
            if not fn.endswith('.html'): continue
            path = os.path.join(root, fn)
            rel = '/' + os.path.relpath(path, OUT).replace('index.html', '').replace('.html', '').rstrip('/')
            rel = rel if rel != '' else '/'
            h = open(path, encoding='utf-8').read()
            a, z = h.index('<nav class="nav"'), h.index('</nav>')
            nav = h[a:z]
            nav = re.sub(r'<a href="/materials"( aria-current="page")?>Materials</a>', lambda m: dd('/materials', 'Materials', mat, m.group(1), True), nav, count=1)
            nav = re.sub(r'<a href="/#industries"( aria-current="page")?>Industries</a>', lambda m: dd('/industries', 'Industries', ind, rel == '/industries'), nav, count=1)
            nav = re.sub(r'<a href="/resources"( aria-current="page")?>Resources</a>', lambda m: dd('/resources', 'Resources', res, m.group(1)), nav, count=1)
            h = h[:a] + nav + h[z:]
            i = h.index('<h4>Company</h4>'); j = h.index('</ul>', i)
            h = h[:i] + fcols + h[j + len('</ul>'):]
            h = re.sub(r'<a class="chip" href="/#industries">([^<]+)</a>', lambda m: f'<a class="chip" href="/industries#{CHIPMAP.get(m.group(1), "")}">{m.group(1)}</a>', h)
            if rel == '/':
                sl = [s for s, *_ in IND]
                h = re.sub(r'<li><span class="n">(\d\d)</span><h3>([^<]+)</h3>', lambda m: f'<li><span class="n">{m.group(1)}</span><h3><a href="/industries#{sl[int(m.group(1)) - 1]}">{m.group(2)}</a></h3>', h)
                h = h.replace('<p>The same fabrication discipline, applied to the service conditions of each sector.</p>', '<p>The same fabrication discipline, applied to the service conditions of each sector. <a class="link" style="color:#fff" href="/industries">All industries &rarr;</a></p>', 1)
            h = autolink(h, rel)
            open(path, 'w', encoding='utf-8').write(h)
    sm = os.path.join(OUT, 'sitemap.xml'); s = open(sm).read()
    open(sm, 'w').write(s.replace('</urlset>', f'<url><loc>{b.SITE}/industries</loc></url></urlset>'))
