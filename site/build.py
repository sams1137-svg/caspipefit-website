import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import art

OUT = sys.argv[1] if len(sys.argv) > 1 else 'dist'
PHONE = '+91 90811 13301'
TEL = '+919081113301'
WA = 'https://wa.me/919081113301'
SITE = 'https://www.caspipefit.com'

ICON = {
 'check': '<svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg>',
 'doc': '<svg viewBox="0 0 24 24"><path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 12h6M9 16h6"/></svg>',
 'ruler': '<svg viewBox="0 0 24 24"><path d="M3 17 17 3l4 4L7 21z"/><path d="m7 13 2 2m1-5 2 2m1-5 2 2"/></svg>',
 'shield': '<svg viewBox="0 0 24 24"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/></svg>',
 'pin': '<svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 'clock': '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
}

def head(title, desc, path):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE}/assets/cas-logo.webp">
<meta name="theme-color" content="#002569">
<link rel="icon" href="/assets/favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,600&family=Inter:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v=16">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

def header(active):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == active else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    return f'''<div class="topbar"><div class="wrap topbar__in">
 <div class="topbar__l"><a href="tel:{TEL}">{PHONE}</a><a href="{WA}">WhatsApp</a><a href="/resources/weight-calculator">Weight calculator</a><span class="hide-s">Umbergaon, Gujarat, India</span></div>
 <div class="topbar__r"><span class="topbar__tag">Trust is our value. Excellence is our promise.</span></div>
</div></div>
<header class="hdr"><div class="wrap hdr__in">
 <a class="brand" href="/" aria-label="CAS Pipefit home"><img src="/assets/cas-logo.webp" alt="CAS Pipefit logo" width="420" height="143"><span class="brand__name">CAS Pipefit<small>Pvt. Ltd.</small></span></a>
 <button class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
 <nav class="nav" id="nav" aria-label="Main">
  {a('/products', 'Products', 'products')}
  {a('/materials', 'Materials', 'materials')}
  {a('/#industries', 'Industries', 'industries')}
  {a('/resources', 'Resources', 'resources')}
  <div class="dd">{a('/about', 'Company', 'about')}<div class="dd__menu"><a href="/about">About CAS Pipefit</a><a href="/#quality">Quality</a><a href="/#how-we-work">How we work</a><a href="/blog">Blog</a><a href="/contact">Contact</a></div></div>
  {a('/contact', 'Contact', 'contact')}
  {a('/blog', 'Blog', 'blog')}
  <a class="btn" href="/contact">Request a quotation <span class="arr">&rarr;</span></a>
 </nav>
</div></header>
<main id="main">
'''

FOOTER = f'''</main>
<footer class="ftr"><div class="wrap">
 <div class="ftr__grid">
  <div>
   <img src="/assets/cas-logo.webp" alt="CAS Pipefit" width="420" height="143">
   <p class="ftr__tag">Trust is our value. Excellence is our promise.</p>
   <p>Stainless steel piping spools, headers and engineered piping assemblies, made in Umbergaon, Gujarat.</p>
  </div>
  <div>
   <h4>Products</h4>
   <ul>
    <li><a href="/products/piping-spools">Piping Spools</a></li>
    <li><a href="/products/headers-manifolds">Headers &amp; Manifolds</a></li>
    <li><a href="/products/nozzles">Nozzles</a></li>
    <li><a href="/products/strainers">Strainers</a></li>
    <li><a href="/products/flanges">Flanges</a></li>
    <li><a href="/products/buttweld-fittings">Buttweld Fittings</a></li>
    <li><a href="/products/pipes-tubes">Pipes &amp; Tubes</a></li>
    <li><a href="/products/sfn-data-centre">SFN &amp; Data Centre</a></li>
   </ul>
  </div>
  <div>
   <h4>Company</h4>
   <ul>
    <li><a href="/about">About CAS Pipefit</a></li>
    <li><a href="/materials">Materials</a></li>
    <li><a href="/resources/weight-calculator">Weight calculator</a></li>
    <li><a href="/resources/pipe-schedules">Pipe schedules</a></li>
    <li><a href="/#quality">Quality</a></li>
    <li><a href="/#how-we-work">How we work</a></li>
    <li><a href="/contact">Contact</a></li>
   </ul>
  </div>
  <div>
   <h4>Contact</h4>
   <address>
    <strong style="color:#fff">Works</strong><br>Plot No. 65, Survey No. 63/P1/65, Krishna Industrial Park, Sanjan–Umbergaon Road, Umbergaon, Valsad 396170, Gujarat<br><br>
    <strong style="color:#fff">Head office</strong><br>51A, Cutch Castle, 14-B, 2nd Floor, JSS Road, Opera House, Mumbai 400004<br><br>
    <a href="tel:{TEL}">{PHONE}</a> · <a href="{WA}">WhatsApp</a>
   </address>
  </div>
 </div>
 <div class="ftr__bot"><span>© 2026 CAS Pipefit Pvt. Ltd. · GSTIN 24AAJCC0213B2ZJ</span><span><a href="/privacy-policy">Privacy Policy</a> · <a href="/terms">Terms of Use</a> · Product drawings on this site are illustrations.</span></div>
</div></footer>
<script src="/assets/site.js?v=7" defer></script>
</body>
</html>
'''

