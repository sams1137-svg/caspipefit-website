# 2026-12-12: Privacy Policy (IT Rules 2011 + DPDP Act 2023 / DPDP Rules 2025), Terms of Use, Blog.
import json, os
from pages2 import crumbs, phero

EFFECTIVE = '12 December 2026'
WORKS = 'Plot No. 65, Survey No. 63/P1/65, Krishna Industrial Park, Sanjan–Umbergaon Road, Umbergaon, Valsad 396170, Gujarat, India'
HO = '51A, Cutch Castle, 14-B, 2nd Floor, JSS Road, Opera House, Mumbai 400004, Maharashtra, India'

CSS = '''<style>
.legal{max-width:820px}.legal h2{font-family:var(--serif);font-size:28px;color:var(--navy);margin:44px 0 12px}
.legal h3{font-size:17px;color:var(--navy);margin:26px 0 8px}.legal p,.legal li{line-height:1.75}
.legal ul{padding-left:20px;margin:0 0 18px}.legal li{margin:0 0 8px}.legal table{margin:8px 0 22px}
.legal .note{background:var(--bg);border-left:3px solid var(--navy);padding:14px 18px;margin:18px 0}
.posts{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:28px}
.post-card{display:block;border:1px solid var(--line);padding:28px;text-decoration:none;color:inherit;background:#fff;transition:border-color .2s,transform .2s}
.post-card:hover{border-color:var(--navy);transform:translateY(-2px)}
.post-card .meta{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--slate)}
.post-card h2{font-family:var(--serif);font-size:24px;line-height:1.2;color:var(--navy);margin:10px 0}
.post-card p{margin:0 0 14px}.post-card .more{font-weight:600;color:var(--navy)}
.article{max-width:760px}.article h2{font-family:var(--serif);font-size:30px;color:var(--navy);margin:44px 0 12px}
.article p,.article li{font-size:17px;line-height:1.8}.article ul{padding-left:20px}.article li{margin:0 0 8px}
.article .meta{font-size:13px;color:var(--slate);margin-bottom:24px}
</style>'''

