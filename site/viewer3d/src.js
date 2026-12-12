// CAS 3D product viewer (2026-12-12). Procedural models, satin stainless, drag to rotate.
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';

const SEG = 96;
const steel = () => new THREE.MeshPhysicalMaterial({ color: 0xc9ccd0, metalness: 1, roughness: 0.26, clearcoat: 0.2, clearcoatRoughness: 0.5, side: THREE.DoubleSide });
const steelDark = () => new THREE.MeshPhysicalMaterial({ color: 0xa9adb3, metalness: 1, roughness: 0.42, side: THREE.DoubleSide });
const navy = () => new THREE.MeshPhysicalMaterial({ color: 0x012550, metalness: 0.2, roughness: 0.45, clearcoat: 0.6 });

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
  const g = new THREE.ExtrudeGeometry(s, { depth: t, bevelEnabled: true, bevelThickness: 0.8, bevelSize: 0.8, bevelSegments: 2, curveSegments: 72 });
  g.rotateX(-Math.PI / 2); return g; // extrude goes +Y from 0..t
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
  g.add(at(mesh(pipeG(ro, ri, 760)), -380, 0, 0, 0, 0, -Math.PI / 2));
  g.add(at(mesh(wnFlange({ R: 140, rb: 78, t: 26, n: 8, bc: 120, hd: 22, hub: 88, rn: 84, rh: 98, rf: 108 }).geo), -494, 0, 0, 0, 0, -Math.PI / 2));
  const cap = mesh(new THREE.SphereGeometry(ro, SEG, 32, 0, Math.PI * 2, 0, Math.PI / 2)); cap.scale.set(1, 0.5, 1); at(cap, 380, 0, 0, 0, 0, -Math.PI / 2); g.add(cap);
  g.add(bead(ro + 0.5, -380, 0, 0, X1), bead(ro + 0.5, 380, 0, 0, X1));
  const yb = Math.sqrt(ro * ro - 44.5 * 44.5);
  for (const x of [-240, -80, 80, 240]) {
    g.add(at(mesh(pipeG(44.5, 40, 170 - yb)), x, yb, 0));
    g.add(at(mesh(wnFlange({ R: 95, rb: 40, t: 20, n: 4, bc: 76, hd: 19, hub: 62, rn: 44.5, rh: 54, rf: 63 }).geo), x, 252, 0, Math.PI, 0, 0));
    g.add(bead(45, x, 170, 0, Y1), bead(47, x, yb + 4, 0, Y1));
  }
  g.add(mark('SS316L | HEADER H-01 | 6" | HEAT NO. 26K5873-01', ro + 0.4, 24, X1, V(0, 0, 0), 0.55));
  g.position.y = -80; return g;
};
M['nozzles'] = () => {
  const g = new THREE.Group(), Rs = 600;
  const shell = mesh(new THREE.CylinderGeometry(Rs, Rs, 460, 160, 1, true, Math.PI / 2 - 0.45, 0.9)); shell.rotation.z = Math.PI / 2; shell.position.y = -Rs; g.add(shell);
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
  g.add(at(mesh(new THREE.BoxGeometry(14, 22, 16), steelDark()), 0, 50, 0));
  g.add(mark('SS316L | ASTM A270 | 2" OD', ro + 0.3, 7, X1, V(-110, 0, 0), 0.3), mark('SS316L | ASTM A270 | 2" OD', ro + 0.3, 7, X1, V(110, 0, 0), 0.3));
  g.scale.setScalar(1.6); return g;
};
M['sfn-data-centre'] = () => {
  const g = new THREE.Group(), ro = 57, ri = 51;
  for (const [y, z] of [[90, 0], [-50, 70]]) {
    g.add(at(mesh(pipeG(ro, ri, 860)), -430, y, z, 0, 0, -Math.PI / 2));
    g.add(at(mesh(wnFlange().geo), -530, y, z, 0, 0, -Math.PI / 2));
    g.add(bead(ro + 0.5, -430, y, z, X1));
  }
  const zb = Math.sqrt(ro * ro - 21 * 21);
  for (const x of [-300, -100, 100, 300]) {
    g.add(at(mesh(pipeG(21, 18, 150 - zb)), x, 90, zb, Math.PI / 2, 0, 0));
    g.add(at(mesh(new THREE.SphereGeometry(30, 48, 24)), x, 90, 150));
    g.add(at(mesh(new THREE.BoxGeometry(70, 10, 18), navy()), x, 128, 150));
    g.add(at(mesh(pipeG(21, 18, 120 - zb)), x, -50, 70 + zb, Math.PI / 2, 0, 0));
    g.add(bead(23, x, 90, zb + 3, Z1), bead(23, x, -50, 70 + zb + 3, Z1));
  }
  g.add(mark('SS316L | SFN SUPPLY | DN100 | HEAT NO. 26K5873-01', ro + 0.4, 17, X1, V(-200, 90, 0), -0.9));
  return g;
};