def trust_item(icon, title, sub, href=None):
    inner = f'{ICON[icon]}<span>{title}<small>{sub}</small></span>'
    return f'<a href="{href}">{inner}</a>' if href else f'<div>{inner}</div>'

PRODUCTS = [
 ('spools', 'Piping Spools', art.SPOOL, 'Custom-fabricated spools built to your approved drawings, ready for site fit-up.', ['SS 304/316L', 'Duplex', 'Nickel alloys']),
 ('headers', 'Headers & Manifolds', art.HEADER, 'Distribution headers with branches, nozzles and connections laid out to your flow requirements.', ['Process', 'Utility', 'SFN']),
 ('nozzles', 'Nozzles', art.NOZZLE, 'Engineered nozzles for vessels, tanks and equipment, fabricated to the specified standard.', ['Set-on', 'Set-in', 'Flanged']),
 ('strainers', 'Strainers', art.STRAINER, 'Industrial strainers that protect pumps, valves and equipment downstream.', ['Y-type', 'T-type', 'Basket']),
 ('flanges', 'Flanges & Buttweld Fittings', art.FLANGE, 'Flanges, elbows, tees and reducers in stainless, duplex and nickel alloy grades.', ['Flanges', 'Elbows', 'Tees']),
 ('sfn', 'SFN & Data Centre Piping', art.SFN, 'Prefabricated stainless piping, headers and skids for data centre liquid cooling.', ['Spools', 'Manifolds', 'Skids']),
]

SLUGMAP = {'spools': 'piping-spools', 'headers': 'headers-manifolds', 'flanges': 'flanges', 'sfn': 'sfn-data-centre'}

def pcard(slug, name, svg, text, tags, href=None):
    lis = ''.join(f'<li>{t}</li>' for t in tags)
    return f'''<a class="pcard" href="{href or '/products/' + SLUGMAP.get(slug, slug)}">
 <div class="pcard__img">{svg}</div>
 <div class="pcard__body"><h3>{name} <span>&rarr;</span></h3><p>{text}</p><ul>{lis}</ul></div>
</a>'''

MATERIALS = [
 ('Austenitic stainless steel', '304 / 304L, 316 / 316L', 'Pharmaceutical, food, water and general process piping'),
 ('Duplex stainless steel', '2205 (UNS S31803 / S32205)', 'Chloride service, oil &amp; gas and chemical plants'),
 ('Super duplex stainless steel', '2507 (UNS S32750), UNS S32760', 'Seawater, offshore and highly corrosive duty'),
 ('Nickel alloys', 'Alloy 600, 625, 400, C276, C22', 'Aggressive chemicals and high-temperature service'),
]

def mat_table():
    rows = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in MATERIALS)
    return f'<table class="tbl tbl--4"><thead><tr><th>Family</th><th>Grades</th><th>Typical service</th></tr></thead><tbody>{rows}</tbody></table>'

CHIPS = ['SS 304L', 'SS 316L', 'Duplex 2205', 'Super Duplex 2507', 'Alloy 625', 'Alloy C276', 'Alloy 400', 'Alloy C22']

CHIPMAP = {'SS 304L': '304', 'SS 316L': '316', 'Duplex 2205': '2205', 'Super Duplex 2507': '2507', 'Alloy 625': '625', 'Alloy C276': 'c276', 'Alloy 400': '400', 'Alloy C22': 'c22'}

INDUSTRIES = [
 ('Oil &amp; Gas', 'Spools, headers and strainers in duplex and super duplex for demanding hydrocarbon service.'),
 ('Chemical &amp; Petrochemical', 'Corrosion-resistant piping in stainless and nickel alloys for aggressive media.'),
 ('Pharmaceutical &amp; Biotech', 'Clean stainless piping and assemblies built to approved drawings and documented.'),
 ('Food, Dairy &amp; Beverage', 'Stainless piping and 3-A sanitary fittings for hygienic process lines.'),
 ('Process Industries &amp; EPC', 'Prefabricated assemblies that cut site fabrication and keep projects on schedule.'),
 ('Data Centre Cooling', 'Secondary Fluid Network spools, headers, manifolds and skids for liquid cooling.'),
]

