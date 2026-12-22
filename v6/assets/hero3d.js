// 히어로 3D: 실제 납품 화면 5장을 시스템의 층처럼 쌓은 판. 한 개 WebGL 컨텍스트, 화면 밖이면 멈춤.
// WebGL이 안 되면 캔버스를 지우고 정지 이미지(.hero3d__poster)를 남긴다.
import * as THREE from './vendor/three.module.min.js';

const canvas = document.querySelector('.hero3d');
const stage = canvas?.parentElement;
const SHOTS = ['img/ad-cuts.jpg', 'img/resale-sheet.jpg', 'img/ins-inquiries.jpg', 'img/erp-admin.jpg', 'img/erp-booking.jpg'];
const W = 4.2, D = 2.62, T = 0.07, GAP = 0.62;   // 판 가로·세로·두께, 층 간격
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

// 스크린샷을 같은 비율(16:10)로 왼쪽 위 기준 크롭 → 층이 가지런하게
function coverTexture(img) {
  const c = document.createElement('canvas'); c.width = 1600; c.height = 1000;
  const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height);
  const s = Math.max(c.width / img.naturalWidth, c.height / img.naturalHeight);
  g.drawImage(img, 0, 0, img.naturalWidth * s, img.naturalHeight * s);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
}
const load = (src) => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });

let running = false, raf = 0;
async function start() {
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false, powerPreference: 'low-power' }); }
  catch { canvas.remove(); return; }
  // 셰이더가 거부되거나 컨텍스트를 잃으면 3D를 걷고 정지 이미지를 보인다
  let dead = false;
  const fallback = () => { dead = true; cancelAnimationFrame(raf); stage.classList.remove('is-3d'); canvas.remove(); };
  renderer.debug.onShaderError = fallback;
  canvas.addEventListener('webglcontextlost', fallback);
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;

  const scene = new THREE.Scene();
  scene.background = new THREE.Color('#0b1626');
  scene.fog = new THREE.Fog('#0b1626', 14, 26);
  const camera = new THREE.PerspectiveCamera(28, 1, 0.1, 60);
  camera.position.set(8.6, 7.4, 8.6); camera.lookAt(0, 0.9, 0);

  scene.add(new THREE.HemisphereLight('#cfdcf0', '#0b1626', 1.1));
  const key = new THREE.DirectionalLight('#ffffff', 1.6); key.position.set(4, 9, 3); scene.add(key);
  const amber = new THREE.PointLight('#f59e0b', 40, 14, 1.6); amber.position.set(-3.2, 1.2, 3.4); scene.add(amber);

  // 바닥 그림자: 방사형 캔버스 텍스처 한 장
  const sc = document.createElement('canvas'); sc.width = sc.height = 256;
  const sg = sc.getContext('2d'); const rg = sg.createRadialGradient(128, 128, 10, 128, 128, 128);
  rg.addColorStop(0, 'rgba(0,0,0,.55)'); rg.addColorStop(1, 'rgba(0,0,0,0)'); sg.fillStyle = rg; sg.fillRect(0, 0, 256, 256);
  const shadow = new THREE.Mesh(new THREE.PlaneGeometry(9, 7), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(sc), transparent: true, depthWrite: false }));
  shadow.rotation.x = -Math.PI / 2; shadow.position.y = -0.6; scene.add(shadow);

  const imgs = await Promise.all(SHOTS.map(load));
  const edge = new THREE.MeshStandardMaterial({ color: '#1d3354', metalness: 0.55, roughness: 0.35 });
  const group = new THREE.Group(); scene.add(group);
  const layers = imgs.map((img, i) => {
    const top = new THREE.MeshBasicMaterial({ map: coverTexture(img), color: '#d5dce6', toneMapped: false });
    // BoxGeometry 면 순서: +x, -x, +y(윗면), -y, +z, -z
    const m = new THREE.Mesh(new THREE.BoxGeometry(W, T, D), [edge, edge, top, edge, edge, edge]);
    m.position.y = i * GAP; group.add(m); return m;
  });
  // 가운데 층 테두리에만 앰버 선 하나: 지금 고객 업무가 놓이는 층
  const ring = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(W + 0.04, T + 0.02, D + 0.04)),
    new THREE.LineBasicMaterial({ color: '#f59e0b' }));
  layers[2].add(ring);

  let w = 0, h = 0;
  function resize() {
    w = stage.clientWidth; h = stage.clientHeight; if (!w || !h) return;
    renderer.setSize(w, h, false); camera.aspect = w / h;
    // 글 상자가 왼쪽 아래에 있으므로, 넓은 화면은 물체를 오른쪽 위로, 세로 화면은 위로 민다
    const wide = w / h > 1.15;
    camera.fov = wide ? 28 : 40;
    camera.setViewOffset(w, h, wide ? -w * 0.2 : 0, wide ? h * 0.06 : h * 0.2, w, h);
    camera.updateProjectionMatrix();
  }
  new ResizeObserver(() => { resize(); if (reduce || !running) draw(performance.now()); }).observe(stage);
  resize();

  let px = 0, py = 0, tx = 0, ty = 0;
  stage.addEventListener('pointermove', (e) => {
    const r = stage.getBoundingClientRect();
    tx = (e.clientX - r.left) / r.width - 0.5; ty = (e.clientY - r.top) / r.height - 0.5;
  });
  stage.addEventListener('pointerleave', () => { tx = ty = 0; });

  function draw(t) {
    const s = reduce ? 0 : t / 1000;
    px += (tx - px) * 0.05; py += (ty - py) * 0.05;
    group.rotation.y = Math.sin(s * 0.18) * 0.12 + px * 0.25;
    group.rotation.x = py * 0.06;
    layers.forEach((m, i) => { m.position.y = i * (GAP + Math.sin(s * 0.6) * 0.06) - 0.4; });
    if (dead) return;
    renderer.render(scene, camera);
    if (!dead) stage.classList.add('is-3d');   // 첫 프레임이 실제로 그려진 뒤에만 정지 이미지를 가린다
  }

  const loop = (t) => { draw(t); if (!dead) raf = requestAnimationFrame(loop); };
  if (reduce) { draw(0); }
  else {
    new IntersectionObserver(([e]) => {
      if (e.isIntersecting && !running) { running = true; raf = requestAnimationFrame(loop); }
      else if (!e.isIntersecting && running) { running = false; cancelAnimationFrame(raf); }
    }).observe(stage);
  }
}

if (canvas && stage) start().catch(() => canvas.remove());
