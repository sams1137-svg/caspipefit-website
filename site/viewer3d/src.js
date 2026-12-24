// CAS 3D product viewer (2026-12-12). Procedural models, satin stainless, drag to rotate.
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';

const SEG = 96;
const steel = () => new THREE.MeshPhysicalMaterial({ color: 0xc9ccd0, metalness: 1, roughness: 0.26, clearcoat: 0.2, clearcoatRoughness: 0.5, side: THREE.DoubleSide });
const steelDark = () => new THREE.MeshPhysicalMaterial({ color: 0xa9adb3, metalness: 1, roughness: 0.42, side: THREE.DoubleSide });
const navy = () => new THREE.MeshPhysicalMaterial({ color: 0x002569, metalness: 0.2, roughness: 0.45, clearcoat: 0.6 });

// --- primitives (Y is the axis) ---
function lathe(pts, seg = SEG) { return new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg); }
function pipeG(ro, ri, len) { return lathe([[ri, 0], [ro, 0], [ro, len], [ri, len], [ri, 0]]); }
function plateG(R, rb, t, holes) { // ring plate with bolt holes, extruded along Y
  const s = new THREE.Shape(); s.absarc(0, 0, R, 0, Math.PI * 2, false);
  if (rb > 0) { const h = new THREE.Path(); h.absarc(0, 0, rb, 0, Math.PI * 2, true); s.holes.push(h); }
  if (holes) for (let k = 0; k < holes.n; k++) {
    const a = Math.PI / holes.n + k * 2 * Math.PI / holes.n, h = new THREE.Path();
    h.absarc(holes.bc * Math.cos(a), holes.bc * Math.sin(a), holes.d / 2, 0, Math.PI * 2, true); s.holes.push(h);
  }
  const g = new THREE.ExtrudeGeometry(s, { depth: t, bevelEnabled: true, bevelThickness: 0.8, bevelSize: 0.8, bevelSegments: 2, curveSegments: 160 });
  g.rotateX(-Math.PI / 2); // extrude goes +Y from 0..t
  // smooth outer rim: the extruded side is faceted, so wrap it in a finely segmented lathe band
  const rim = lathe([[R + 0.2, -0.8], [R + 1, 0], [R + 1, t], [R + 0.2, t + 0.8]], 256).toNonIndexed();
  return mergeGeometries([g.index ? g.toNonIndexed() : g, rim]);
}
// weld neck flange; face at y=0 facing -Y, neck going +Y. sizes loosely after a 4" Class 150
function wnFlange(o = {}) {
  const R = o.R || 114, rb = o.rb || 51, t = o.t || 24, n = o.n || 8, bc = o.bc || 95, hd = o.hd || 19, hub = o.hub || 76, rn = o.rn || 57, rh = o.rh || 68, rf = o.rf || 79;
  const gs = [];
  gs.push(plateG(rf, rb, 2, null).translate(0, -2, 0));        // raised face
  gs.push(plateG(R, rb, t, { n, bc, d: hd }));                  // plate
  gs.push(lathe([[rh, t], [rn, t + hub - 6], [rn, t + hub - 2], [rn - 3, t + hub], [rb, t + hub]])); // hub outside + bevel
  gs.push(lathe([[rb, t + hub], [rb, -2]]));                    // bore
  return { geo: mergeGeometries(gs.map(g => g.index ? g.toNonIndexed() : g)), len: t + hub, rn, rb };
}
function blind(R, t, n, bc, hd) { return plateG(R, 0, t, { n, bc, d: hd }); }
function elbowG(R, ro, ri, ang = Math.PI / 2) { // in XY plane, starts at (R,0) going +Y, centre at origin
  const curve = new THREE.Curve(); curve.getPoint = (u, v = new THREE.Vector3()) => v.set(R * Math.cos(u * ang), R * Math.sin(u * ang), 0);
  const a = new THREE.TubeGeometry(curve, 64, ro, SEG, false), b = new THREE.TubeGeometry(curve, 64, ri, SEG, false);
  const ring = (u) => { const g = new THREE.RingGeometry(ri, ro, SEG), t = curve.getTangent(u).normalize(), p = curve.getPoint(u);
    g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 0, 1), t)); g.translate(p.x, p.y, p.z); return g; };
  const r1 = ring(0), r2 = ring(1);
  return mergeGeometries([a, b, r1, r2].map(g => g.index ? g.toNonIndexed() : g));
}
function mesh(g, m) { const x = new THREE.Mesh(g, m || steel()); x.castShadow = true; return x; }
function grp(...xs) { const g = new THREE.Group(); xs.forEach(x => g.add(x)); return g; }
function at(o, x, y, z, rx = 0, ry = 0, rz = 0) { o.position.set(x, y, z); o.rotation.set(rx, ry, rz); return o; }
function flangeOnPipe(o) { const f = wnFlange(o); return { m: mesh(f.geo), len: f.len }; }


