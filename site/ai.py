"""AI search (2026-12-11): llms.txt, llms-full.txt, AI-crawler robots.txt and Organization schema on the homepage."""
import html, json, os, re
def T(s): return html.unescape(re.sub(r'<[^>]+>', '', s))
BOTS = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'anthropic-ai',
        'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Googlebot', 'Bingbot', 'Applebot', 'Applebot-Extended',
        'meta-externalagent', 'CCBot', 'DuckAssistBot', 'MistralAI-User', 'YouBot']
def run(b, OUT, PD, G):
    S = b.SITE
    prods = [(T(p['name']), p['slug'], T(p['lead'])) for p in PD]
    inds = [(T(a), T(c)) for a, c in b.INDUSTRIES]
    grades = [(T(n), s) for n, s in [('SS 304 / 304L', '304'), ('SS 316 / 316L', '316'), ('Duplex 2205', '2205'), ('Super Duplex 2507', '2507'),
              ('Super Duplex UNS S32760', 's32760'), ('Alloy 625', '625'), ('Alloy C276', 'c276'), ('Alloy C22', 'c22'), ('Alloy 400', '400'), ('Alloy 600', '600')]]
    about = ('CAS Pipefit Pvt. Ltd. is an Indian manufacturer of stainless steel piping spools, headers and manifolds, nozzles, strainers '
             'and prefabricated piping assemblies, fabricated to customer drawings in its own workshop in Umbergaon (Valsad district), Gujarat. '
             'It also supplies flanges, buttweld fittings, stainless steel pipes and tubes and 3-A sanitary fittings, and builds Secondary Fluid '
             'Network (SFN) piping for data centre liquid cooling. Materials include austenitic stainless steel (304/304L, 316/316L), duplex and '
             'super duplex, and nickel alloys. Every dispatch is supplied with EN 10204 3.1 certificates. It serves oil & gas, chemical and '
             'petrochemical, pharmaceutical and biotech, food, dairy and beverage, process industries and EPC contractors, and data centres.')
    L = ['# CAS Pipefit Pvt. Ltd.', '', '> ' + about, '',
         'Contact: phone and WhatsApp +91 90811 13301. Works: Plot No. 65, Survey No. 63/P1/65, Krishna Industrial Park, Sanjan–Umbergaon Road, '
         'Umbergaon, Valsad 396170, Gujarat, India. Head office: 51A, Cutch Castle, 14-B, 2nd Floor, JSS Road, Opera House, Mumbai 400004, India. '
         'GSTIN 24AAJCC0213B2ZJ.', '', '## Products', '']
    L += [f'- [{n}]({S}/products/{s}): {d}' for n, s, d in prods]
    L += ['', '## Materials', ''] + [f'- [{n}]({S}/materials/{s}): chemical composition, mechanical properties, standards' for n, s in grades]
    L += [f'- [Compare grades]({S}/materials#compare)', '', '## Industries', ''] + [f'- {a}: {c}' for a, c in inds]
    L += ['', '## Engineering resources', '',
          f'- [Pipe weight calculator]({S}/resources/weight-calculator): weight of pipe, tube, plate and bar by grade',
          f'- [Pipe schedule chart]({S}/resources/pipe-schedules): ASME B36.10 / B36.19 wall thicknesses',
          f'- [Flange dimensions]({S}/resources/flange-dimensions): ASME B16.5 Class 150 and 300',
          '', '## Company', '', f'- [About CAS Pipefit]({S}/about)', f'- [Industries]({S}/industries)', f'- [Contact and quotations]({S}/contact)',
          '', '## Optional', '', f'- [Full text for AI assistants]({S}/llms-full.txt)', f'- [Sitemap]({S}/sitemap.xml)', '']
    open(os.path.join(OUT, 'llms.txt'), 'w', encoding='utf-8').write('\n'.join(L))
    F = ['# CAS Pipefit Pvt. Ltd. — full reference', '', about, '']
    for p in PD:
        F += [f'## {T(p["name"])}', '', f'URL: {S}/products/{p["slug"]}', '', T(p['lead']), '']
        if p.get('intro'): F += [T(p['intro']) if isinstance(p['intro'], str) else ' '.join(T(x) for x in p['intro']), '']
        if p.get('types'): F += ['Types: ' + '; '.join(T(t[0] if isinstance(t, (list, tuple)) else t) for t in p['types']), '']
        if p.get('standards'): F += ['Standards: ' + '; '.join(T(t[0] if isinstance(t, (list, tuple)) else t) for t in p['standards']), '']
        for q, a in p.get('faq', []): F += [f'Q: {T(q)}', f'A: {T(a)}', '']
    F += ['## Contact', '', 'Phone / WhatsApp: +91 90811 13301', f'Quotations: {S}/contact', '']
    open(os.path.join(OUT, 'llms-full.txt'), 'w', encoding='utf-8').write('\n'.join(F))
    rb = ''.join(f'User-agent: {x}\nAllow: /\n\n' for x in BOTS) + f'User-agent: *\nAllow: /\n\nSitemap: {S}/sitemap.xml\n'
    open(os.path.join(OUT, 'robots.txt'), 'w').write(rb)
    addr = lambda street, city, pc, region: {'@type': 'PostalAddress', 'streetAddress': street, 'addressLocality': city, 'postalCode': pc, 'addressRegion': region, 'addressCountry': 'IN'}
    org = {'@context': 'https://schema.org', '@graph': [
        {'@type': ['Organization', 'Manufacturer'], '@id': S + '/#org', 'name': 'CAS Pipefit Pvt. Ltd.', 'alternateName': ['CAS Pipefit', 'CAS'],
         'url': S + '/', 'logo': S + '/assets/cas-logo.webp', 'description': about, 'slogan': 'Trust is our value. Excellence is our promise.',
         'telephone': '+91-90811-13301', 'taxID': '24AAJCC0213B2ZJ',
         'address': addr('Plot No. 65, Survey No. 63/P1/65, Krishna Industrial Park, Sanjan–Umbergaon Road', 'Umbergaon, Valsad', '396170', 'Gujarat'),
         'location': [{'@type': 'Place', 'name': 'Works, Umbergaon', 'address': addr('Plot No. 65, Survey No. 63/P1/65, Krishna Industrial Park, Sanjan–Umbergaon Road', 'Umbergaon, Valsad', '396170', 'Gujarat')},
                      {'@type': 'Place', 'name': 'Head office, Mumbai', 'address': addr('51A, Cutch Castle, 14-B, 2nd Floor, JSS Road, Opera House', 'Mumbai', '400004', 'Maharashtra')}],
         'contactPoint': {'@type': 'ContactPoint', 'telephone': '+91-90811-13301', 'contactType': 'sales'},
         'knowsAbout': [n for n, _, _ in prods] + [n for n, _ in grades] + ['ASME B16.5', 'ASME B16.9', 'EN 10204 3.1', 'Prefabricated piping assemblies'],
         'makesOffer': [{'@type': 'Offer', 'itemOffered': {'@type': 'Product', 'name': n, 'url': f'{S}/products/{s}', 'description': d}} for n, s, d in prods]},
        {'@type': 'WebSite', '@id': S + '/#site', 'url': S + '/', 'name': 'CAS Pipefit', 'publisher': {'@id': S + '/#org'}, 'inLanguage': 'en-IN'}]}
    tag = '<script type="application/ld+json">' + json.dumps(org, ensure_ascii=False) + '</script>\n<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">\n'
    for f in ['index.html', 'about.html', 'contact.html', os.path.join('about', 'index.html'), os.path.join('contact', 'index.html')]:
        p = os.path.join(OUT, f)
        if os.path.exists(p):
            h = open(p, encoding='utf-8').read()
            if '#org"' not in h: open(p, 'w', encoding='utf-8').write(h.replace('</head>', tag + '</head>', 1))