// --- viewer ---
async function init(el) {
  const make = M[el.dataset.model]; if (!make) return;
  await markReady; try { await document.fonts.load('600 74px Archivo'); } catch (e) {}
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'low-power' }); } catch (e) { return; }
  if (!renderer.getContext()) return;
  const w = el.clientWidth, h = Math.round(w * 0.66);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.setSize(w, h);
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 0.9; renderer.outputColorSpace = THREE.SRGBColorSpace;
  const scene = new THREE.Scene();
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), 0.0).texture;
  const key = new THREE.DirectionalLight(0xffffff, 0.6); key.position.set(300, 600, 400); scene.add(key);
  const obj = make(); scene.add(obj);
  const box = new THREE.Box3().setFromObject(obj), c = box.getCenter(new THREE.Vector3()), sz = box.getSize(new THREE.Vector3()).length();
  obj.position.sub(c);
  // soft contact shadow
  const cv = document.createElement('canvas'); cv.width = cv.height = 128; const cx = cv.getContext('2d');
  const gr = cx.createRadialGradient(64, 64, 4, 64, 64, 64); gr.addColorStop(0, 'rgba(1,37,80,.28)'); gr.addColorStop(1, 'rgba(1,37,80,0)'); cx.fillStyle = gr; cx.fillRect(0, 0, 128, 128);
  const sh = new THREE.Mesh(new THREE.PlaneGeometry(sz * 0.9, sz * 0.5), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(cv), transparent: true, depthWrite: false }));
  sh.rotation.x = -Math.PI / 2; sh.position.y = -(box.max.y - box.min.y) / 2 - 6; scene.add(sh);
  const cam = new THREE.PerspectiveCamera(30, w / h, 1, sz * 10); cam.position.set(sz * 0.6, sz * 0.46, sz * 1.4); cam.lookAt(0, 0, 0);
  const ctl = new OrbitControls(cam, renderer.domElement); ctl.enableZoom = false; ctl.enablePan = false; ctl.enableDamping = true; ctl.autoRotate = true; ctl.autoRotateSpeed = 1.2;
  ctl.minPolarAngle = 0.25; ctl.maxPolarAngle = Math.PI / 2 + 0.1;
  ctl.addEventListener('start', () => { ctl.autoRotate = false; el.classList.add('is-used'); });
  renderer.domElement.style.touchAction = 'pan-y';
  el.querySelector('.cas3d__stage').appendChild(renderer.domElement); el.classList.add('is-3d');
  let vis = true; new IntersectionObserver(es => { vis = es[0].isIntersecting; }).observe(el);
  const loop = () => { requestAnimationFrame(loop); if (!vis) return; ctl.update(); renderer.render(scene, cam); }; loop();
  window.addEventListener('resize', () => { const w2 = el.clientWidth, h2 = Math.round(w2 * 0.66); renderer.setSize(w2, h2); cam.aspect = w2 / h2; cam.updateProjectionMatrix(); });
}
const go = () => document.querySelectorAll('.cas3d[data-model]').forEach(el => {
  const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { io.disconnect(); try { init(el); } catch (e) { console.warn(e); } } }, { rootMargin: '200px' });
  io.observe(el);
});
if (!window.matchMedia || !matchMedia('(prefers-reduced-motion: reduce)').matches || true) (document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', go) : go());