// --- weld beads and laser marks ---
const Z = new THREE.Vector3(0, 0, 1), Yv = new THREE.Vector3(0, 1, 0);
function bead(r, x, y, z, axis) { // torus around an axis
  const g = new THREE.TorusGeometry(r, 3.2, 10, 96); g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(Z, axis.clone().normalize()));
  const m = mesh(g, new THREE.MeshPhysicalMaterial({ color: 0xb9b4aa, metalness: 1, roughness: 0.5 })); m.position.set(x, y, z); return m;
}
let MARK_IMG = null;
const markReady = new Promise(res => { const im = new Image(); im.onload = () => { MARK_IMG = im; res(); }; im.onerror = () => res(); im.src = '/assets/cas-mark.png'; });
function markCanvas(text) {
  const H = 160, f = '600 74px Archivo, Inter, Arial, sans-serif', c = document.createElement('canvas'), x = c.getContext('2d');
  x.font = f; const parts = text.split('|').map(t => t.trim());
  const lw = MARK_IMG ? Math.round(H * 0.82 * MARK_IMG.width / MARK_IMG.height) : 0, gap = 44;
  let W = lw + 20; parts.forEach(p => { W += gap * 2 + x.measureText(p).width; });
  c.width = Math.ceil(W); c.height = H; x.font = f; x.textBaseline = 'middle';
  const col = 'rgba(38,41,46,0.88)';
  if (MARK_IMG) { const t = document.createElement('canvas'); t.width = lw; t.height = Math.round(H * 0.82); const tx = t.getContext('2d');
    tx.drawImage(MARK_IMG, 0, 0, t.width, t.height); tx.globalCompositeOperation = 'source-in'; tx.fillStyle = col; tx.fillRect(0, 0, t.width, t.height); x.drawImage(t, 0, H * 0.09); }
  let cx = lw + 20; x.fillStyle = col; x.strokeStyle = col; x.lineWidth = 5;
  parts.forEach(p => { x.beginPath(); x.moveTo(cx + gap, H * 0.2); x.lineTo(cx + gap, H * 0.8); x.stroke(); cx += gap * 2; x.fillText(p, cx, H * 0.53); cx += x.measureText(p).width; });
  return c;
}
// mode 'along': text runs along the cylinder axis; 'around': text runs around the circumference
function mark(text, r, hgt, axis, pos, spin = 0, mode = 'along', flip = false) {
  const c = markCanvas(text), asp = c.width / c.height, tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  let geo;
  if (mode === 'along') { const L = hgt * asp, th = hgt / r; geo = new THREE.CylinderGeometry(r, r, L, 48, 1, true, -th / 2, th);
    tex.center.set(0.5, 0.5); tex.rotation = Math.PI / 2; tex.repeat.set(1, 1); }
  else { const th = hgt * asp / r; geo = new THREE.CylinderGeometry(r, r, hgt, 96, 1, true, -th / 2, th); }
  // fix UV mirroring: cylinder u runs the other way when seen from outside
  tex.wrapS = THREE.RepeatWrapping; if (flip) tex.rotation += Math.PI;
  const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, side: THREE.FrontSide }));
  const g = new THREE.Group(); m.rotation.y = spin; g.add(m); g.quaternion.setFromUnitVectors(Yv, axis.clone().normalize()); g.position.copy(pos); return g;
}
const V = (x, y, z) => new THREE.Vector3(x, y, z), X1 = V(1, 0, 0), Y1 = V(0, 1, 0), Z1 = V(0, 0, 1);

