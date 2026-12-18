// txthree.js TXT.act / TXT.pose / TXT.film, run in node with no browser (December 17th, 2026).
// Usage: node tests/txthree_act.mjs
import { fileURLToPath, pathToFileURL } from 'node:url';
const A = pathToFileURL(fileURLToPath(new URL('../assets', import.meta.url))).href;
const THREE = await import(A + '/js/three.module.min.js');
const { init } = await import(A + '/js/txthree.js');
const TXT = init(THREE);
const R = { scene: new THREE.Scene(), renderer: { render() { R.n = (R.n || 0) + 1; } }, camera: null };
const arm = new THREE.Group(); arm.rotation.z = 0.2; const fan = new THREE.Group(); const cart = new THREE.Group(); cart.position.set(1, 0, 2);
const light = new THREE.PointLight(0xffffff, 3); const lamp = new THREE.Mesh(new THREE.BoxGeometry(), new THREE.MeshStandardMaterial({ emissive: 0xffffff })); lamp.material.emissiveIntensity = 2;
TXT.act(R, arm, 'swing', { amp: 0.5, period: 2 }); TXT.act(R, fan, 'spin', { speed: 3 }); TXT.act(R, cart, 'drive', { dir: [1, 0, 0], speed: 2, span: 5 });
TXT.act(R, light, 'blink', { period: 1, duty: 0.5, low: 0.1 }); TXT.act(R, lamp, 'blink', { period: 1, duty: 0.5, low: 0 });
const snap = () => JSON.stringify([arm.rotation.z, fan.rotation.y, cart.position.toArray(), light.intensity, lamp.material.emissiveIntensity].map(v => Array.isArray(v) ? v.map(x => +x.toFixed(6)) : +v.toFixed(6)));
let bad = 0; const ok = (n, c, d) => { console.log((c ? 'ok   ' : 'FAIL ') + n + (d ? '  (' + d + ')' : '')); bad += !c; };
TXT.pose(R, 0); const rest = snap();
ok('t = 0 is the rest pose, so the plate opens on the released slide', rest === JSON.stringify([0.2, 0, [1, 0, 2], 3, 2]), rest);
TXT.pose(R, 0.5); const a = snap(); TXT.pose(R, 3.7); TXT.pose(R, 0.5);
ok('a frame is a function of t alone', snap() === a, a);
ok('the arm swings', Math.abs(arm.rotation.z - 0.7) < 1e-6, arm.rotation.z);
TXT.pose(R, 0.75); ok('the light switches off in the second half of its period', Math.abs(light.intensity - 0.3) < 1e-6 && lamp.material.emissiveIntensity === 0);
TXT.pose(R, 3); ok('a drive wraps at its span', Math.abs(cart.position.x - 2) < 1e-6, cart.position.x);
let threw = false; try { TXT.act(R, arm, 'wiggle'); } catch (e) { threw = true; } ok('an unknown kind is refused', threw);
globalThis.window = {}; globalThis.document = { getElementById: () => ({ width: 10, height: 10, getContext: () => ({ setTransform() {}, clearRect() {} }) }) };
let dev = 0; const m = TXT.film(R, { develop: () => { dev++; }, seconds: 6 });
await m.frame(1.25); ok('txMotion poses, renders and develops each frame', R.n === 1 && dev === 1 && m.seconds === 6);
let threw2 = false; try { TXT.film({ _txActors: [] }, { develop() {} }); } catch (e) { threw2 = true; } ok('a film with nothing rigged is refused', threw2);
console.log(bad ? bad + ' FAILED' : 'txthree act self-test: PASS'); process.exit(bad ? 1 : 0);
