# Go-live fixes for Cloudflare Pages (2027-01-02), run last by build3.py:
# 1. main pages saved as about.html, not about/index.html, so /about opens without a hop to /about/
# 2. 404.html, so a wrong address shows "Page not found" with a real 404 status, not the homepage
# 3. _redirects, so old WordPress addresses go to the matching new page
# 4. Google Search Console ownership tag on the homepage (company account); keep it, or access is lost
import os, re

GOOGLE = 'M_-y-TUe51AtOUpQ4fwtq55HwVwjoCMAOQ99uTQmoyg'

HUBS = ['about', 'contact', 'products', 'materials', 'resources']

OLD = [  # old WordPress address, new address
    ('/spools', '/products/piping-spools'),
    ('/headers', '/products/headers-manifolds'),
    ('/noozles', '/products/nozzles'),  # spelled this way on the old site
    ('/strainers', '/products/strainers'),
    ('/flanged-systems', '/products/flanges'),
    ('/stainless-steel-ducts', '/products'),
    ('/category/products', '/products'),
    ('/quality', '/#quality'),
    ('/metform-form/contact-form', '/contact'),
    ('/author/admin', '/about'),
]

NOT_FOUND = '''<main id="main">
<section class="phero grid-bg" style="background-color:#002569"><div class="wrap">
 <p class="eyebrow">Error 404</p><h1>Page not found</h1><p>This page may have moved, or the address may be mistyped. Use the menu above, or start from one of the pages below.</p>
 <p style="margin-top:28px;display:flex;flex-wrap:wrap;gap:14px"><a class="btn btn--light" href="/products">See our products <span class="arr">&rarr;</span></a><a class="btn btn--line-light" href="/contact">Contact us</a></p>
</div></section>
'''


def run(out):
    for n in HUBS:
        os.replace(os.path.join(out, n, 'index.html'), os.path.join(out, n + '.html'))
        if not os.listdir(os.path.join(out, n)): os.rmdir(os.path.join(out, n))
    # Reuse a finished plain page, so the menu, logo and footer always match the rest of the site.
    h = open(os.path.join(out, 'privacy-policy.html'), encoding='utf-8').read()
    h = h[:h.index('<main id="main">')] + NOT_FOUND + h[h.index('</main>'):]
    h = re.sub(r'<title>.*?</title>', '<title>Page not found | CAS Pipefit</title>', h, flags=re.S)
    h = re.sub(r'<link rel="canonical"[^>]*>\n?|<meta (?:name="description"|property="og:)[^>]*>\n?|<script type="application/ld\+json">.*?</script>\n?', '', h, flags=re.S)
    h = h.replace('</head>', '<meta name="robots" content="noindex">\n</head>', 1)
    # Temporary (2027-01-02): the caspipefit.com redirect rule sends visitors to the literal address "/*".
    # Send only those to the homepage. Remove once that Cloudflare rule is corrected.
    h = h.replace('<head>', "<head>\n<script>if(/^\\/(\\*|%2A)$/i.test(location.pathname))location.replace('/')</script>", 1)
    open(os.path.join(out, '404.html'), 'w', encoding='utf-8').write(h)
    lines = [f'{o}{s} {n} 301' for o, n in OLD for s in ('', '/')]
    open(os.path.join(out, '_redirects'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    p = os.path.join(out, 'index.html')
    h = open(p, encoding='utf-8').read()
    open(p, 'w', encoding='utf-8').write(h.replace('</title>', f'</title>\n<meta name="google-site-verification" content="{GOOGLE}">', 1))