// --- product models ---
const M = {};
const F4 = '4" 150#';
M['flanges'] = () => {
  const a = grp(mesh(wnFlange().geo), mark('F316L | ASTM A182 | WN RF ' + F4, 114.8, 15, Y1, V(0, 12, 0), 0, 'around'));
  at(a, -150, 40, -60, Math.PI / 2 - 0.12, 0, 0);
  const b = grp(mesh(wnFlange().geo), mark('F316L | ASTM A182 | WN RF ' + F4, 114.8, 15, Y1, V(0, 12, 0), 0, 'around'));
  at(b, 150, -60, 90, 0, 0.35, 0);
  return grp(a, b);
};
M['buttweld-fittings'] = () => {
  const ro = 57, ri = 51;
  const e = mesh(elbowG(152, ro, ri)); at(e, -260, -70, 0);
  const red = grp(mesh(lathe([[ri, 0], [ro, 0], [ro, 15], [44.5, 85], [44.5, 100], [38, 100], [38, 85], [ri, 15], [ri, 0]]))); at(red, 170, -70, 40);
  const run = pipeG(ro, ri, 230).rotateZ(Math.PI / 2).translate(115, 0, 0);
  const tee = grp(mesh(run), mesh(pipeG(ro, ri, 115).translate(0, 0, 0)), mark('WP316L-S | ASTM A403 | 4" SCH 40S', ro + 0.4, 19, X1, V(0, 0, 0), 0.0));
  at(tee, -10, 130, -170, -0.9, 0.35, 0);
  return grp(e, red, tee);
};
M['pipes-tubes'] = () => {
  const g = new THREE.Group(), ro = 57, ri = 51, L = 560;
  [[0, 0], [118, 0], [236, 0], [59, 102], [177, 102], [118, 204]].forEach(([x, y], k) => {
    const p = grp(mesh(pipeG(ro, ri, L)));
    if (k >= 3 || k === 2) p.add(mark('TP316L | ASTM A312 | 4" SCH 40S | HEAT NO. 26K5873-01', ro + 0.4, 16, Y1, V(0, L / 2, 0), 2.2, 'along', true));
    g.add(at(p, x - 118, y - 80, -L / 2, Math.PI / 2, 0, 0));
  });
  return g;
};
M['piping-spools'] = () => {
  const ro = 57, ri = 51, g = new THREE.Group();
  g.add(at(mesh(wnFlange().geo), -300, 0, 0, 0, 0, -Math.PI / 2));
  g.add(at(mesh(pipeG(ro, ri, 420)), -200, 0, 0, 0, 0, -Math.PI / 2));
  g.add(at(mesh(elbowG(152, ro, ri)), 220, 152, 0, 0, 0, -Math.PI / 2));
  g.add(at(mesh(pipeG(ro, ri, 60)), 372, 152, 0));
  g.add(at(mesh(wnFlange().geo), 372, 312, 0, Math.PI, 0, 0));
  const yb = Math.sqrt(ro * ro - 44.5 * 44.5);
  g.add(at(mesh(pipeG(44.5, 40, 150 - yb)), 0, yb, 0));
  g.add(at(mesh(wnFlange({ R: 95, rb: 40, t: 20, n: 4, bc: 76, hd: 19, hub: 62, rn: 44.5, rh: 54, rf: 63 }).geo), 0, 232, 0, Math.PI, 0, 0));
  g.add(bead(ro + 0.5, -200, 0, 0, X1), bead(ro + 0.5, 220, 0, 0, X1), bead(ro + 0.5, 372, 152, 0, Y1), bead(ro + 0.5, 372, 212, 0, Y1), bead(44.5 + 0.5, 0, 150, 0, Y1), bead(46, 0, yb + 3, 0, Y1));
  g.add(mark('SS316L | SPOOL NO. SP-0107 | DN100 | HEAT NO. 26K5873-01', ro + 0.4, 19, X1, V(-10, 0, 0), 0.25));
  g.position.set(-30, -110, 0); return g;
};
M['headers-manifolds'] = () => {
  const g = new THREE.Group(), ro = 84, ri = 78;
  g.add(at(mesh(pipeG(ro, ri, 900)), -450, 0, 0, 0, 0, -Math.PI / 2));
  g.add(at(mesh(wnFlange({ R: 140, rb: 78, t: 26, n: 8, bc: 120, hd: 22, hub: 88, rn: 84, rh: 98, rf: 108 }).geo), -564, 0, 0, 0, 0, -Math.PI / 2));
  const cap = mesh(new THREE.SphereGeometry(ro, SEG, 32, 0, Math.PI * 2, 0, Math.PI / 2)); cap.scale.set(1, 0.5, 1); at(cap, 450, 0, 0, 0, 0, -Math.PI / 2); g.add(cap);
  g.add(bead(ro + 0.5, -450, 0, 0, X1), bead(ro + 0.5, 450, 0, 0, X1));
  const yb = Math.sqrt(ro * ro - 44.5 * 44.5);
  for (const x of [-330, -110, 110, 330]) { // 220 pitch > 190 flange OD, so flanges never touch
    g.add(at(mesh(pipeG(44.5, 40, 170 - yb)), x, yb, 0));
    g.add(at(mesh(wnFlange({ R: 95, rb: 40, t: 20, n: 4, bc: 76, hd: 19, hub: 62, rn: 44.5, rh: 54, rf: 63 }).geo), x, 252, 0, Math.PI, 0, 0));
    g.add(bead(45, x, 170, 0, Y1), bead(47, x, yb + 4, 0, Y1));
  }
  g.add(mark('SS316L | HEADER H-01 | 6" | HEAT NO. 26K5873-01', ro + 0.4, 24, X1, V(0, 0, 0), 0.55));
  g.position.y = -80; return g;
};
M['nozzles'] = () => {
  const g = new THREE.Group(), Rs = 600;
  const shell = mesh(new THREE.CylinderGeometry(Rs, Rs, 380, 160, 1, true, Math.PI / 2 - 0.36, 0.72)); shell.rotation.z = Math.PI / 2; shell.position.y = -Rs; g.add(shell);
  const pad = mesh(new THREE.CylinderGeometry(Rs + 12, Rs + 12, 200, 160, 1, true, Math.PI / 2 - 0.17, 0.34), steelDark()); pad.rotation.z = Math.PI / 2; pad.position.y = -Rs; g.add(pad);
  g.add(at(mesh(pipeG(57, 51, 190)), 0, 5, 0));
  g.add(at(mesh(wnFlange().geo), 0, 295, 0, Math.PI, 0, 0));
  g.add(bead(57.5, 0, 195, 0, Y1), bead(60, 0, 15, 0, Y1));
  g.add(mark('N1 | SS316L | ' + F4, 57.4, 13, Y1, V(0, 105, 0), 0.6));
  g.rotation.y = 0.6; return g;
};
M['strainers'] = () => {
  const g = new THREE.Group(), ro = 57, ri = 51;
  g.add(at(mesh(pipeG(ro, ri, 300)), -150, 0, 0, 0, 0, -Math.PI / 2));
  g.add(at(mesh(wnFlange().geo), -250, 0, 0, 0, 0, -Math.PI / 2));
  g.add(at(mesh(wnFlange().geo), 250, 0, 0, 0, 0, Math.PI / 2));
  const d0 = 40, dir = V(Math.SQRT1_2, -Math.SQRT1_2, 0), L = 190;
  const leg = mesh(pipeG(52, 46, L)); leg.quaternion.setFromUnitVectors(Y1, dir); leg.position.copy(dir.clone().multiplyScalar(d0)).add(V(-40, 0, 0)); g.add(leg);
  const end = leg.position.clone().add(dir.clone().multiplyScalar(L));
  const cv = mesh(blind(95, 18, 6, 78, 14)); cv.quaternion.setFromUnitVectors(Y1, dir); cv.position.copy(end); g.add(cv);
  g.add(bead(ro + 0.5, -150, 0, 0, X1), bead(ro + 0.5, 150, 0, 0, X1));
  g.add(mark('SS316L | Y-STRAINER | ' + F4 + ' | TAG ST-0102', ro + 0.4, 17, X1, V(0, 0, 0), 0.0));
  g.position.y = 60; return g;
};
M['sanitary-fittings'] = () => {
  const g = new THREE.Group(), ro = 25.4, ri = 23.8;
  const fer = () => lathe([[ri, 0], [ro, 0], [ro, 8], [32, 21], [32, 28.6], [ri, 28.6], [ri, 0]]);
  g.add(at(mesh(pipeG(ro, ri, 130)), -159, 0, 0, 0, 0, -Math.PI / 2));
  g.add(at(mesh(fer()), -29.2, 0, 0, 0, 0, -Math.PI / 2));
  g.add(at(mesh(fer()), 29.2, 0, 0, 0, 0, Math.PI / 2));
  g.add(at(mesh(pipeG(ro, ri, 130)), 159, 0, 0, 0, 0, Math.PI / 2));
  g.add(at(mesh(pipeG(32, 23.8, 1.2), navy()), -0.6, 0, 0, 0, 0, -Math.PI / 2));
  const clamp = mesh(lathe([[33.5, -15], [41, -12], [42, 0], [41, 12], [33.5, 15], [37, 0], [33.5, -15]]), steelDark()); at(clamp, 0, 0, 0, 0, 0, Math.PI / 2); g.add(clamp);
  for (const zz of [-8, 8]) g.add(at(mesh(new THREE.BoxGeometry(14, 16, 6), steelDark()), 0, 47, zz));       // clamp lugs
  g.add(at(mesh(new THREE.CylinderGeometry(3.5, 3.5, 44, 16), steelDark()), 0, 50, 6, Math.PI / 2, 0, 0)); // bolt through lugs
  g.add(at(mesh(new THREE.BoxGeometry(26, 10, 6), steelDark()), 0, 50, 26));                                 // wing nut
  g.add(at(mesh(new THREE.CylinderGeometry(5, 5, 22, 16), steelDark()), 0, -45, 0, Math.PI / 2, 0, 0));      // hinge
  g.add(mark('SS316L | ASTM A270 | 2" OD', ro + 0.3, 7, X1, V(-110, 0, 0), 0.3), mark('SS316L | ASTM A270 | 2" OD', ro + 0.3, 7, X1, V(110, 0, 0), 0.3));
  g.scale.setScalar(1.6); return g;
};
M['sfn-data-centre'] = () => {
  const g = new THREE.Group(), ro = 57, ri = 51, L = 860, rb = 21;
  const zb = Math.sqrt(ro * ro - rb * rb);
  const valve = (x, y) => { // inline ball valve on a branch running along +Z
    const v = new THREE.Group();
    v.add(at(mesh(lathe([[rb, 0], [27, 0], [27, 10], [33, 18], [33, 42], [27, 50], [27, 60], [rb, 60], [rb, 0]])), 0, 0, 0, Math.PI / 2, 0, 0)); // body, axis Z
    v.add(at(mesh(new THREE.CylinderGeometry(6, 6, 22, 24), steelDark()), 0, 42, 30));
    const lever = mesh(new THREE.BoxGeometry(14, 6, 86), navy()); at(lever, 0, 54, 62); v.add(lever);
    return at(v, x, y, 0);
  };
  for (const [y, tag] of [[130, 'SUPPLY'], [-130, 'RETURN']]) {
    g.add(at(mesh(pipeG(ro, ri, L)), -L / 2, y, 0, 0, 0, -Math.PI / 2));
    g.add(at(mesh(wnFlange().geo), -L / 2 - 100, y, 0, 0, 0, -Math.PI / 2));
    const cap = mesh(new THREE.SphereGeometry(ro, SEG, 32, 0, Math.PI * 2, 0, Math.PI / 2)); cap.scale.set(1, 0.5, 1); g.add(at(cap, L / 2, y, 0, 0, 0, -Math.PI / 2));
    g.add(bead(ro + 0.5, -L / 2, y, 0, X1), bead(ro + 0.5, L / 2, y, 0, X1));
    for (const x of [-270, -90, 90, 270]) {
      g.add(at(mesh(pipeG(rb, 18, 90 - zb)), x, y, zb, Math.PI / 2, 0, 0));          // nipple from header to valve
      const v = valve(x, y); v.position.z = 90; g.add(v);
      g.add(at(mesh(pipeG(rb, 18, 40)), x, y, 150, Math.PI / 2, 0, 0));             // outlet to rack hose
      g.add(at(mesh(lathe([[18, 0], [rb, 0], [32, 6], [32, 13], [18, 13], [18, 0]])), x, y, 190, Math.PI / 2, 0, 0)); // ferrule end
      g.add(bead(rb + 1.5, x, y, zb + 2, Z1));
    }
    g.add(mark('SS316L | SFN ' + tag + ' | DN100 | HEAT NO. 26K5873-01', ro + 0.4, 17, X1, V(-60, y, 0), -0.9));
  }
  return g;
};