def steps_circle():
    # the "How we work" circular section already approved for the homepage
    return '''<div class="cas-steps">
 <div class="cas-steps__grid">
  <div class="cas-steps__circle" aria-hidden="true">
   <svg viewBox="0 0 440 440">
    <circle cx="220" cy="220" r="200" fill="none" stroke="#E3E1E0" stroke-width="1"/>
    <circle cx="220" cy="220" r="160" fill="none" stroke="#E3E1E0" stroke-width="1" stroke-dasharray="2 6"/>
    <circle class="arc" cx="220" cy="220" r="200" fill="none" stroke="#002569" stroke-width="1.5" transform="rotate(-135 220 220)"/>
    <g class="chev" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
     <path d="M216 14 L224 20 L216 26" stroke="#002569"/><path d="M414 216 L420 224 L426 216" stroke="#002569"/>
     <path d="M224 414 L216 420 L224 426" stroke="#002569"/><path d="M14 224 L20 216 L26 224" stroke="#93908B"/>
    </g>
    <g font-family="Cormorant Garamond, Georgia, serif" font-weight="700" font-size="19" fill="#002569" text-anchor="middle">
     <g class="node n1"><circle cx="78.6" cy="78.6" r="22" fill="#fff" stroke="#002569" stroke-width="1.5"/><text x="78.6" y="85">01</text></g>
     <g class="node n2"><circle cx="361.4" cy="78.6" r="22" fill="#fff" stroke="#002569" stroke-width="1.5"/><text x="361.4" y="85">02</text></g>
     <g class="node n3"><circle cx="361.4" cy="361.4" r="22" fill="#fff" stroke="#002569" stroke-width="1.5"/><text x="361.4" y="368">03</text></g>
     <g class="node n4"><circle cx="78.6" cy="361.4" r="22" fill="#002569" stroke="#002569" stroke-width="1.5"/><text x="78.6" y="368" fill="#fff">04</text></g>
    </g>
   </svg>
   <div class="cas-steps__centre"><div class="cas-steps__big">4</div><div class="cas-steps__small">Steps</div><div class="cas-steps__flow">enquiry &rarr; dispatch</div></div>
  </div>
  <ol class="cas-steps__list">
   <li class="cas-step"><div class="cas-step__num">01</div><span class="cas-step__bar"></span><h3 class="cas-step__h">Share your requirement</h3><p class="cas-step__p">Material grade, size, standard and quantity, through our enquiry form, email or WhatsApp.</p></li>
   <li class="cas-step"><div class="cas-step__num">02</div><span class="cas-step__bar"></span><h3 class="cas-step__h">Technical quotation</h3><p class="cas-step__p">A clear offer confirming specification, scope of supply and test certification.</p></li>
   <li class="cas-step"><div class="cas-step__num">03</div><span class="cas-step__bar"></span><h3 class="cas-step__h">Fabrication &amp; testing</h3><p class="cas-step__p">Fabricated at our Umbergaon facility to the specified standard and tested against it.</p></li>
   <li class="cas-step"><div class="cas-step__num">04</div><span class="cas-step__bar"></span><h3 class="cas-step__h">Dispatch with documents</h3><p class="cas-step__p">Delivered with EN 10204 3.1 certificates and complete documentation.</p></li>
  </ol>
 </div>
</div>'''

def band(title, text, note=True):
    n = '<p class="band__note">Send a drawing or line list · We reply with a technical quotation</p>' if note else ''
    return f'''<section class="band grid-bg" style="background-color:#002569"><div class="wrap">
 <h2>{title}</h2><p>{text}</p>
 <div class="cta-row"><a class="btn btn--light" href="/contact">Request a quotation <span class="arr">&rarr;</span></a><a class="btn btn--line-light" href="{WA}">WhatsApp us</a></div>
 {n}
</div></section>'''

