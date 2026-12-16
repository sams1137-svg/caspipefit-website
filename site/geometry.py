# Geometry and "How it's made" sections for each product page (2026-12-12). Own drawings
# (navy line art, accent-blue dimensions) and own wording. Inserted after the Types section.
import os, re, math
N = '#012550'; A = '#00A6D6'; G = '#9AA8B8'

def svg(body, h=400):
    return (f'<svg class="geo" viewBox="0 0 640 {h}" role="img" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Inter,sans-serif" font-size="13">'
            f'<defs><marker id="ga" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9z" fill="{A}"/></marker></defs>'
            f'<g fill="none" stroke="{N}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">{body}</g></svg>')

def dim(x1, y1, x2, y2, label, lx=None, ly=None, anchor='middle'):
    lx = (x1 + x2) / 2 if lx is None else lx; ly = (y1 + y2) / 2 - 8 if ly is None else ly
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{A}" stroke-width="1.4" marker-start="url(#ga)" marker-end="url(#ga)"/>'
            + txt(lx, ly, label, anchor, A))

def txt(x, y, s, anchor='start', col=N, w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{col}" stroke="none" font-weight="{w}">{s}</text>'

def lead(x1, y1, x2, y2, label, anchor='start'):
    dx = 6 if anchor == 'start' else -6
    return f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{G}" stroke-width="1.2"/><circle cx="{x1}" cy="{y1}" r="2.5" fill="{G}" stroke="none"/>' + txt(x2 + dx, y2 + 4, label, anchor)

def cl(d):
    return f'<path d="{d}" stroke="{G}" stroke-width="1.2" stroke-dasharray="10 4 2 4"/>'

def ext(x1, y1, x2, y2):
    return f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{A}" stroke-width="1" opacity=".6"/>'

def weld(x, y):
    return f'<circle cx="{x}" cy="{y}" r="5" fill="{A}" stroke="#fff" stroke-width="1.5"/>'

# ---------- drawings ----------
def d_flange():
    cx, cy = 150, 190
    b = f'<circle cx="{cx}" cy="{cy}" r="120"/><circle cx="{cx}" cy="{cy}" r="72" stroke-width="1.2"/><circle cx="{cx}" cy="{cy}" r="40"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="96" stroke="{G}" stroke-width="1.2" stroke-dasharray="6 4"/>'
    for k in range(8):
        a = math.radians(22.5 + 45 * k); b += f'<circle cx="{cx + 96 * math.cos(a):.1f}" cy="{cy + 96 * math.sin(a):.1f}" r="11"/>'
    b += cl(f'M{cx-135},{cy} L{cx+135},{cy} M{cx},{cy-135} L{cx},{cy+135}')
    b += dim(30, 345, 270, 345, 'O · outside diameter', ly=368)
    b += lead(cx + 68, cy - 68, 300, 52, 'Bolt circle') + lead(cx - 28, cy + 28, 40, 330 - 330 + 40, '', 'start')[:0]
    b += lead(cx + 18, cy + 36, 296, 300, 'Bore')
    # side section, upper half outline and lower half
    def half(s):
        y = lambda v: cy - s * v
        return (f'<path d="M372,{y(40)} L372,{y(72)} L380,{y(72)} L380,{y(120)} L420,{y(120)} L420,{y(70)} L520,{y(48)} L548,{y(48)} L560,{y(40)}"/>')
    b += half(1) + half(-1) + f'<path d="M372,{cy-40} L560,{cy-40} M372,{cy+40} L560,{cy+40}" stroke-dasharray="6 4" stroke-width="1.2"/>'
    b += cl(f'M360,{cy} L590,{cy}')
    b += ext(380, 70, 380, 50) + ext(420, 70, 420, 50) + dim(380, 58, 420, 58, 'Thickness', lx=400, ly=44)
    b += ext(372, 318, 372, 352) + ext(560, 238, 560, 352) + dim(372, 345, 560, 345, 'Y · length through hub', ly=368)
    b += lead(376, cy - 100, 440, 95 - 30, 'Raised face 2 mm (Cl. 150/300)')[:0] + lead(376, cy - 60, 300 + 300, 120, '', 'end')[:0]
    b += lead(376, cy - 96, 600, 96, 'Raised face', 'end')
    b += lead(470, cy - 59, 600, 130, 'Tapered hub', 'end')
    b += lead(556, cy - 44, 600, 165, 'Weld bevel 37.5°', 'end')
    return svg(b)

def d_fittings():
    b = f'<path d="M325,330 A225,225 0 0,0 100,105"/><path d="M235,330 A135,135 0 0,0 100,195"/><path d="M235,330 L325,330 M100,105 L100,195"/>'
    b += f'<path d="M280,330 A180,180 0 0,0 100,150" stroke="{G}" stroke-width="1.2" stroke-dasharray="10 4 2 4"/>'
    b += ext(280, 150, 280, 330) + ext(100, 150, 280, 150) + ext(280, 150, 280, 72) + ext(100, 100, 100, 72)
    b += dim(100, 80, 280, 80, 'A · centre to end', ly=66)
    b += f'<circle cx="100" cy="330" r="3" fill="{N}" stroke="none"/>' + dim(100, 330, 227, 203, 'R', lx=150, ly=258)
    b += txt(110, 380, 'Long radius: R = 1.5 × NPS · short radius: R = 1 × NPS', 'start', N, 500)
    b += lead(318, 318, 380, 300 - 260 + 230, '', 'start')[:0]
    # concentric reducer
    b += '<path d="M420,130 L440,130 L560,160 L600,160 L600,240 L560,240 L440,270 L420,270 Z"/>' + cl('M405,200 L615,200')
    b += ext(420, 270, 420, 322) + ext(600, 240, 600, 322) + dim(420, 315, 600, 315, 'H · end to end', ly=338)
    b += dim(400, 130, 400, 270, '', ly=0) + txt(392, 205, 'D1', 'end', A) + dim(620, 160, 620, 240, '', ly=0) + txt(620, 150, 'D2', 'middle', A)
    b += txt(420, 110, 'Concentric reducer', 'start', N, 600) + txt(120, 40, '90° elbow', 'start', N, 600)
    b += lead(322, 326, 360, 360, 'Bevel 37.5° for butt welding')
    return svg(b)

def d_pipe():
    cx, cy = 160, 190
    b = f'<circle cx="{cx}" cy="{cy}" r="120" fill="#E9EEF3"/><circle cx="{cx}" cy="{cy}" r="100" fill="#fff"/>' + cl(f'M{cx-135},{cy} L{cx+135},{cy}')
    b += ext(40, 190, 40, 352) + ext(280, 190, 280, 352) + dim(40, 345, 280, 345, 'OD · outside diameter', ly=368)
    b += dim(60, 150, 260, 150, 'ID · bore', ly=140)
    b += lead(cx + 78, cy - 78, 300, 60, 'Wall thickness (schedule)', 'start')
    b += '<path d="M340,140 L590,140 L600,150 L600,230 L590,240 L340,240 Z"/><path d="M340,160 L600,160 M340,220 L600,220" stroke-dasharray="6 4" stroke-width="1.2"/>' + cl('M328,190 L612,190')
    b += dim(340, 280, 600, 280, 'Length: random or cut to size', ly=302)
    b += lead(596, 146, 560, 100, 'Plain or bevelled ends', 'end')
    return svg(b)

def d_spool():
    b = '<rect x="40" y="120" width="20" height="160"/><path d="M60,170 L440,170 A60,60 0 0,0 500,110 L500,70 M60,230 L440,230 A120,120 0 0,0 560,110 L560,70"/>'
    b += '<rect x="470" y="50" width="120" height="20"/><path d="M230,170 L230,90 M270,170 L270,90"/><rect x="200" y="72" width="100" height="18"/>'
    b += cl('M30,200 L440,200 A90,90 0 0,0 530,110 L530,36') + cl('M250,190 L250,56')
    b += weld(60, 200) + weld(250, 170) + weld(250, 90) + weld(440, 200) + weld(530, 110) + weld(530, 70)
    b += ext(40, 280, 40, 338) + ext(250, 176, 250, 308) + ext(530, 210, 530, 338)
    b += dim(40, 300, 250, 300, 'Branch position', ly=292) + dim(40, 330, 530, 330, 'Face to centre', ly=352)
    b += ext(560, 50, 620, 50) + ext(540, 200, 620, 200) + dim(612, 50, 612, 200, '', ly=0) + txt(606, 236, 'Centre to face', 'end', A)
    b += lead(64, 214, 110, 268, 'Shop weld (numbered on the weld map)')
    b += lead(205, 80, 120, 40, 'Flange holes straddle the centreline', 'start')
    return svg(b)

def d_header():
    b = '<rect x="40" y="180" width="20" height="120"/><path d="M60,210 L560,210 M60,270 L560,270 M560,210 Q600,240 560,270"/>' + cl('M30,240 L605,240')
    for x in (150, 260, 370, 480):
        b += f'<path d="M{x-18},210 L{x-18},110 M{x+18},210 L{x+18},110"/><rect x="{x-35}" y="92" width="70" height="18"/>' + cl(f'M{x},224 L{x},80') + weld(x, 210)
    b += ext(150, 80, 150, 58) + ext(260, 80, 260, 58) + dim(150, 64, 260, 64, 'Branch pitch', ly=50)
    b += ext(520, 92, 625, 92) + ext(565, 240, 625, 240) + dim(615, 92, 615, 240, '', ly=0) + txt(630, 80, 'Centre to face', 'end', A)
    b += lead(450, 270, 560, 330, 'Header pipe, sized for total flow', 'end') + lead(560, 255, 470, 360, 'End cap or blind flange', 'start')[:0] + lead(582, 252, 600, 360, 'End cap', 'end')
    b += lead(150, 212, 110, 350, 'Set-on, set-in or extruded branch', 'start')
    return svg(b)

def d_nozzle():
    b = f'<path d="M20,330 Q320,250 620,330" stroke-width="2.4"/><path d="M20,350 Q320,270 620,350" stroke-width="2.4"/>'
    b += '<path d="M220,286 Q320,262 420,286" stroke-width="10" stroke="#C9D3E0"/><path d="M220,281 Q320,257 420,281 M220,291 Q320,267 420,291" stroke-width="1.2"/>'
    b += '<path d="M292,272 L292,150 L280,135 L280,118 M348,272 L348,150 L360,135 L360,118"/><rect x="250" y="100" width="140" height="18"/>' + cl('M320,300 L320,80')
    b += weld(292, 272) + weld(348, 272) + weld(292, 150)
    b += ext(390, 100, 480, 100) + ext(350, 290, 480, 290) + dim(470, 100, 470, 290, '', ly=0) + txt(478, 200, 'Projection', 'start', A) + txt(478, 216, 'shell to flange face', 'start', A, 500)
    b += dim(220, 380, 420, 380, 'Pad diameter', ly=372)
    b += lead(348, 210, 480, 160 - 100, '', 'start')[:0] + lead(292, 220, 150, 200, 'Neck: pipe or forging', 'end')
    b += lead(240, 284, 150, 250, 'Reinforcement pad', 'end') + lead(60, 336, 60, 380, 'Vessel shell')
    return svg(b)

def d_strainer():
    b = '<path d="M311,170 L441,300 L399,342 L269,212" fill="#fff"/><path d="M303,190 L420,307 M281,212 L398,329" stroke-dasharray="6 4" stroke-width="1.2" stroke="' + G + '"/>'
    b += '<path d="M455,296 L465,306 L395,376 L385,366 Z" fill="#fff"/>'
    b += '<rect x="80" y="170" width="440" height="60" fill="#fff"/><rect x="60" y="130" width="20" height="140"/><rect x="520" y="130" width="20" height="140"/>' + cl('M48,200 L552,200')
    b += f'<path d="M150,200 L210,200" stroke="{A}" stroke-width="2" marker-end="url(#ga)"/>' + txt(150, 190, 'Flow', 'start', A)
    b += ext(60, 130, 60, 76) + ext(540, 130, 540, 76) + dim(60, 84, 540, 84, 'Face to face', ly=70)
    b += lead(350, 268, 560, 270 + 0, 'Screen: perforated plate or mesh', 'start')[:0] + lead(300, 250, 250, 320, 'Screen, perforated or mesh', 'end')
    b += lead(390, 370, 330, 385, 'Bolted cover, removable', 'end')
    return svg(b)

def d_sanitary():
    b = '<path d="M40,170 L262,170 M40,230 L262,230 M378,170 L600,170 M378,230 L600,230"/>'
    b += '<path d="M262,170 L272,140 L314,140 L314,260 L272,260 L262,230"/><path d="M378,170 L368,140 L326,140 L326,260 L368,260 L378,230"/>'
    b += f'<rect x="314" y="150" width="12" height="100" fill="#C9D3E0" stroke="{N}" stroke-width="1.2"/>'
    b += '<path d="M250,132 L262,120 L378,120 L390,132 M250,268 L262,280 L378,280 L390,268" stroke-width="2.6"/>' + cl('M28,200 L612,200')
    b += ext(40, 170, 20 + 0, 170)[:0] + dim(70, 170, 70, 230, '', ly=0) + txt(80, 205, 'Tube OD', 'start', A)
    b += ext(420, 140, 470, 140) + ext(420, 260, 470, 260) + dim(460, 140, 460, 260, '', ly=0) + txt(468, 205, 'Ferrule OD', 'start', A)
    b += lead(320, 150, 360, 60, 'Gasket (EPDM, PTFE or FKM)') + lead(300, 120, 200, 60, 'Clamp', 'end') + lead(290, 260, 230, 330, 'Ferrule, welded to the tube', 'end')
    b += txt(320, 372, 'Product-contact surface typically Ra ≤ 0.8 µm', 'middle', N, 500)
    return svg(b)

def d_sfn():
    b = f'<rect x="30" y="120" width="90" height="180" fill="#E9EEF3"/>' + txt(75, 215, 'CDU', 'middle')
    b += '<path d="M120,150 L610,150" stroke-width="3"/><path d="M120,270 L610,270" stroke-width="3" stroke="#5B7BA6"/>'
    for x in (200, 290, 380, 470, 560):
        b += f'<rect x="{x-25}" y="185" width="50" height="50" rx="2"/><path d="M{x-8},150 L{x-8},185 M{x+8},235 L{x+8},270" stroke-width="1.6"/>'
        b += f'<path d="M{x-14},163 L{x-2},171 L{x-2},163 L{x-14},171 Z" fill="{N}" stroke-width="1"/>'
    b += txt(130, 140, 'Supply header', 'start') + txt(130, 292, 'Return header', 'start')
    b += ext(192, 240, 192, 338) + ext(282, 240, 282, 338) + dim(192, 330, 282, 330, 'Branch pitch = rack pitch', lx=300, ly=358, anchor='start')
    b += lead(190, 167, 230, 92, 'Isolation valve at every rack') + txt(610, 128, 'Vent at high points', 'end', N, 500) + txt(610, 300, 'Drain at low points', 'end', N, 500)
    return svg(b)

GEO = {
 'flanges': (d_flange, 'Weld neck flange, front view and section', [
   ('O · outside diameter', 'The full diameter of the flange. Set by size and pressure class in ASME B16.5.'),
   ('Bolt circle', 'The circle through the centres of the bolt holes. Hole count and size rise with class.'),
   ('Raised face', 'The gasket seating area. 2 mm high for Class 150 and 300, 7 mm for 400 and above.'),
   ('Thickness and hub', 'The plate resists bending under bolt load. The tapered hub spreads stress into the pipe.'),
   ('Bore and weld bevel', 'The bore is matched to the pipe schedule so the inside runs flush. The end is bevelled 37.5° for a butt weld.')]),
 'buttweld-fittings': (d_fittings, '90° elbow and concentric reducer', [
   ('A · centre to end', 'From the point where the two end centrelines meet to each weld end. This sets your pipe cut lengths.'),
   ('R · bend radius', 'Long radius elbows bend at 1.5 × NPS, short radius at 1 × NPS. Long radius gives lower pressure drop.'),
   ('H · end to end', 'The overall length of a reducer, fixed for each size pair in ASME B16.9.'),
   ('D1 and D2', 'Large and small end diameters. Concentric reducers share a centreline, eccentric ones keep one side flat.'),
   ('Wall and bevel', 'The wall matches the pipe schedule. Ends are bevelled 37.5° ready for welding.')]),
 'pipes-tubes': (d_pipe, 'Pipe cross-section and length', [
   ('OD · outside diameter', 'Fixed for each nominal size. A 4" pipe is 114.3 mm OD whatever the schedule.'),
   ('Wall thickness', 'Set by the schedule (10S, 40S, 80S…). A thicker wall means a smaller bore at the same OD.'),
   ('ID · bore', 'OD minus twice the wall. This is what carries the flow.'),
   ('Length', 'Supplied in random lengths, usually around 6 m, or cut to the lengths on your list.'),
   ('Ends', 'Plain ends for socket welding or fittings, bevelled ends for butt welding.')]),
 'piping-spools': (d_spool, 'A typical spool: run, branch and elbow', [
   ('Face to centre', 'From a flange face to the centreline of the next leg. These are the numbers on your isometric.'),
   ('Branch position', 'Measured along the run from a fixed face, so the branch lands where the model says.'),
   ('Centre to face', 'The height of a vertical leg from the run centreline to its flange face.'),
   ('Shop welds', 'Each joint gets a number on the weld map, linked to the welder, the procedure and the material heat.'),
   ('Flange orientation', 'Bolt holes straddle the centrelines unless your drawing says otherwise, so spools bolt up without twisting.')]),
 'headers-manifolds': (d_header, 'Header with four branches', [
   ('Header size', 'Chosen for the total flow through all branches, usually larger than any single branch.'),
   ('Branch pitch', 'The spacing between branches, set to match the equipment or lines they feed.'),
   ('Centre to face', 'The height from the header centreline to each branch flange face, held the same along the header.'),
   ('Branch connection', 'Set-on, set-in, branch outlet fitting or extruded outlet, chosen for size ratio and pressure.'),
   ('Ends', 'A flanged inlet at one end and a cap or blind flange at the other, or flanged at both ends.')]),
 'nozzles': (d_nozzle, 'Nozzle on a vessel shell', [
   ('Projection', 'The distance from the shell to the flange face, taken from the vessel drawing.'),
   ('Neck', 'Pipe or a forged long weld neck, with the wall thickness taken from the design calculation.'),
   ('Reinforcement pad', 'A curved plate that replaces the strength lost by cutting the opening. Its diameter and thickness come from the calculation.'),
   ('Orientation and elevation', 'The angle around the shell and the height from the vessel datum, both from the nozzle schedule.'),
   ('Flange', 'Size, class and facing matched to the connecting pipe or instrument.')]),
 'strainers': (d_strainer, 'Y-type strainer', [
   ('Face to face', 'The length the strainer takes up in the line, so it can replace a spool piece.'),
   ('Screen', 'Perforated plate or wire mesh. Its open area is several times the pipe bore, so it doesn’t choke the flow.'),
   ('Leg angle', 'The screen sits in a leg at about 45°, where debris collects away from the flow.'),
   ('Cover and drain', 'A bolted cover lets you pull the screen. Leave room in the layout to do it.'),
   ('End connections', 'Flanged or butt-weld ends, sized and rated to match the line.')]),
 'sanitary-fittings': (d_sanitary, 'Clamp joint in section', [
   ('Tube OD', 'Hygienic tube is sized by outside diameter, for example 1", 1½", 2" or 3".'),
   ('Ferrule', 'A machined end welded to the tube, with a groove that locates the gasket.'),
   ('Gasket', 'EPDM, PTFE or FKM, chosen for the product, temperature and cleaning chemicals.'),
   ('Clamp', 'A hinged clamp pulls the two ferrules together, so the joint opens without tools for cleaning.'),
   ('Surface finish', 'Inside surfaces are polished smooth, typically Ra 0.8 µm or better, so nothing can cling.')]),
 'sfn-data-centre': (d_sfn, 'Secondary fluid network layout', [
   ('Supply and return headers', 'Run from the CDU along the row of racks. Sized for the total coolant flow of that row.'),
   ('Branch pitch', 'Each branch lines up with a rack position, often on a 600 mm pitch, so racks connect without site cutting.'),
   ('Isolation valves', 'One on every branch, so a rack can be serviced while the rest of the row runs.'),
   ('Vents and drains', 'Vents at the high points and drains at the low points, for filling and draining the loop.'),
   ('Cleanliness', 'Spools are cleaned, dried and capped after fabrication, because coolant loops must stay free of particles.')]),
}

MAKE = {
 'flanges': [('Forging', 'A billet is cut and hot forged close to the flange shape, which keeps the grain flowing around the profile.'),
             ('Heat treatment', 'Stainless forgings are solution annealed to restore corrosion resistance, then quenched.'),
             ('Machining', 'Faces, bore, hub and bevel are turned on CNC lathes. The bolt holes are drilled on the bolt circle.'),
             ('Face finish', 'The raised face is given a spiral serrated finish, typically 3.2 to 6.3 µm Ra, so the gasket seals.'),
             ('Marking and checks', 'Grade, size, class and heat number are stamped. Dimensions and finish are checked against the standard.')],
 'buttweld-fittings': [('Material', 'Seamless pipe is used for seamless fittings, plate for welded ones, each traced to its heat.'),
             ('Forming', 'Elbows are hot formed over a mandrel. Tees are pulled out by hydraulic bulging. Reducers are pressed.'),
             ('Heat treatment', 'Fittings are solution annealed after forming, then pickled to clean the surface.'),
             ('Ends and sizing', 'Ends are machined square and bevelled 37.5°. The fitting is sized to the B16.9 dimensions.'),
             ('Marking and checks', 'Grade, size, schedule and heat number are marked. Wall and dimensions are checked before dispatch.')],
 'pipes-tubes': [('Seamless route', 'A solid billet is pierced into a hollow, then rolled or cold drawn down to size.'),
             ('Welded route', 'Strip is formed into a tube and welded along its length by TIG, plasma or laser.'),
             ('Heat treatment', 'The pipe is solution annealed, straightened and pickled.'),
             ('Testing', 'Each length is hydrotested or eddy current tested, as the standard requires.'),
             ('Ends and marking', 'Ends are cut plain or bevelled. Grade, size, schedule and heat number are marked along the length.')],
 'sanitary-fittings': [('Tube and bar', 'Fittings are made from hygienic tube, and ferrules are turned from bar.'),
             ('Forming', 'Bends are formed on a mandrel so the bore stays round. Tees are pulled out or welded.'),
             ('Orbital welding', 'Ferrules and joints are orbital welded with inert gas inside, for a smooth bead.'),
             ('Polishing', 'Inside and outside surfaces are polished to the finish the specification asks for.'),
             ('Cleaning and bagging', 'Parts are cleaned, dried, capped and bagged so they arrive ready to install.')],
}

def section(slug):
    fn, cap, items = GEO[slug]
    dl = ''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in items)
    s = (f'<section class="sec sec--tint" id="geometry" style="scroll-margin-top:90px"><div class="wrap">\n'
         f' <div class="sec__head rv"><p class="num"><i>00</i> Geometry</p><h2 class="h2">Shape and key dimensions</h2></div>\n'
         f' <div class="geo__grid rv"><div class="cas3d" data-model="{slug}"><div class="cas3d__tabs" role="tablist"><button type="button" class="on" data-v="3d">3D model</button><button type="button" data-v="2d">Drawing</button></div><div class="cas3d__stage"><span class="cas3d__hint">Drag to rotate</span></div><figure class="geo__fig">{fn()}<figcaption>{cap}</figcaption></figure></div><dl class="geo__dl">{dl}</dl></div>\n'
         f'</div></section>\n')
    if slug in MAKE:
        st = MAKE[slug]
        li = ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in st)
        s += (f'<section class="sec"><div class="wrap">\n <div class="sec__head rv"><p class="num"><i>00</i> Manufacture</p><h2 class="h2">How it’s made</h2></div>\n'
              f' <ol class="osteps osteps--{len(st)} rv">{li}</ol>\n</div></section>\n')
    return s

TABJS = ('<script>document.querySelectorAll(".cas3d__tabs button").forEach(function(b){b.onclick=function(){var w=b.closest(".cas3d");'
         'w.classList.toggle("show-2d",b.dataset.v=="2d");w.querySelectorAll(".cas3d__tabs button").forEach(function(x){x.classList.toggle("on",x==b)})}})</script>')

def run(OUT):
    for slug in GEO:
        p = os.path.join(OUT, 'products', slug + '.html')
        h = open(p, encoding='utf-8').read()
        i = h.index('<i>03</i>'); i = h.index('</section>', i) + len('</section>\n')
        h = h[:i] + '\n' + section(slug) + h[i:]
        n = [0]
        def ren(m):
            n[0] += 1; return f'<p class="num"><i>{n[0]:02d}</i>'
        a = h.index('<main'); b = h.index('</main>')
        h = h[:a] + re.sub(r'<p class="num"><i>\d\d</i>', ren, h[a:b]) + h[b:]
        h = h.replace('</body>', TABJS + '<script src="/assets/cas3d.js?v=4" defer></script>\n</body>', 1)
        open(p, 'w', encoding='utf-8').write(h)
