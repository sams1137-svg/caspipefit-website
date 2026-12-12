# Large dropdown panels (2026-12-12): grouped columns, a short line under each link and a
# feature box. Wording is our own. Runs over the built HTML and swaps the simple menus.
import os, re
import pdata, extras

PDESC = {
 'sfn-data-centre': 'Coolant spools and manifolds for liquid-cooled data halls',
 'piping-spools': 'Cut, welded and checked to your isometrics',
 'headers-manifolds': 'Branches and connections set to your layout',
 'nozzles': 'Set-on, set-in and long weld neck nozzles',
 'strainers': 'Y, T and basket types that protect your pumps',
 'flanges': 'WN, slip-on, blind, socket weld, threaded, lap joint',
 'buttweld-fittings': 'Elbows, tees, reducers, caps and stub ends',
 'pipes-tubes': 'Seamless and welded, ½" to 48"',
 'sanitary-fittings': 'Clamp and weld-end hygienic fittings',
}
FAMS = [('Austenitic stainless', [('304', 'The everyday austenitic grade'), ('316', 'Molybdenum added for chlorides')]),
        ('Duplex &amp; super duplex', [('2205', 'Twice the strength of 316L'), ('2507', 'Seawater and high-chloride service'), ('s32760', 'Super duplex with Cu and W')]),
        ('Nickel alloys', [('625', 'Heat, pressure and seawater'), ('c276', 'Strong acids and oxidisers'), ('c22', 'Mixed acids, pitting resistance'), ('400', 'Nickel-copper for seawater'), ('600', 'High-temperature oxidation')])]
IDESC = {'oil-gas': 'Sour, chloride and high-pressure lines', 'chemical': 'Acids, solvents and hot service',
         'pharma': 'Clean, documented process piping', 'food': 'Hygienic lines and CIP headers',
         'process-epc': 'Packages built to the EPC spec', 'data-centre': 'SFN loops for liquid cooling'}

def item(href, name, desc):
    return f'<a class="mega__a" href="{href}"><b>{name}</b><small>{desc}</small></a>'

def col(title, items):
    return f'<div class="mega__col"><span class="dd__lbl">{title}</span>{"".join(items)}</div>'

def feat(img, title, text, href, label):
    pic = f'<img src="/assets/{img}" alt="" width="320" height="220" loading="lazy">' if img else ''
    return f'<div class="mega__feat">{pic}<b>{title}</b><p>{text}</p><a class="mega__all" href="{href}">{label} &rarr;</a></div>'

def pren():
    rows = [('304L', 19), ('316L', 24), ('2205', 35), ('2507', 42), ('S32760', 41)]
    bars = ''.join(f'<div class="pren__r"><span>{g}</span><i style="width:{v * 2}%"></i><b>{v}</b></div>' for g, v in rows)
    return (f'<div class="mega__feat mega__feat--pren"><b>Pitting resistance</b><p>Typical PREN (Cr + 3.3Mo + 16N). Higher resists chlorides better.</p>'
            f'<div class="pren">{bars}</div><a class="mega__all" href="/materials#compare">Compare grades &rarr;</a></div>')

def panels():
    P = {p['slug']: p for p in pdata.PRODUCTS}
    order = ['sfn-data-centre'] + [p['slug'] for p in pdata.PRODUCTS if p['slug'] != 'sfn-data-centre']
    made = [s for s in order if P[s]['made']]; sup = [s for s in order if not P[s]['made']]
    pi = lambda s: item('/products/' + s, P[s]['name'], PDESC.get(s, ''))
    prod = col('We fabricate', [pi(s) for s in made]) + col('We supply', [pi(s) for s in sup]) + \
        feat('mega-sfn.webp', 'SFN for data centres', 'Supply and return headers with a valve at every rack, cleaned and capped before dispatch.', '/products/sfn-data-centre', 'See SFN piping')
    import pages2
    GG = {g['slug']: g for g in pages2.G}
    mat = ''.join(col(f, [item('/materials/' + s, GG[s]['name'], d) for s, d in xs]) for f, xs in FAMS) + \
        pren()
    ind_items = [item('/industries#' + s, n, IDESC.get(s, '')) for s, n, *_ in extras.IND]
    ind = col('Industries we serve', ind_items[:3]) + col('&nbsp;', ind_items[3:]) + \
        feat(None, 'Your service, our fabrication', 'Send the line list and service conditions. We reply with a technical quotation.', '/contact', 'Start an enquiry')
    res = col('Charts', [item('/resources/pipe-schedules', 'Pipe schedule chart', 'OD and wall by NPS and schedule'),
                         item('/resources/flange-dimensions', 'Flange dimensions', 'ASME B16.5 at a glance'),
                         item('/resources/flange-dimensions/class-150', 'Class 150 flanges', 'Full chart, then every type'),
                         item('/resources/flange-dimensions/class-300', 'Class 300 flanges', 'Full chart, then every type')]) + \
        col('Tools', [item('/resources/weight-calculator', 'Weight calculator', 'Pipe, tube, bar and plate in kg'),
                      item('/materials#compare', 'Compare grades', 'Grades side by side')]) + \
        feat('mega-geo.webp', 'Shape, size and 3D', 'Every product page has a labelled drawing and a 3D model you can turn.', '/products/flanges#geometry', 'Try the flange model')
    return {'/products': ('Products', prod), '/materials': ('Materials', mat), '/industries': ('Industries', ind), '/resources': ('Resources', res)}

def run(OUT):
    PN = panels()
    for root, _, files in os.walk(OUT):
        for fn in files:
            if not fn.endswith('.html'): continue
            p = os.path.join(root, fn); h = open(p, encoding='utf-8').read(); h0 = h
            for href, (label, body) in PN.items():
                pat = re.compile(r'<div class="dd">(<a href="' + re.escape(href) + r'"[^>]*>' + label + r'</a>)<div class="dd__menu[^"]*">.*?</div></div>', re.S)
                h = pat.sub(lambda m: f'<div class="dd dd--mega">{m.group(1)}<div class="dd__menu mega"><div class="wrap mega__in mega__in--{label.lower()}">{body}</div></div></div>', h, count=1)
            if h != h0: open(p, 'w', encoding='utf-8').write(h)