# ---------------- HOME ----------------
def home():
    ticker_items = ''.join(f'<span>{x}</span>' for x in ['SS 304 / 304L', 'SS 316 / 316L', 'Duplex 2205', 'Super Duplex 2507', 'UNS S32760', 'Alloy 600', 'Alloy 625', 'Alloy 400', 'Alloy C276', 'Alloy C22', '½" to 48" pipe sizes', 'Manual &amp; orbital TIG'])
    trust = ''.join([
        trust_item('doc', 'EN 10204 3.1', 'Certificates with every dispatch', '/#quality'),
        trust_item('ruler', 'Linear checking', 'Dimensions verified to drawing', '/#quality'),
        trust_item('clock', '40+ years', 'Collective industry experience', '/about'),
        trust_item('pin', 'Made in Umbergaon', 'Valsad, Gujarat, India', '/contact'),
    ])
    pcards = ''.join(pcard(*p) for p in PRODUCTS)
    inds = ''.join(f'<li><span class="n">{i+1:02d}</span><h3>{a}</h3><p>{b}</p><span class="ar">&rarr;</span></li>' for i, (a, b) in enumerate(INDUSTRIES))
    chips = ''.join(f'<a class="chip" href="/materials/{CHIPMAP[c]}">{c}</a>' for c in CHIPS)
    return head('CAS Pipefit | Stainless Steel Piping Spools &amp; Fabrication, India',
                'CAS Pipefit manufactures stainless steel piping spools, headers, nozzles, strainers and prefabricated piping assemblies in Umbergaon, Gujarat, for every industry.', '/') + header('home') + f'''
<section class="khero">
 <div class="khero__bg"></div>
 <div class="khero__art">{art.HERO}</div>
 <div class="wrap khero__in">
  <p class="eyebrow khero__tag">Trust is our value · Excellence is our promise</p>
  <h1>Built on experience. <em>Driven by engineering.</em> Defined by precision.</h1>
  <p class="lead">CAS Pipefit turns your drawings into inspection-ready piping spools, headers and assemblies in stainless steel, duplex and nickel alloys, for oil &amp; gas, chemical, pharmaceutical, food and data centre projects.</p>
  <div class="hero__cta"><a class="btn btn--light" href="/contact">Request a quotation <span class="arr">&rarr;</span></a><a class="link" href="/products">Explore products</a></div>
  <div class="ticker" aria-label="Grades we work with"><span class="ticker__lbl">Grades · fully documented</span><div class="ticker__track">{ticker_items}{ticker_items}</div></div>
  <div class="trust">{trust}</div>
 </div>
</section>

<section class="sec" id="products"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>01</i> Portfolio</p><h2 class="h2">Piping products, made to your drawing</h2></div><p>From a single spool to a complete prefabricated assembly, every piece is fabricated, checked and documented in our own facility.</p></div>
 <div class="pcards rv">{pcards}</div>
 <div class="callout rv"><div><h3>Pipes, tubes &amp; 3-A sanitary fittings</h3><p>We also supply stainless steel pipes and tubes and 3-A sanitary fittings to complete your package.</p></div><a class="btn btn--ghost" href="/products#supply">View supply range</a></div>
</div></section>

<section class="sec sec--navy grid-bg" id="industries"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>02</i> Industries</p><h2 class="h2">Serving every industry that runs on pipe</h2></div><p>The same fabrication discipline, applied to the service conditions of each sector.</p></div>
 <ol class="nlist rv">{inds}</ol>
</div></section>

<section class="sec" id="materials"><div class="wrap">
 <div class="sec__head sec__head--row rv"><div><p class="num"><i>03</i> Materials</p><h2 class="h2">Grades we fabricate</h2></div><p>Stainless, duplex and nickel alloy grades, selected for the service your line will see.</p></div>
 <div class="rv">{mat_table()}</div>
 <div class="chips rv">{chips}</div>
</div></section>

<section class="split">
 <div class="split__text rv">
  <p class="num"><i>&mdash;</i> Manufacturing</p>
  <h2 class="h2">Engineered to fit. Ready to connect.</h2>
  <hr class="rule">
  <p style="margin-top:24px">We manufacture prefabricated piping assemblies to approved project drawings and specifications. They arrive ready for site fit-up, bolting and connection, with minimal additional fabrication wherever the design permits.</p>
  <ul class="ticks"><li>Less on-site welding and fabrication</li><li>Simpler installation and better coordination between trades</li><li>Faster project execution</li></ul>
 </div>
 <div class="split__media">{art.ASSEMBLY}<span class="cap">Prefabricated assembly · ready for site</span></div>
</section>

<section class="sec sec--navy grid-bg" id="workshop"><div class="wrap ws">
 <div class="ws__card rv"><p>Spools reach your site</p><strong>Ready to install.</strong><span>Just fit, bolt &amp; go.</span><hr><p>When the work can be done in our workshop, why bring it to your site?</p></div>
 <div class="rv">
  <p class="num"><i>&mdash;</i> Workshop, not site</p>
  <h2 class="h2">Done in our workshop. Ready to install at yours.</h2><hr class="rule">
  <p style="margin-top:24px">Fabricating at site means welders and fitters on your premises, safety costs for every person and contractors to manage. Your team ends up managing people instead of managing the project. We keep as much of the work as possible away from your site.</p>
  <ol class="vsteps">
   <li><b>We study your drawing</b><span>and understand exactly what you need</span></li>
   <li><b>Fabricate in our workshop</b><span>under controlled conditions</span></li>
   <li><b>Inspect every spool</b><span>hydrotest whenever you require it</span></li>
   <li><b>Your approval</b><span>before dispatch</span></li>
  </ol>
  <div class="ws__vs"><div><h3>At your site</h3><ul class="x"><li>Welders &amp; fitters on your site</li><li>Safety costs for every person</li><li>Contractors to manage</li></ul></div><div><h3>With CAS Pipefit</h3><ul class="ok"><li>Fewer people at site</li><li>Less safety risk</li><li>Spools ready to install: just fit, bolt &amp; go</li></ul></div></div>
 </div>
</div></section>

<section class="sec sec--tint" id="capabilities"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>04</i> Capabilities</p><h2 class="h2">What we do under one roof</h2></div>
 <div class="caps rv">
  <div class="cap"><h3>Precision fabrication</h3><p>Spools, headers, nozzles and strainers cut, fitted and welded to your drawings.</p></div>
  <div class="cap"><h3>TIG &amp; orbital welding</h3><p>Manual TIG and orbital TIG, chosen to suit the application and material.</p></div>
  <div class="cap"><h3>Linear checking</h3><p>Dimensions and alignment verified against approved drawings before release.</p></div>
  <div class="cap"><h3>Prefabrication &amp; assembly</h3><p>Complete assemblies and skids built in a controlled facility, not on site.</p></div>
 </div>
</div></section>

<section class="sec" id="quality"><div class="wrap two two--top">
 <div class="rv"><p class="num"><i>05</i> Quality</p><h2 class="h2">Quality is built in, not inspected in</h2><hr class="rule"><p style="margin-top:24px">We verify materials, control dimensions, monitor welding quality, and inspect and test at the relevant stages of production. Every dispatch carries complete documentation.</p></div>
 <ul class="certs rv">
  <li><b>EN 10204 3.1</b><span>Inspection certificates with every delivery.</span></li>
  <li><b>Material traceability</b><span>Materials verified and traced from mill certificate to finished spool.</span></li>
  <li><b>Inspection &amp; NDT</b><span>Inspection and non-destructive testing to the project's requirements.</span></li>
  <li><b>Linear checking</b><span>Dimensional and alignment checks against approved drawings.</span></li>
 </ul>
</div></section>

<section class="sec sec--tint" id="how-we-work"><div class="wrap">
 <div class="sec__head center rv"><p class="eyebrow">How we work</p><h2 class="h2">From enquiry to dispatch in four steps</h2><hr class="rule"></div>
 {steps_circle()}
 <div class="cta-row"><a class="btn" href="/contact">Send your specification</a><a class="link" href="{WA}">or WhatsApp us &rarr;</a></div>
</div></section>

<section class="sec"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>06</i> Why CAS</p><h2 class="h2">One partner, from product to assembly</h2></div>
 <div class="work rv">
  <div><span class="n">01</span><h3>Single-point coordination</h3><p>Products, fabrication and assembly from one manufacturing partner instead of several suppliers.</p></div>
  <div><span class="n">02</span><h3>Shorter lead times</h3><p>Material, fabrication and assembly are planned together, which keeps project schedules tight.</p></div>
  <div><span class="n">03</span><h3>Site-ready delivery</h3><p>Prefabricated assemblies reduce fabrication at site and make installation smoother.</p></div>
 </div>
</div></section>
''' + band('Have a drawing or a line list?', 'Send it to us with grade, size and quantity. We will come back with a clear technical quotation.') + FOOTER