// --- single-product variants, chosen from a dropdown ---
const MF = (t) => mark(t, 114.8, 15, Y1, V(0, 12, 0), 0, 'around');
function loft(rFn, offFn, len, n = 48) { // tube whose radius and centre offset vary along Y; returns outer surface geometry
  const pts = [], idx = [], S = SEG;
  for (let i = 0; i <= n; i++) { const t = i / n, r = rFn(t), o = offFn(t), y = t * len;
    for (let j = 0; j <= S; j++) { const a = j / S * Math.PI * 2; pts.push(r * Math.cos(a), y, o + r * Math.sin(a)); } }
  for (let i = 0; i < n; i++) for (let j = 0; j < S; j++) { const a = i * (S + 1) + j, b = a + S + 1; idx.push(a, b, a + 1, b, b + 1, a + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pts, 3)); g.setIndex(idx); g.computeVertexNormals(); return g;
}
function soFlange(o = {}) { // slip-on: bore = pipe OD, short hub
  const R = 114, rb = o.rb || 58.5, t = 24;
  return mergeGeometries([plateG(79, rb, 2, null).translate(0, -2, 0), plateG(R, rb, t, { n: 8, bc: 95, d: 19 }), lathe([[78, t], [68, t + 24], [rb, t + 24]]), lathe([[rb, t + 24], [rb, -2]])].map(g => g.index ? g.toNonIndexed() : g));
}
function threads(r, y0, y1) { const g = new THREE.Group(); for (let y = y0; y < y1; y += 3.2) g.add(at(mesh(new THREE.TorusGeometry(r, 0.9, 6, 64), steelDark()), 0, y, 0, Math.PI / 2, 0, 0)); return g; }
const VAR = {
 'flanges': [
  ['Weld neck (WN)', () => grp(mesh(wnFlange().geo), MF('F316L | ASTM A182 | WN RF ' + F4))],
  ['Slip-on (SO)', () => grp(mesh(soFlange()), MF('F316L | ASTM A182 | SO RF ' + F4))],
  ['Blind (BL)', () => grp(mesh(mergeGeometries([plateG(79, 0, 2, null).translate(0, -2, 0), plateG(114, 0, 24, { n: 8, bc: 95, d: 19 })].map(g => g.index ? g.toNonIndexed() : g))), MF('F316L | ASTM A182 | BLIND RF ' + F4))],
  ['Socket weld (SW)', () => { const R = 76, t = 18; const g = mergeGeometries([plateG(46, 31, 2, null).translate(0, -2, 0), plateG(R, 31, t, { n: 4, bc: 60, d: 16 }), lathe([[42, t], [33, t + 30], [24, t + 30]]), lathe([[24, t + 30], [24, 12], [30.5, 12], [30.5, -2]])].map(g => g.index ? g.toNonIndexed() : g));
    return grp(mesh(g), mark('F316L | SW RF 150# | 2"', R + 0.6, 11, Y1, V(0, 9, 0), 0, 'around')); }],
  ['Threaded (TH)', () => grp(mesh(soFlange()), threads(58, 2, 46), MF('F316L | ASTM A182 | THD RF ' + F4))],
  ['Lap joint + stub end', () => { const lj = mesh(mergeGeometries([plateG(114, 61, 24, { n: 8, bc: 95, d: 19 }), lathe([[78, 24], [68, 40], [61, 40]])].map(g => g.index ? g.toNonIndexed() : g)));
    const st = mesh(lathe([[51, 160], [57, 160], [57, 12], [70, 4], [76, 0], [76, -10], [51, -10], [51, 160]]));
    return grp(at(lj, 0, 0, 0), at(st, 0, -12, 0), MF('F316L | LJ 150# | 4"')); }],
  ['Long weld neck (LWN)', () => grp(mesh(mergeGeometries([plateG(79, 51, 2, null).translate(0, -2, 0), plateG(114, 51, 24, { n: 8, bc: 95, d: 19 }), lathe([[70, 24], [60, 60], [60, 260], [51, 260]]), lathe([[51, 260], [51, -2]])].map(g => g.index ? g.toNonIndexed() : g))), MF('F316L | LWN RF ' + F4))],
  ['Spectacle blind', () => { const disc = plateG(79, 0, 22, null), ring = plateG(79, 51, 22, null), web = new THREE.BoxGeometry(70, 22, 40).translate(0, 11, 0);
    return grp(at(mesh(disc), -105, 0, 0), at(mesh(ring), 105, 0, 0), mesh(web), mark('SS316L | SPEC. BLIND 4" 150#', 79.5, 12, Y1, V(-105, 11, 0), 0.3, 'around')); }],
 ],
 'buttweld-fittings': [
  ['90° long radius elbow', () => grp(mesh(elbowG(152, 57, 51)))],
  ['45° elbow', () => grp(mesh(elbowG(152, 57, 51, Math.PI / 4)))],
  ['Equal tee', () => grp(mesh(pipeG(57, 51, 230).rotateZ(Math.PI / 2).translate(115, 0, 0)), mesh(pipeG(57, 51, 115)), mesh(lathe(Array.from({ length: 13 }, (_, i) => { const y = 66 * i / 12; return [57 + 7 * Math.pow(1 - y / 66, 2), y]; }))), mark('WP316L-S | ASTM A403 | 4" SCH 40S', 57.4, 15, X1, V(0, 0, 0), 0.3))],
  ['Concentric reducer', () => grp(mesh(lathe([[51, 0], [57, 0], [57, 15], [44.5, 85], [44.5, 102], [38, 102], [38, 85], [51, 15], [51, 0]])), mark('WP316L | CONC. 4"×3"', 57.4, 9, Y1, V(0, 8, 0), 0.3, 'around'))],
  ['Eccentric reducer', () => { const len = 102, rf = t => t < .15 ? 57 : t > .83 ? 44.5 : 57 - (t - .15) / .68 * 12.5, of = t => 57 - rf(t);
    const og = loft(rf, of, len), ig = loft(t => rf(t) - 6, of, len);
    const r1 = new THREE.RingGeometry(51, 57, SEG); r1.rotateX(Math.PI / 2); const r2 = new THREE.RingGeometry(38.5, 44.5, SEG); r2.rotateX(Math.PI / 2); r2.translate(0, len, 12.5);
    return grp(mesh(og), mesh(ig), mesh(r1), mesh(r2), mark('WP316L | ECC. 4"×3"', 57.4, 9, Y1, V(0, 7, 0), 0.3, 'around')); }],
  ['Cap', () => { const pts = []; for (let i = 0; i <= 24; i++) { const a = i / 24 * Math.PI / 2; pts.push([57 * Math.cos(a), 40 + 32 * Math.sin(a)]); }
    return grp(mesh(lathe([[51, 0], [57, 0], [57, 40], ...pts.slice(1)])), mark('WP316L | CAP 4"', 57.4, 9, Y1, V(0, 18, 0), 0.3, 'around')); }],
  ['Stub end', () => grp(mesh(lathe([[51, 150], [57, 150], [57, 12], [70, 4], [76, 0], [76, -8], [51, -8], [51, 150]])), mark('WP316L | STUB END 4"', 57.4, 11, Y1, V(0, 80, 0), 0.3))],
 ],
 'strainers': [
  ['Y-type strainer', M['strainers']],
  ['Basket strainer', () => { const g = new THREE.Group(), ro = 57;
    g.add(at(mesh(pipeG(110, 104, 300)), 0, -150, 0));
    g.add(at(mesh(blind(140, 22, 8, 122, 16)), 0, 150, 0));
    g.add(at(mesh(new THREE.SphereGeometry(110, SEG, 24, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2)), 0, -150, 0));
    for (const sgn of [-1, 1]) { g.add(at(mesh(pipeG(ro, 51, 120)), sgn * 100, 40, 0, 0, 0, -sgn * Math.PI / 2)); g.add(at(mesh(wnFlange().geo), sgn * 320, 40, 0, 0, 0, sgn * Math.PI / 2)); g.add(bead(ro + 0.5, sgn * 220, 40, 0, X1)); }
    g.add(mark('SS316L | BASKET STRAINER | ' + F4, 110.5, 18, Y1, V(0, -40, 0), 0.4));
    return g; }],
 ],
 'nozzles': [
  ['Set-on nozzle with pad', M['nozzles']],
  ['Long weld neck nozzle', () => { const g = new THREE.Group(), Rs = 600;
    const shell = mesh(new THREE.CylinderGeometry(Rs, Rs, 380, 160, 1, true, Math.PI / 2 - 0.36, 0.72)); shell.rotation.z = Math.PI / 2; shell.position.y = -Rs; g.add(shell);
    g.add(at(mesh(mergeGeometries([plateG(79, 51, 2, null).translate(0, -2, 0), plateG(114, 51, 24, { n: 8, bc: 95, d: 19 }), lathe([[80, 24], [68, 75], [68, 300], [51, 300]]), lathe([[51, 300], [51, -2]])].map(x => x.index ? x.toNonIndexed() : x))), 0, 300, 0, Math.PI, 0, 0));
    g.add(bead(71, 0, 6, 0, Y1)); g.add(mark('N2 | F316L | LWN ' + F4, 68.4, 13, Y1, V(0, 140, 0), 0.6)); g.rotation.y = 0.6; return g; }],
 ],
 'pipes-tubes': [
  ['Pipe bundle', M['pipes-tubes']],
  ['Single pipe, bevelled ends', () => grp(at(mesh(lathe([[51, 0], [53, 0], [57, 4], [57, 596], [53, 600], [51, 600], [51, 0]])), 0, -300, 0), mark('TP316L | ASTM A312 | 4" SCH 40S | HEAT NO. 26K5873-01', 57.4, 16, Y1, V(0, 0, 0), 0.4))],
 ],
 'sanitary-fittings': [
  ['Clamp joint', M['sanitary-fittings']],
  ['Clamp 90° elbow', () => { const ro = 25.4, ri = 23.8, g = new THREE.Group();
    g.add(mesh(elbowG(76, ro, ri)));
    const fer = () => lathe([[ri, 0], [ro, 0], [ro, 8], [32, 21], [32, 28.6], [ri, 28.6], [ri, 0]]);
    g.add(at(mesh(fer()), 76, 0, 0, Math.PI, 0, 0)); g.add(at(mesh(fer()), 0, 76, 0, 0, 0, Math.PI / 2));
    g.scale.setScalar(2.2); return g; }],
 ],
 'piping-spools': [
  ['Branch spool with elbow', M['piping-spools']],
  ['Straight flanged spool', () => { const g = new THREE.Group(), ro = 57;
    g.add(at(mesh(pipeG(ro, 51, 500)), -250, 0, 0, 0, 0, -Math.PI / 2));
    g.add(at(mesh(wnFlange().geo), -350, 0, 0, 0, 0, -Math.PI / 2)); g.add(at(mesh(wnFlange().geo), 350, 0, 0, 0, 0, Math.PI / 2));
    g.add(bead(ro + 0.5, -250, 0, 0, X1), bead(ro + 0.5, 250, 0, 0, X1));
    g.add(mark('SS316L | SPOOL NO. SP-0108 | DN100 | HEAT NO. 26K5873-01', ro + 0.4, 18, X1, V(0, 0, 0), 0.25)); return g; }],
 ],
};
VAR['showcase'] = [['SFN header', M['sfn-data-centre']], ['Piping spool', M['piping-spools']], ['Header', M['headers-manifolds']], ['Strainer', M['strainers']], ['Nozzle', M['nozzles']], ['Flanges', M['flanges']]];
for (const k in M) if (!VAR[k]) VAR[k] = [['', M[k]]];