def tbl(head, rows):
    th = ''.join(f'<th>{h}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="scroll"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

def contact_block(b):
    return (f'<p><strong>Grievance Officer, CAS Pipefit Pvt. Ltd.</strong><br>Phone / WhatsApp: <a href="tel:{b.TEL}">{b.PHONE}</a><br>'
            f'Post: {HO}</p>')

def privacy(b):
    data_rows = [
        ('Name, company, phone number', 'When you call or WhatsApp us, or share them in a message', 'To reply, prepare a quotation and follow up on your enquiry'),
        ('Email address, if you give it', 'When you write to us', 'To reply and send quotations and order documents'),
        ('Drawings, line lists, specifications and order details', 'When you send an enquiry or order', 'To quote, manufacture, inspect and deliver your order'),
        ('Billing and delivery details, GSTIN', 'When you place an order', 'Invoicing, delivery and tax compliance'),
        ('Technical data (IP address, browser, pages requested, date and time)', 'Automatically, in the hosting provider\'s server logs and when fonts load', 'To deliver the website securely and keep it running'),
    ]
    body = f'''
<p class="small">Effective {EFFECTIVE}</p>
<p>This Privacy Policy explains how <strong>CAS Pipefit Pvt. Ltd.</strong> ("CAS Pipefit", "we", "us") collects and uses personal information through this website and when you contact us about our products. It is published under Rule 4 of the Information Technology (Reasonable Security Practices and Procedures and Sensitive Personal Data or Information) Rules, 2011 made under the Information Technology Act, 2000, and serves as our notice under the Digital Personal Data Protection Act, 2023 and the Digital Personal Data Protection Rules, 2025.</p>
<div class="note">In short: this website has no login, no forms that store your data and no advertising or tracking cookies. We only receive personal information when you choose to contact us, and we use it to answer you and handle your enquiry or order.</div>

<h2>1. Who is responsible for your data</h2>
<p>CAS Pipefit Pvt. Ltd. is the data fiduciary for the personal data described here.</p>
<p>Works: {WORKS}<br>Head office: {HO}<br>GSTIN 24AAJCC0213B2ZJ</p>

<h2>2. What we collect and why</h2>
<p>We collect only what is needed for the purpose shown against it.</p>
{tbl(['Personal data', 'When we get it', 'Purpose'], data_rows)}
<p>We do not ask for, and ask you not to send us, sensitive personal data or information as defined in the 2011 Rules, such as passwords, bank account or card details, health information or biometric data. We do not knowingly collect personal data of children (persons under 18). If you believe a child has contacted us, tell us and we will delete the data.</p>

<h2>3. Legal basis and consent</h2>
<p>When you contact us, you provide your information voluntarily for the purpose of getting a reply, a quotation or an order. Under section 7 of the DPDP Act, we process it for that specified purpose, and for any other purpose only with your consent or where the law allows it, such as keeping tax and accounting records. You may withdraw consent at any time by contacting us (section 9 of this policy). Withdrawal does not affect processing already done, and we may still keep records the law requires.</p>

<h2>4. Website, cookies and third-party services</h2>
<ul>
<li><strong>Cookies:</strong> this website does not set cookies of its own and does not use analytics, advertising or tracking tools.</li>
<li><strong>Hosting:</strong> the site is served by a cloud hosting provider whose servers keep standard technical logs (such as IP address and pages requested) for security and operation.</li>
<li><strong>Fonts:</strong> pages load typefaces from Google Fonts, which means your browser connects to Google's servers and shares your IP address with Google.</li>
<li><strong>WhatsApp and phone:</strong> the contact buttons open WhatsApp (operated by WhatsApp LLC / Meta) or your phone dialler. Messages sent through WhatsApp are also handled under WhatsApp's own privacy policy.</li>
</ul>
<p>These providers may process data outside India. Where we transfer personal data outside India, we do so only to countries not restricted by the Central Government under section 16 of the DPDP Act.</p>

<h2>5. Who we share it with</h2>
<p>We do not sell or rent personal data. We share it only where needed for the purposes above: with our staff who handle your enquiry, transporters and logistics partners for delivery, third-party inspection agencies when your order calls for them, our bankers, auditors and professional advisers, and government authorities where the law requires it. Each receives only what it needs.</p>
<p><strong>Your drawings and technical documents.</strong> Drawings, line lists, specifications and other technical documents you send us are treated as confidential. We use them only to quote, manufacture, inspect and deliver your order, share them only with the parties above who need them for that order, and never publish them or reuse them for anyone else. We will sign a non-disclosure agreement on request.</p>

<h2>6. How long we keep it</h2>
<p>Enquiry details are kept for as long as needed to answer and follow up, and normally not more than three years after our last contact with you. Order, invoice and quality records are kept for the period required by tax, company and contractual rules (generally eight years). After that, data is deleted or anonymised. Under the DPDP Rules, we will erase personal data once the purpose is served unless the law requires us to keep it.</p>

<h2>7. How we protect it</h2>
<p>We follow reasonable security practices as required by section 43A of the IT Act and Rule 8 of the 2011 Rules, and take reasonable security safeguards as required by section 8(5) of the DPDP Act. These include access limited to staff who need it, password-protected devices and accounts, secure (HTTPS) delivery of this website, and backups. No method of transmission or storage is fully secure, but if a personal data breach occurs, we will inform affected persons and the Data Protection Board of India as the DPDP Rules require.</p>

<h2>8. Your rights</h2>
<p>Under the DPDP Act, 2023 you have the right to:</p>
<ul>
<li><strong>Access</strong> a summary of the personal data we process about you and how we process it (section 11);</li>
<li><strong>Correct, complete, update or erase</strong> your personal data (section 12);</li>
<li><strong>Have your grievance addressed</strong> by us (section 13);</li>
<li><strong>Nominate</strong> another person to exercise these rights in case of death or incapacity (section 14);</li>
<li><strong>Withdraw consent</strong> at any time, as easily as you gave it.</li>
</ul>
<p>Under the 2011 Rules, you may also review the information you have given us and ask us to correct it. To use any of these rights, contact us as shown below. We may ask you to confirm your identity before acting on a request.</p>

<h2>9. Grievance Officer and contact</h2>
<p>In line with Rule 5(9) of the 2011 Rules and section 13 of the DPDP Act, questions and complaints about this policy or your personal data can be sent to:</p>
{contact_block(b)}
<p>We will acknowledge your grievance promptly and resolve it within one month, and in any case within the period the DPDP Rules allow. If you are not satisfied with our response, you may complain to the <strong>Data Protection Board of India</strong> once it accepts complaints under the DPDP Act.</p>

<h2>10. Changes to this policy</h2>
<p>We may update this policy as our practices or the law change, including as further provisions of the DPDP Rules, 2025 come into force. The effective date at the top shows when it was last changed.</p>
'''
    return (b.head('Privacy Policy | CAS Pipefit', 'How CAS Pipefit Pvt. Ltd. collects, uses and protects personal information, under the IT Rules 2011 and the Digital Personal Data Protection Act 2023.', '/privacy-policy').replace('</head>', CSS + '</head>', 1)
            + b.header('') + phero(b, crumbs((None, 'Privacy Policy')), 'Legal', 'Privacy Policy', 'How we collect, use and protect personal information.')
            + f'<section class="sec"><div class="wrap legal">{body}</div></section>' + b.FOOTER)

def terms(b):
    body = f'''
<p class="small">Effective {EFFECTIVE}</p>
<p>These Terms of Use apply to your use of this website, operated by <strong>CAS Pipefit Pvt. Ltd.</strong>, {HO}. By using the website you agree to them. If you do not agree, please do not use the website.</p>

<h2>1. Information only</h2>
<p>The website describes our company, products, materials and services for general information. It is not an offer to sell. Prices, sizes, grades, delivery and other terms are agreed only through our written quotation and your purchase order, and those documents govern any sale.</p>

<h2>2. Technical and reference data</h2>
<p>Material data (such as chemical composition and mechanical properties), dimensions (such as pipe schedules and flange dimensions) and calculator results are given for reference and are believed to be correct when published. Standards are revised from time to time and values can differ between editions, specifications and manufacturers. Always check against the current edition of the applicable standard, your project specification and the mill test certificate before design, purchase or use. The weight calculator gives theoretical values from nominal dimensions; actual weights vary with mill tolerances.</p>
<p>Product drawings and images on this website are illustrations and may not show the exact item supplied.</p>

<h2>3. Intellectual property</h2>
<p>The text, layout, graphics, drawings, animations, the CAS logo and other content on this website belong to CAS Pipefit Pvt. Ltd. or are used with permission, and are protected under the Copyright Act, 1957 and the Trade Marks Act, 1999. You may view, download and print pages for your own business use in dealing with us. You may not copy, reproduce, republish or use our content, logo or name for any other purpose without our written permission.</p>
<p>Names of standards and organisations (such as ASTM, ASME, EN, ISO and 3-A) and alloy designations belong to their respective owners and are used only to describe products and specifications.</p>

<h2>4. Acceptable use</h2>
<p>You agree not to misuse the website: for example, not to try to gain unauthorised access, interfere with its operation, introduce malicious code, or use automated tools in a way that places an unreasonable load on it.</p>

<h2>5. Links to other websites</h2>
<p>The website may link to other services such as WhatsApp or standards bodies. We do not control them and are not responsible for their content or privacy practices.</p>

<h2>6. Limitation of liability</h2>
<p>To the extent permitted by law, CAS Pipefit Pvt. Ltd. is not liable for any loss or damage arising from the use of, or reliance on, information on this website, or from the website being unavailable. Nothing in these terms limits liability that cannot be limited under Indian law. Our liability for products we supply is governed by the terms of the relevant quotation and order.</p>

<h2>7. Privacy</h2>
<p>Our <a href="/privacy-policy">Privacy Policy</a> explains how we handle personal information.</p>

<h2>8. Changes</h2>
<p>We may update the website and these terms at any time. The effective date above shows the latest version.</p>

<h2>9. Governing law and jurisdiction</h2>
<p>These terms are governed by the laws of India. Courts at Mumbai, Maharashtra shall have exclusive jurisdiction over any dispute arising from them.</p>

<h2>10. Contact</h2>
<p>Questions about these terms: <a href="tel:{b.TEL}">{b.PHONE}</a> (phone / WhatsApp), or write to us at our head office address above.</p>
'''
    return (b.head('Terms of Use | CAS Pipefit', 'Terms of use of the CAS Pipefit Pvt. Ltd. website: reference data, intellectual property, liability and governing law.', '/terms').replace('</head>', CSS + '</head>', 1)
            + b.header('') + phero(b, crumbs((None, 'Terms of Use')), 'Legal', 'Terms of Use', 'The terms that apply when you use this website.')
            + f'<section class="sec"><div class="wrap legal">{body}</div></section>' + b.FOOTER)

POSTS = [
 dict(slug='what-is-a-piping-spool', date='2026-12-12', title='What is a piping spool, and why build it in a workshop?',
  desc='A plain-language guide to piping spools: what they are, how they are built from isometric drawings, and why shop fabrication saves time and site work.',
  teaser='How a spool is defined, what goes into one, and why moving welding from site to workshop pays off.',
  body='''<p>Walk through any process plant and most of the pipe you see arrived in pieces that were already joined together. Those pieces are <a href="/products/piping-spools">piping spools</a>: lengths of pipe welded to their fittings and flanges, built off site and bolted into place as one unit.</p>
<h2>How a spool is defined</h2>
<p>A piping designer draws each line as an isometric drawing. The drawing is then broken into spools at the points where the line can be bolted together on site, usually at flanges, and where the pieces are small enough to transport and lift. Each spool gets its own number, which follows it through fabrication, inspection, painting or pickling, packing and installation.</p>
<p>A typical spool contains:</p>
<ul><li>straight pipe cut to length;</li><li>fittings such as elbows, tees and reducers;</li><li>flanges at the ends where it will connect to the next spool, a valve or equipment;</li><li>sometimes small branches, nozzles or instrument connections.</li></ul>
<h2>Why build spools in a workshop</h2>
<p>Every weld made in a workshop is a weld not made on site. That matters because site welding is slower and harder to control: weather, access, scaffolding, permits and the other trades working nearby all get in the way. In a workshop, the welder works at bench height with the right equipment, and stainless steel can be back-purged with inert gas consistently.</p>
<p>The result is better weld quality, faster installation and a cleaner, safer site. Inspection is easier too, because dimensions can be checked against the drawing before the spool leaves the shop. At CAS Pipefit, linear checking of dimensions and alignment is one of our specialities.</p>
<h2>What to send for a spool quotation</h2>
<ul><li>isometric drawings or a line list;</li><li>material grade, pipe size and schedule;</li><li>flange standard, class and facing;</li><li>testing and inspection requirements, such as hydrotest or radiography;</li><li>surface finish and documentation required;</li><li>quantity and delivery schedule.</li></ul>
<p>If you only have a P&amp;ID or a sketch, send it anyway and we will tell you what else we need. <a href="/contact">Contact us</a> for a quotation.</p>'''),
 dict(slug='304l-or-316l-stainless-steel', date='2026-12-12', title='SS 304L or 316L: which stainless steel for your process piping?',
  desc='How to choose between SS 304L and SS 316L for process piping: the molybdenum difference, chlorides, cost, welding and typical uses.',
  teaser='The one element that separates them, when it matters, and when 304L is perfectly good enough.',
  body='''<p><a href="/materials/304">SS 304L</a> and <a href="/materials/316">SS 316L</a> are the two stainless steels we fabricate most. They look identical, weld the same way and come in the same sizes. The difference is in the chemistry, and it decides which one belongs in your line.</p>
<h2>The difference: molybdenum</h2>
<p>Both are austenitic stainless steels with roughly 18% chromium and 8 to 12% nickel. 316L adds about 2 to 3% molybdenum. Molybdenum improves resistance to pitting and crevice corrosion, the localised attack caused mainly by chlorides. A common way to compare grades is the pitting resistance equivalent number (PREN), which is higher for 316L than for 304L.</p>
<p>The "L" in both names means low carbon (0.03% maximum or similar, depending on the specification). Low carbon reduces the risk of corrosion next to welds, which is why L grades are the usual choice for welded piping and spools.</p>
<h2>When to choose 316L</h2>
<ul><li>the fluid contains chlorides, such as brines, some cooling waters, or cleaning and sanitising chemicals;</li><li>the line carries mild acids or process chemicals where 304L is borderline;</li><li>the specification asks for it, which is common in pharmaceutical, biotech and many food and beverage plants;</li><li>you want extra margin in a coastal or chemical-laden atmosphere.</li></ul>
<h2>When 304L is enough</h2>
<p>For clean water, many utilities, air and gases, and mildly corrosive service without significant chlorides, 304L performs well and costs less. Choosing it where it suits the service is sound engineering, not a compromise.</p>
<h2>When neither is enough</h2>
<p>Seawater, hot chloride solutions and strong acids can defeat both grades. In those cases, look at <a href="/materials/2205">duplex 2205</a>, super duplex such as <a href="/materials/2507">2507</a>, or nickel alloys such as <a href="/materials/625">Alloy 625</a> or <a href="/materials/c276">C276</a>.</p>
<p>Not sure which grade fits? Tell us the fluid, temperature, pressure and chloride level and we will suggest a grade. <a href="/materials#compare">Compare grades side by side</a> or <a href="/contact">ask us</a>.</p>'''),
 dict(slug='sfn-piping-data-centre-liquid-cooling', date='2026-12-12', title='SFN piping for liquid-cooled data centres: what it needs',
  desc='What the Secondary Fluid Network (SFN) is in a liquid-cooled data centre, why it is built in stainless steel, and why prefabricated spools and manifolds suit it.',
  teaser='Why AI-era data halls need clean, leak-free stainless coolant piping, and why prefabrication fits.',
  body='''<p>As server racks get denser, air alone can no longer carry the heat away. More and more data centres now bring liquid coolant right to the rack. The piping that does this is called the Secondary Fluid Network, or SFN, and it is one of the products we build at CAS Pipefit: <a href="/products/sfn-data-centre">SFN &amp; Data Centre Piping</a>.</p>
<h2>Where the SFN sits</h2>
<p>A liquid-cooled data hall usually has two loops. The facility water loop carries heat out of the building to chillers or cooling towers. The secondary loop, the SFN, runs between the coolant distribution units (CDUs) and the racks, carrying treated coolant to the servers and back. The CDU's heat exchanger keeps the two loops apart.</p>
<h2>What SFN piping has to do well</h2>
<ul><li><strong>Stay clean.</strong> The coolant passes through very fine channels in cold plates. Weld scale, particles or corrosion products can block them, so the piping must be clean inside and stay that way.</li><li><strong>Never leak.</strong> The piping runs next to live IT equipment. Joints must be sound, and every weld and connection tested.</li><li><strong>Resist corrosion.</strong> Stainless steel such as 304L or 316L resists corrosion from treated water and water-glycol mixes, which keeps the coolant clean over the life of the system.</li><li><strong>Install fast.</strong> Data centre projects run to tight schedules and data halls are busy, clean spaces.</li></ul>
<h2>Why prefabricate SFN piping</h2>
<p>Welding inside a data hall brings fumes, sparks, permits and delays. Building SFN spools, supply and return headers, manifolds and skids in a workshop means most of the welding, cleaning, testing and inspection is done before anything reaches site. On site, the work becomes fitting and bolting. That is faster, cleaner and easier to control.</p>
<h2>Planning an SFN package</h2>
<p>Send us the layout or line list, design pressure and temperature, coolant type, connection standards for CDUs and rack manifolds, and the testing and cleanliness requirements. We will propose a spool and manifold breakdown and quote for it. <a href="/contact">Contact us</a> to discuss your project.</p>'''),
]

def fmt_date(d):
    import datetime
    return datetime.date.fromisoformat(d).strftime('%d %B %Y').lstrip('0')

def blog_hub(b):
    cards = ''.join(f'<a class="post-card" href="/blog/{p["slug"]}"><span class="meta">{fmt_date(p["date"])}</span><h2>{p["title"]}</h2><p>{p["teaser"]}</p><span class="more">Read article &rarr;</span></a>' for p in POSTS)
    return (b.head('Blog | CAS Pipefit', 'Articles from CAS Pipefit on piping spools, stainless steel grades, data centre SFN piping and fabrication practice.', '/blog').replace('</head>', CSS + '</head>', 1)
            + b.header('blog') + phero(b, crumbs((None, 'Blog')), 'Blog', 'Notes from the workshop', 'Practical articles on piping, materials and fabrication, written by the CAS Pipefit team.')
            + f'<section class="sec"><div class="wrap"><div class="posts">{cards}</div></div></section>'
            + b.band('Have a piping question?', 'Send us your drawing, line list or question. We reply with practical answers and a technical quotation.') + b.FOOTER)

def post_page(b, p):
    S = b.SITE
    ld = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': p['title'], 'description': p['desc'], 'datePublished': p['date'], 'dateModified': p['date'],
          'mainEntityOfPage': f'{S}/blog/{p["slug"]}', 'author': {'@type': 'Organization', 'name': 'CAS Pipefit Pvt. Ltd.', 'url': S + '/'},
          'publisher': {'@type': 'Organization', 'name': 'CAS Pipefit Pvt. Ltd.', 'logo': {'@type': 'ImageObject', 'url': S + '/assets/cas-logo.webp'}}, 'inLanguage': 'en-IN'}
    others = ''.join(f'<li><a href="/blog/{o["slug"]}">{o["title"]}</a></li>' for o in POSTS if o is not p)
    return (b.head(f'{p["title"]} | CAS Pipefit', p['desc'], f'/blog/{p["slug"]}').replace('</head>', CSS + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script></head>', 1)
            + b.header('blog') + phero(b, crumbs(('/blog', 'Blog'), (None, p['title'])), 'Blog', p['title'], p['teaser'])
            + f'<section class="sec"><div class="wrap article"><p class="meta">By the CAS Pipefit team · {fmt_date(p["date"])}</p>{p["body"]}'
            + f'<h2>More articles</h2><ul>{others}</ul></div></section>'
            + b.band('Need this for your project?', 'Send a drawing or line list and we will reply with a technical quotation.') + b.FOOTER)

def run(b, OUT):
    urls = []
    def write(rel, html):
        path = os.path.join(OUT, rel + '.html'); os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, 'w', encoding='utf-8').write(html); urls.append('/' + rel)
    write('privacy-policy', privacy(b)); write('terms', terms(b)); write('blog', blog_hub(b))
    for p in POSTS: write('blog/' + p['slug'], post_page(b, p))
    return urls