# ---------------- ABOUT ----------------
def about():
    PLIST = ''.join(f'<a class="pitem" href="{h}"><span class="pitem__n">{k+1:02d}</span><h3>{n}</h3></a>' for k, (n, h) in enumerate([('Piping Spools', '/products/piping-spools'), ('Headers', '/products/headers-manifolds'), ('Nozzles', '/products/nozzles'), ('Strainers', '/products/strainers'), ('Flanges', '/products/flanges'), ('Buttweld Fittings', '/products/buttweld-fittings'), ('Stainless Steel Pipes &amp; Tubes', '/products/pipes-tubes'), ('3-A Sanitary Fittings', '/products/sanitary-fittings')]))
    return head('About CAS Pipefit | Stainless Steel Spool Manufacturer', 'CAS Pipefit makes stainless steel piping spools, headers and prefab assemblies with forward-integrated fabrication for industrial and data centre projects.', '/about') + header('about') + f'''
<section class="phero grid-bg" style="background-color:#002569"><div class="wrap">
 <div class="crumbs"><a href="/">Home</a> &nbsp;/&nbsp; About Us</div>
 <p class="eyebrow">About Us</p>
 <h1>Built on Experience. Driven by Engineering. Focused on Forward Integration.</h1>
</div></section>

<section class="sec"><div class="wrap two">
 <div class="prose rv"><p class="num"><i>01</i> Company profile</p><h2 class="h2">Who we are</h2><hr class="rule"><br>
  <p>Established in 2021, CAS Pipefit Pvt. Ltd. manufactures stainless steel piping spools, precision fabrication and customised industrial piping solutions at its production facilities in Umbergaon, Gujarat.</p>
  <p>Our team brings more than four decades of collective industry experience in materials, fabrication and project execution. We understand the practical challenges industrial customers face, and we build dependable solutions around their technical and project requirements.</p>
  <p>We work with industrial customers, project contractors and EPC companies in the pharmaceutical, chemical and process industries. Our focus is product quality, manufacturing precision and reliable project execution.</p>
 </div>
 <div class="rv" style="text-align:center"><img src="/assets/cas-logo.webp" alt="CAS Pipefit pipe logo" width="420" height="143" style="width:100%;height:auto;filter:drop-shadow(0 24px 24px rgba(0,37,105,.16))"></div>
</div></section>
<div class="wrap"><div class="stats">
 <div class="stat"><div class="stat__n">2021</div><div class="stat__l">Established</div></div>
 <div class="stat"><div class="stat__n">40+ yrs</div><div class="stat__l">Collective experience</div></div>
 <div class="stat"><div class="stat__n">½"–48"</div><div class="stat__l">Pipe sizes</div></div>
 <div class="stat"><div class="stat__n">Umbergaon</div><div class="stat__l">Gujarat, India</div></div>
</div></div>

<section class="sec"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>02</i> What we make</p><h2 class="h2">Our Products &amp; Capabilities</h2><hr class="rule"></div>
 <p class="rv">Our product portfolio includes:</p>
 <div class="plist rv" style="margin:24px 0 44px">{PLIST}</div>
 <p class="rv">We work across stainless, nickel alloy and duplex grades for applications where material selection, fabrication quality and dimensional accuracy matter most.</p>
 <div class="rv" style="margin-top:24px"><table class="tbl"><thead><tr><th>Material family</th><th>Grades</th></tr></thead><tbody>
  <tr><td>Austenitic stainless steel</td><td>304 / 304L, 316 / 316L</td></tr>
  <tr><td>Nickel alloys</td><td>Alloy 600 (UNS N06600), Alloy 625 (UNS N06625), Alloy 400 (UNS N04400), Alloy C276 (UNS N10276), Alloy C22 (UNS N06022)</td></tr>
  <tr><td>Duplex stainless steel</td><td>2205 (UNS S31803 / S32205)</td></tr>
  <tr><td>Super duplex stainless steel</td><td>2507 (UNS S32750), UNS S32760</td></tr>
 </tbody></table></div>
 <p class="rv" style="margin-top:28px">We supply more than individual products. We understand how they work together within larger piping networks and project requirements.</p>
</div></section>

<section class="sec sec--tint"><div class="wrap">
 <div class="sec__head center rv"><p class="num" style="justify-content:center"><i>03</i> Our strategy</p><h2 class="h2">Moving beyond products through forward integration</h2><hr class="rule"></div>
 <div class="rv" style="max-width:760px;margin:0 auto;text-align:center">
  <p>Forward integration is central to our long-term manufacturing strategy. We are expanding beyond individual piping products into downstream activities: precision fabrication, finishing, assembly and project-specific piping systems.</p>
  <p>With more stages under coordinated control, product supply, fabrication and final assembly work as one connected process. We keep closer oversight of quality and execution at every step.</p>
 </div>
 <ol class="flow rv"><li>Product Supply</li><li>Fabrication</li><li>Finishing</li><li>Assembly</li><li>Dispatch</li></ol>
 <div class="cards cards--5 rv">
  <div class="card card--top"><h3>Quality Control</h3><p>Greater oversight across manufacturing and fabrication, supported by automation, process discipline and consistent inspection.</p></div>
  <div class="card card--top"><h3>Shorter Lead Times</h3><p>Material availability, product supply, fabrication and assembly are planned together, which streamlines project schedules.</p></div>
  <div class="card card--top"><h3>Cost Efficiency</h3><p>Better material planning, higher utilisation and less handling keep costs down and reduce waste.</p></div>
  <div class="card card--top"><h3>Single-Point Coordination</h3><p>One manufacturing partner replaces several independent suppliers.</p></div>
  <div class="card card--top"><h3>Site Readiness</h3><p>Pre-fabricated assemblies reduce fabrication at the project site and make installation smoother.</p></div>
 </div>
</div></section>

<section class="split">
 <div class="split__text rv">
  <p class="num"><i>04</i> Engineered to fit</p>
  <h2 class="h2">Engineered to Fit. Ready to Connect.</h2><hr class="rule">
  <p style="margin-top:24px">The value of precision fabrication extends beyond our facility. A finished assembly must also integrate smoothly into the customer's project.</p>
  <p>We manufacture pre-fabricated piping assemblies to approved project drawings and specifications, with the required dimensions, connections and configurations. Assemblies arrive ready for site fit-up, bolting and connection, with minimal additional fabrication wherever the design permits.</p>
  <p>This reduces on-site welding, simplifies installation, improves coordination between trades and speeds up project execution.</p>
 </div>
 <div class="split__media">{art.ASSEMBLY}<span class="cap">Prefabricated assembly · ready for site</span></div>
</section>

<section class="sec sec--tint"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>05</i> Data centre cooling</p><h2 class="h2">SFN &amp; Data Centre Piping Solutions</h2><hr class="rule"></div>
 <div class="two two--top">
  <div class="prose rv"><p>CAS Pipefit is extending its capabilities to the data centre industry, with a focus on Secondary Fluid Network (SFN) solutions for liquid-cooling infrastructure. We build prefabricated stainless steel piping systems for these critical applications.</p>
   <p>Our manufacturing scope includes:</p>
   <ul class="ticks" style="margin-bottom:24px"><li><b>Piping Spools:</b> Custom-fabricated stainless steel spools built to approved project drawings and specifications.</li><li><b>Headers &amp; Manifolds:</b> Engineered distribution assemblies for project-specific flow and connection requirements.</li><li><b>SFN Skids:</b> Prefabricated skid-based assemblies that bring the required piping, headers and connections together in one package.</li><li><b>Equipment Connections:</b> Fabricated piping that links cooling equipment with the associated infrastructure.</li><li><b>Prefabrication &amp; Assembly:</b> Systems built and assembled in a controlled facility to cut fabrication work at site.</li></ul>
   <p>We support data centre developers, cooling-system manufacturers, system integrators and EPC contractors. Our work is built on dimensional accuracy, welding quality, inspection and testing to approved project requirements. Bringing fabrication and assembly together simplifies coordination and makes installation faster.</p>
   <p style="margin-top:28px"><a class="btn" href="/products/sfn-data-centre">Discuss your SFN project</a></p></div>
  <div class="rv"><table class="tbl"><thead><tr><th>Specification</th><th>Capability</th></tr></thead><tbody>
   <tr><td>Materials</td><td>SS 304, SS 316, SS 316L</td></tr>
   <tr><td>Pipe sizes</td><td>½ inch to 48 inch</td></tr>
   <tr><td>Welding</td><td>Manual TIG and orbital TIG, chosen to suit the application</td></tr>
  </tbody></table></div>
 </div>
</div></section>

<section class="sec"><div class="wrap two two--top">
 <div class="rv"><p class="num"><i>06</i> Quality</p><h2 class="h2">Quality, Technology &amp; Manufacturing</h2><hr class="rule"></div>
 <div class="prose rv">
  <p>At CAS Pipefit, quality is built into the manufacturing process. We verify materials, control dimensions, monitor welding quality, and inspect and test at the relevant stages of production.</p>
  <p>Linear checking is one of our specialities. We use it to help verify the dimensions and alignment of fabricated piping spools and assemblies against approved project drawings and requirements.</p>
  <p>We keep strengthening our infrastructure, improving our methods and adopting the right technologies for precision, productivity and consistency. Where applicable, we use automation and tighter process control to improve repeatability and reduce manual variation.</p>
 </div>
</div></section>

<section class="sec sec--tint"><div class="wrap">
 <div class="cards cards--2 rv">
  <div class="card card--top"><p class="eyebrow">Our Vision</p><p class="quote">To become a globally trusted manufacturing partner for high-performance stainless steel piping products and engineered piping solutions, recognised for technical capability, manufacturing excellence, reliability and lasting customer relationships.</p></div>
  <div class="card card--top"><p class="eyebrow">Our Mission</p><p class="quote">To deliver precision-engineered industrial piping products and customised fabrication solutions through engineering expertise, manufacturing discipline, continuous improvement and a strong commitment to customer satisfaction.</p></div>
 </div>
</div></section>

<section class="sec"><div class="wrap">
 <div class="sec__head rv"><p class="num"><i>07</i> What guides us</p><h2 class="h2">Our Values</h2></div>
 <div class="caps rv" style="grid-template-columns:repeat(5,1fr)">
  <div class="cap"><h3>Trust</h3><p>Lasting relationships built on reliability, transparency and consistent performance.</p></div>
  <div class="cap"><h3>Integrity</h3><p>Honesty, accountability and ethical practice in every engagement.</p></div>
  <div class="cap"><h3>Excellence</h3><p>Continuous improvement in our products, processes, technology and standards.</p></div>
  <div class="cap"><h3>Customer Commitment</h3><p>Practical solutions built around customer requirements, with a focus on quality, coordination and timely execution.</p></div>
  <div class="cap"><h3>Sustainability</h3><p>Responsible use of materials and resources, and manufacturing practices that keep improving.</p></div>
 </div>
</div></section>

<section class="sec sec--tint"><div class="wrap center rv" style="max-width:780px">
 <h2 class="h2">Looking Ahead</h2><hr class="rule"><br>
 <p>Industrial piping demands ever more precision manufacturing, integrated solutions and dependable project execution. CAS Pipefit is building its capabilities to meet that demand, combining strong product knowledge with advanced manufacturing and a wider range of fabrication and assembly.</p>
 <p>We are committed to delivering more than individual piping products. CAS Pipefit is a manufacturing partner built on trust. We stand by our customers as a committed partner, from product requirements through fabrication to complete engineered piping assemblies.</p>
</div></section>
''' + '''<section class="band grid-bg" style="background-color:#002569"><div class="wrap">
 <h2>Trust is our value. Excellence is our promise.</h2><br>
 <div class="cta-row"><a class="btn btn--light" href="/contact">Contact Us</a><a class="btn btn--line-light" href="/contact">Send Your Drawing</a></div>
</div></section>''' + FOOTER