// --- viewer ---
async function init(el) {
  const vars = VAR[el.dataset.model]; if (!vars) return;
  await markReady; try { await document.fonts.load('600 74px Archivo'); } catch (e) {}
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'low-power' }); } catch (e) { return; }
  if (!renderer.getContext()) return;
  const AR = +(el.dataset.aspect || 0.66); const w = el.clientWidth, h = Math.round(w * AR);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.setSize(w, h);
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 0.9; renderer.outputColorSpace = THREE.SRGBColorSpace;
  const scene = new THREE.Scene();
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), 0.0).texture;
  const key = new THREE.DirectionalLight(0xffffff, 0.6); key.position.set(300, 600, 400); scene.add(key);
  const cv = document.createElement('canvas'); cv.width = cv.height = 128; const cx = cv.getContext('2d');
  const gr = cx.createRadialGradient(64, 64, 4, 64, 64, 64); gr.addColorStop(0, 'rgba(78,74,73,.28)'); gr.addColorStop(1, 'rgba(78,74,73,0)'); cx.fillStyle = gr; cx.fillRect(0, 0, 128, 128);
  const sh = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(cv), transparent: true, depthWrite: false })); sh.rotation.x = -Math.PI / 2; scene.add(sh);
  const cam = new THREE.PerspectiveCamera(30, w / h, 1, 100000);
  const ctl = new OrbitControls(cam, renderer.domElement); ctl.enableZoom = false; ctl.enablePan = false; ctl.enableDamping = true; ctl.autoRotate = true; ctl.autoRotateSpeed = 1.2;
  ctl.minPolarAngle = 0.25; ctl.maxPolarAngle = Math.PI / 2 + 0.1;
  ctl.addEventListener('start', () => { ctl.autoRotate = false; el.classList.add('is-used'); });
  let obj = null;
  const show = (i) => {
    if (obj) { scene.remove(obj); obj.traverse(o => { if (o.geometry) o.geometry.dispose(); }); }
    obj = vars[i][1](); scene.add(obj);
    const box = new THREE.Box3().setFromObject(obj), c = box.getCenter(new THREE.Vector3()), sz = box.getSize(new THREE.Vector3()).length();
    obj.position.sub(c);
    sh.scale.set(sz * 0.9, sz * 0.5, 1); sh.position.y = -(box.max.y - box.min.y) / 2 - 6;
    cam.position.set(sz * 0.6, sz * 0.46, sz * 1.4); cam.near = sz / 50; cam.far = sz * 10; cam.updateProjectionMatrix(); ctl.target.set(0, 0, 0); ctl.update();
  };
  show(0);
  if (vars.length > 1) {
    const sel = document.createElement('select'); sel.className = 'cas3d__sel'; sel.setAttribute('aria-label', 'Choose a product type');
    vars.forEach((v, i) => { const o = document.createElement('option'); o.value = i; o.textContent = v[0]; sel.appendChild(o); });
    sel.addEventListener('change', () => { show(+sel.value); ctl.autoRotate = true; el.classList.remove('show-2d'); el.querySelectorAll('.cas3d__tabs button').forEach(b => b.classList.toggle('on', b.dataset.v === '3d')); });
    const tabs = el.querySelector('.cas3d__tabs'); (tabs ? tabs.parentNode.insertBefore(sel, tabs.nextSibling) : el.prepend(sel));
  }
  renderer.domElement.style.touchAction = 'pan-y';
  el.querySelector('.cas3d__stage').appendChild(renderer.domElement); el.classList.add('is-3d');
  let vis = true; new IntersectionObserver(es => { vis = es[0].isIntersecting; }).observe(el);
  const loop = () => { requestAnimationFrame(loop); if (!vis) return; ctl.update(); renderer.render(scene, cam); }; loop();
  window.addEventListener('resize', () => { const w2 = el.clientWidth, h2 = Math.round(w2 * AR); renderer.setSize(w2, h2); cam.aspect = w2 / h2; cam.updateProjectionMatrix(); });
}
const go = () => document.querySelectorAll('.cas3d[data-model]').forEach(el => {
  const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { io.disconnect(); try { init(el); } catch (e) { console.warn(e); } } }, { rootMargin: '200px' });
  io.observe(el);
});
if (!window.matchMedia || !matchMedia('(prefers-reduced-motion: reduce)').matches || true) (document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', go) : go());
