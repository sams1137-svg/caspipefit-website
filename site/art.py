# Line-art illustrations (inline SVG) for CAS Pipefit site. All original drawings.

def flange_v(x, y, h=56, w=10):
    """Vertical flange (side view) centred at x,y."""
    return f'<rect class="f" x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="1.5"/>'

def flange_h(x, y, w=56, h=10):
    return f'<rect class="f" x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="1.5"/>'

SPOOL = f'''<svg viewBox="0 0 320 200" aria-hidden="true">
<path d="M40 130 H170 Q200 130 200 100 V40" />
<path d="M40 150 H170 Q220 150 220 100 V40" />
{flange_v(40,140,52)}{flange_v(30,140,52)}
{flange_h(210,40,52)}{flange_h(210,30,52)}
<path d="M120 130 V150" stroke-dasharray="3 4"/>
<rect class="b" x="114" y="126" width="12" height="28" rx="1"/>
<path d="M235 175 H40" stroke-width="1" stroke-dasharray="2 4"/>
<path d="M40 170 V180 M235 170 V180" stroke-width="1"/>
</svg>'''

HEADER = f'''<svg viewBox="0 0 320 200" aria-hidden="true">
<path d="M30 120 H290 M30 145 H290"/>
{flange_v(30,132,50)}{flange_v(290,132,50)}
<path d="M80 120 V60 M98 120 V60 M150 120 V60 M168 120 V60 M220 120 V60 M238 120 V60"/>
{flange_h(89,60,40)}{flange_h(159,60,40)}{flange_h(229,60,40)}
<rect class="b" x="83" y="50" width="12" height="4" rx="1"/><rect class="b" x="153" y="50" width="12" height="4" rx="1"/><rect class="b" x="223" y="50" width="12" height="4" rx="1"/>
</svg>'''

NOZZLE = f'''<svg viewBox="0 0 320 200" aria-hidden="true">
<path d="M40 150 Q160 110 280 150"/>
<path d="M40 165 Q160 125 280 165" stroke-width="1" stroke-dasharray="3 4"/>
<path d="M140 128 V60 M180 128 V60"/>
{flange_h(160,55,78,12)}
<path d="M125 128 Q160 118 195 128" />
<rect class="b" x="126" y="44" width="68" height="4" rx="1"/>
<path d="M160 40 V20" stroke-width="1" stroke-dasharray="2 4"/>
</svg>'''

STRAINER = f'''<svg viewBox="0 0 320 200" aria-hidden="true">
<path d="M40 70 H280 M40 100 H280"/>
{flange_v(40,85,54)}{flange_v(280,85,54)}
<path d="M120 100 L170 170 M160 100 L200 158"/>
<path d="M162 182 L212 150" />
<rect class="f" x="160" y="160" width="46" height="12" rx="2" transform="rotate(-34 183 166)"/>
<path d="M140 104 L180 160" stroke-width="1" stroke-dasharray="3 3"/>
<rect class="b" x="100" y="66" width="10" height="38" rx="1"/>
</svg>'''

FLANGE = '''<svg viewBox="0 0 320 200" aria-hidden="true">
<circle class="f" cx="160" cy="100" r="78"/>
<circle cx="160" cy="100" r="34"/>
<circle cx="160" cy="100" r="46" stroke-width="1" stroke-dasharray="3 4"/>
''' + ''.join(
    f'<circle class="b" cx="{160+60*__import__("math").cos(i*0.785398+0.3927):.1f}" cy="{100+60*__import__("math").sin(i*0.785398+0.3927):.1f}" r="6.5"/>'
    for i in range(8)) + '''
</svg>'''

FITTINGS = f'''<svg viewBox="0 0 320 200" aria-hidden="true">
<path d="M30 150 H70 Q110 150 110 110 V70 M30 125 H70 Q85 125 85 110 V70"/>
<path d="M30 125 V150 M85 70 H110" />
<path d="M170 120 H290 M170 150 H290 M215 120 V60 M245 120 V60 M215 60 H245 M170 120 V150 M290 120 V150"/>
<path d="M98 140 L104 146" stroke-width="1"/>
</svg>'''

PIPES = '''<svg viewBox="0 0 320 200" aria-hidden="true">
''' + ''.join(
    f'<ellipse class="f" cx="{70+r*0+c*48+(24 if r%2 else 0)}" cy="{150-r*40}" rx="22" ry="22"/><ellipse cx="{70+c*48+(24 if r%2 else 0)}" cy="{150-r*40}" rx="15" ry="15"/>'
    for r in range(3) for c in range(4 - (r % 2) - (1 if r == 2 else 0))) + '''
</svg>'''