# ---------------- CONTACT ----------------
def contact():
    return head('Contact | CAS Pipefit', 'Contact CAS Pipefit for piping spools, headers and fabricated assemblies. Works in Umbergaon, Gujarat; head office in Mumbai.', '/contact') + header('contact') + f'''
<section class="phero grid-bg" style="background-color:#002569"><div class="wrap">
 <div class="crumbs"><a href="/">Home</a> &nbsp;/&nbsp; Contact</div>
 <p class="eyebrow">Contact</p>
 <h1>Request a quotation</h1>
 <p>Share your grade, size, standard and quantity, or send your drawing. We reply with a clear technical quotation.</p>
</div></section>
<section class="sec"><div class="wrap contact-grid">
 <div class="rv">
  <p class="num"><i>01</i> Enquiry</p><h2 class="h2" style="margin-bottom:28px">Tell us what you need</h2>
  <form class="form" id="rfq">
   <div><label for="f-name">Name</label><input id="f-name" name="name" required autocomplete="name"></div>
   <div><label for="f-co">Company</label><input id="f-co" name="company" autocomplete="organization"></div>
   <div><label for="f-ph">Phone</label><input id="f-ph" name="phone" type="tel" autocomplete="tel"></div>
   <div><label for="f-em">Email</label><input id="f-em" name="email" type="email" autocomplete="email"></div>
   <div><label for="f-prod">Product</label><select id="f-prod" name="product"><option>Piping spools</option><option>Headers &amp; manifolds</option><option>Nozzles</option><option>Strainers</option><option>Flanges &amp; fittings</option><option>Pipes &amp; tubes</option><option>3-A sanitary fittings</option><option>SFN / data centre piping</option><option>Other</option></select></div>
   <div><label for="f-gr">Material grade</label><input id="f-gr" name="grade" placeholder="e.g. SS 316L"></div>
   <div class="full"><label for="f-msg">Requirement</label><textarea id="f-msg" name="message" required placeholder="Size, standard, quantity, delivery location"></textarea></div>
   <div class="full"><button class="btn" type="submit">Send on WhatsApp <span class="arr">&rarr;</span></button></div>
   <p class="full note">The form opens WhatsApp with your enquiry filled in. For drawings, attach the file in the chat. Drawings and specifications you send stay confidential and are used only to quote and deliver your order. We will sign an NDA on request.</p>
  </form>
 </div>
 <div class="cinfo rv">
  <h3>Phone &amp; WhatsApp</h3><p><a href="tel:{TEL}">{PHONE}</a><br><a href="{WA}">Chat on WhatsApp</a></p>
  <h3>Works</h3><address>Plot No. 65, Survey No. 63/P1/65,<br>Krishna Industrial Park, Sanjan–Umbergaon Road,<br>Umbergaon, Valsad 396170, Gujarat, India</address>
  <h3>Head office</h3><address>51A, Cutch Castle, 14-B, 2nd Floor,<br>JSS Road, Opera House,<br>Mumbai 400004, Maharashtra, India</address>
  <h3>GSTIN</h3><p>24AAJCC0213B2ZJ</p>
 </div>
</div></section>
<script>
document.getElementById('rfq').addEventListener('submit',function(e){{
 e.preventDefault();var f=e.target,g=function(n){{return (f[n].value||'').trim()}};
 var t='Enquiry from caspipefit.com\\nName: '+g('name')+'\\nCompany: '+g('company')+'\\nPhone: '+g('phone')+'\\nEmail: '+g('email')+'\\nProduct: '+g('product')+'\\nGrade: '+g('grade')+'\\nRequirement: '+g('message');
 window.open('{WA}?text='+encodeURIComponent(t),'_blank','noopener');
}});
</script>
''' + FOOTER

PAGES = {'index.html': home, 'about/index.html': about, 'contact/index.html': contact}
import pages2, shutil
PAGES.update(pages2.pages(sys.modules[__name__]))
_st = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static')
ad = os.path.join(OUT, 'assets'); os.makedirs(ad, exist_ok=True)
for fn in os.listdir(_st): shutil.copy(os.path.join(_st, fn), ad)
for p, fn in PAGES.items():
    path = os.path.join(OUT, p)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(fn())
    print('wrote', path)

open(os.path.join(OUT, 'vercel.json'), 'w').write('{\n  "cleanUrls": true,\n  "trailingSlash": false\n}\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{SITE}{u}</loc></url>' for u in ['/' + k.replace('index.html', '').replace('.html', '').rstrip('/') for k in PAGES]) + '</urlset>\n')
