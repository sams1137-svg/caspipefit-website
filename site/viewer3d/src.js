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

// --- product models ---
const M = {};
M['flanges'] = () => {
  const a = mesh(wnFlange().geo); at(a, -70, 0, 0, Math.PI / 2 - 0.15, 0, 0.0);
  const b = mesh(wnFlange().geo); at(b, 95, -70, 30, 0, 0, 0);
  return grp(a, b);
};
M['buttweld-fittings'] = () => {
  const ro = 57, ri = 51;
  const e = mesh(elbowG(152, ro, ri)); at(e, -230, -70, 0);
  const red = mesh(lathe([[ri, 0], [ro, 0], [ro, 15], [44.5, 85], [44.5, 100], [38, 100], [38, 85], [ri, 15], [ri, 0]])); at(red, 110, -70, 0);
  const tee = grp(mesh(pipeG(ro, ri, 210).rotateZ(Math.PI / 2).translate(105, 0, 0)), mesh(pipeG(ro, ri, 105)));
  at(tee, 0, 120, -120, -0.9, 0.5, 0);
  return grp(e, red, tee);
};
M['pipes-tubes'] = () => {
  const g = new THREE.Group(), ro = 57, ri = 51, L = 520;
  [[0, 0], [118, 0], [236, 0], [59, 102], [177, 102], [118, 204]].forEach(([x, y]) => g.add(at(mesh(pipeG(ro, ri, L)), x - 118, y - 80, -L / 2, Math.PI / 2, 0, 0)));
  const band = mesh(pipeG(190, 187, 14), steelDark()); at(band, 0, 20, -150, Math.PI / 2, 0, 0); band.scale.set(1, 1, 0.85);
  return g;
};
function wnPair(len, ro, ri) { // pipe of length len along +Y, flanges at both ends
  const g = new THREE.Group(); g.add(mesh(pipeG(ro, ri, len)));
  const f1 = flangeOnPipe(); g.add(at(f1.m, 0, -f1.len + 0, 0)); return g;
}
M['piping-spools'] = () => {
  const ro = 57, ri = 51, g = new THREE.Group();
  const f1 = mesh(wnFlange().geo); at(f1, -300, 0, 0, 0, 0, -Math.PI / 2); g.add(f1); // face at x=-300 facing -X
  g.add(at(mesh(pipeG(ro, ri, 420)), -200, 0, 0, 0, 0, -Math.PI / 2));
  g.add(at(mesh(elbowG(152, ro, ri)), 220, 152, 0, 0, 0, -Math.PI / 2));
  g.add(at(mesh(pipeG(ro, ri, 60)), 372, 152, 0));
  const f2 = mesh(wnFlange().geo); at(f2, 372, 312, 0, Math.PI, 0, 0); g.add(f2);
  g.add(at(mesh(pipeG(44.5, 40, 150)), 0, 0, 0));
  const f3 = mesh(wnFlange({ R: 95, rb: 40, t: 20, n: 4, bc: 76, hd: 19, hub: 62, rn: 44.5, rh: 54, rf: 63 }).geo); at(f3, 0, 232, 0, Math.PI, 0, 0); g.add(f3);
  g.position.set(-30, -110, 0); return g;
};
M['headers-manifolds'] = () => {
  const g = new THREE.Group(), ro = 84, ri = 78;
  g.add(at(mesh(pipeG(ro, ri, 760)), -380, 0, 0, 0, 0, -Math.PI / 2));
  const fi = mesh(wnFlange({ R: 140, rb: 78, t: 26, n: 8, bc: 120, hd: 22, hub: 88, rn: 84, rh: 98, rf: 108 }).geo); at(fi, -480, 0, 0, 0, 0, -Math.PI / 2); g.add(fi);
  const cap = mesh(new THREE.SphereGeometry(ro, SEG, 32, 0, Math.PI * 2, 0, Math.PI / 2)); cap.scale.set(1, 0.5, 1); at(cap, 380, 0, 0, 0, 0, -Math.PI / 2); g.add(cap);
  for (const x of [-240, -80, 80, 240]) {
    g.add(at(mesh(pipeG(44.5, 40, 170)), x, 0, 0));
    g.add(at(mesh(wnFlange({ R: 95, rb: 40, t: 20, n: 4, bc: 76, hd: 19, hub: 62, rn: 44.5, rh: 54, rf: 63 }).geo), x, 252, 0, Math.PI, 0, 0));
  }
  g.position.y = -80; return g;
};
M['nozzles'] = () => {
  const g = new THREE.Group(), Rs = 600;
  const shell = mesh(new THREE.CylinderGeometry(Rs, Rs, 460, 160, 1, true, Math.PI / 2 - 0.45, 0.9)); shell.rotation.z = Math.PI / 2; shell.position.y = -Rs; g.add(shell);
  const pad = mesh(new THREE.CylinderGeometry(Rs + 12, Rs + 12, 200, 160, 1, true, Math.PI / 2 - 0.17, 0.34), steelDark()); pad.rotation.z = Math.PI / 2; pad.position.y = -Rs; g.add(pad);
  g.add(at(mesh(pipeG(57, 51, 200)), 0, -5, 0));
  g.add(at(mesh(wnFlange().geo), 0, 295, 0, Math.PI, 0, 0));
  g.rotation.y = 0.6; return g;
};
M['strainers'] = () => {
  const g = new THREE.Group(), ro = 57, ri = 51;
  g.add(at(mesh(pipeG(ro + 6, ri, 300)), -150, 0, 0, 0, 0, -Math.PI / 2));
  g.add(at(mesh(wnFlange().geo), -250, 0, 0, 0, 0, -Math.PI / 2));
  g.add(at(mesh(wnFlange().geo), 250, 0, 0, 0, 0, Math.PI / 2));
  const leg = mesh(pipeG(52, 46, 200)); at(leg, -10, 0, 0, 0, 0, -Math.PI * 0.75); g.add(leg);
  const d = 200 * Math.SQRT1_2; const cov = mesh(blind(95, 18, 6, 78, 14)); at(cov, -10 + d, -d, 0, 0, 0, -Math.PI * 0.75); g.add(cov);
  g.position.y = 40; return g;
};
M['sanitary-fittings'] = () => {
  const g = new THREE.Group(), ro = 25.4, ri = 23.8;
  const fer = () => lathe([[ri, 0], [ro, 0], [ro, 8], [32, 21], [32, 28.6], [ri, 28.6], [ri, 0]]);
  g.add(at(mesh(pipeG(ro, ri, 130)), -159, 0, 0, 0, 0, -Math.PI / 2));
  g.add(at(mesh(fer()), -29, 0, 0, 0, 0, -Math.PI / 2));
  g.add(at(mesh(fer()), 29, 0, 0, 0, 0, Math.PI / 2));
  g.add(at(mesh(pipeG(ro, ri, 130)), 159, 0, 0, 0, 0, Math.PI / 2));
  g.add(at(mesh(pipeG(33, 23.8, 0.6), navy()), -0.3, 0, 0, 0, 0, -Math.PI / 2));
  const clamp = mesh(lathe([[33, -14], [40, -12], [41, 0], [40, 12], [33, 14], [36, 0], [33, -14]]), steelDark()); at(clamp, 0, 0, 0, 0, 0, Math.PI / 2); g.add(clamp);
  g.add(at(mesh(new THREE.BoxGeometry(14, 22, 16), steelDark()), 0, 48, 0));
  g.scale.setScalar(1.6); return g;
};
M['sfn-data-centre'] = () => {
  const g = new THREE.Group(), ro = 57, ri = 51;
  for (const [y, z] of [[90, 0], [-40, 60]]) {
    g.add(at(mesh(pipeG(ro, ri, 860)), -430, y, z, 0, 0, -Math.PI / 2));
    g.add(at(mesh(wnFlange().geo), -530, y, z, 0, 0, -Math.PI / 2));
  }
  for (const x of [-300, -100, 100, 300]) {
    g.add(at(mesh(pipeG(21, 18, 150)), x, 90, 0, Math.PI / 2, 0, 0));
    g.add(at(mesh(new THREE.SphereGeometry(30, 48, 24)), x, 90, 120));
    g.add(at(mesh(new THREE.BoxGeometry(70, 10, 18), navy()), x, 128, 120));
    g.add(at(mesh(pipeG(21, 18, 110)), x, -40, 60, Math.PI / 2, 0, 0));
  }
  return g;
};

// --- viewer ---
function init(el) {
  const make = M[el.dataset.model]; if (!make) return;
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