SANITARY = f'''<svg viewBox="0 0 320 200" aria-hidden="true">
<path d="M40 85 H140 M40 115 H140 M180 85 H280 M180 115 H280"/>
<path d="M140 70 V130 M180 70 V130 M140 70 L152 64 V136 L140 130 M180 70 L168 64 V136 L180 130"/>
<path d="M148 60 Q160 52 172 60 M148 140 Q160 148 172 140"/>
<rect class="b" x="155" y="64" width="10" height="72" rx="1"/>
<circle cx="160" cy="44" r="7"/>
</svg>'''

SFN = f'''<svg viewBox="0 0 320 200" aria-hidden="true">
<rect x="30" y="150" width="260" height="14" rx="1"/>
<path d="M50 150 V164 M270 150 V164" />
<path d="M60 70 H260 M60 92 H260"/>
{flange_v(60,81,40)}{flange_v(260,81,40)}
<path d="M100 92 V150 M118 92 V150 M200 92 V150 M218 92 V150"/>
<path d="M140 70 V30 M158 70 V30"/>{flange_h(149,30,36)}
<rect class="b" x="103" y="120" width="12" height="10" rx="1"/><rect class="b" x="203" y="120" width="12" height="10" rx="1"/>
</svg>'''

# Hero: large blueprint spool, white strokes
HERO = '''<svg viewBox="0 0 900 640" fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
<g opacity=".18" stroke-width="1"><circle cx="560" cy="320" r="260"/><circle cx="560" cy="320" r="200" stroke-dasharray="2 8"/></g>
<g stroke-width="2" opacity=".9">
 <path d="M120 420 H470 Q560 420 560 330 V150"/>
 <path d="M120 480 H470 Q620 480 620 330 V150"/>
 <path d="M560 330 V420 M620 330 V480" opacity="0"/>
 <rect x="104" y="398" width="16" height="104" rx="2" fill="#00193A"/><rect x="92" y="398" width="12" height="104" rx="2" fill="#00193A"/>
 <rect x="538" y="134" width="104" height="16" rx="2" fill="#00193A"/><rect x="538" y="122" width="104" height="12" rx="2" fill="#00193A"/>
 <path d="M470 480 V560 M500 480 V560" />
 <rect x="456" y="560" width="58" height="12" rx="2" fill="#00193A"/>
 <path d="M300 420 H330 V480 H300 Z" fill="#012550"/>
 <path d="M700 300 H820 M700 340 H820"/>
 <rect x="684" y="278" width="16" height="84" rx="2" fill="#00193A"/><rect x="820" y="278" width="16" height="84" rx="2" fill="#00193A"/>
</g>
<g stroke-width="1" opacity=".45" stroke-dasharray="3 6">
 <path d="M60 450 H900"/><path d="M590 90 V600"/>
</g>
<g stroke-width="1" opacity=".55">
 <path d="M120 540 V600 M560 540 V600"/><path d="M120 590 H560"/><path d="M130 584 L120 590 L130 596 M550 584 L560 590 L550 596"/>
 <path d="M760 150 H840 M760 420 H840"/><path d="M830 150 V420"/><path d="M824 160 L830 150 L836 160 M824 410 L830 420 L836 410"/>
</g>
<g fill="#9FB3CC" stroke="none" font-family="Archivo,Arial,sans-serif" font-size="13" letter-spacing="2">
 <text x="300" y="582">L = 1450</text>
 <text x="846" y="290" transform="rotate(90 846 290)">H = 900</text>
 <text x="140" y="380">SPL-01 · SS 316L · 6"</text>
</g>
</svg>'''

# Split feature: assembly ready to bolt
ASSEMBLY = '''<svg viewBox="0 0 600 420" fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
<g opacity=".08" stroke-width="1">''' + ''.join(f'<path d="M0 {y} H600"/>' for y in range(0, 421, 30)) + ''.join(f'<path d="M{x} 0 V420"/>' for x in range(0, 601, 30)) + '''</g>
<g stroke-width="2">
 <path d="M60 230 H250 M60 270 H250"/>
 <rect x="250" y="200" width="14" height="100" rx="2" fill="#00193A"/>
 <rect x="268" y="200" width="6" height="100" fill="#012550" stroke="#9FB3CC"/>
 <rect x="278" y="200" width="14" height="100" rx="2" fill="#00193A"/>
 <path d="M292 230 H420 Q460 230 460 190 V90 M292 270 H420 Q500 270 500 190 V90"/>
 <rect x="430" y="76" width="100" height="14" rx="2" fill="#00193A"/>
 <path d="M246 212 H296 M246 288 H296" stroke-width="3" stroke="#C0C0C0"/>
 <rect x="46" y="200" width="14" height="100" rx="2" fill="#00193A"/>
</g>
<g stroke-width="1" opacity=".6" stroke-dasharray="3 6"><path d="M271 160 V340"/></g>
<g fill="#9FB3CC" stroke="none" font-family="Archivo,Arial,sans-serif" font-size="12" letter-spacing="2"><text x="282" y="360">FIT-UP · BOLT · CONNECT</text></g>
</svg>'''
