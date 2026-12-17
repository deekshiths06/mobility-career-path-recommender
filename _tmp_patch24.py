from pathlib import Path
p = Path('frontend/src/components/three/AuthBrainScene.jsx')
s = p.read_text(encoding='utf-8')
old = """function NeuralNetwork({ reducedMotion }) {
  const count = 90;
  const linesGroup = useRef();
  const pointsRef = useRef();
  const { positions, linePositions, speeds } = useMemo(() => {
    const pos = new Float32Array(count * 3);
    const spd = new Float32Array(count);
    const pts = [];
    for (let i = 0; i < count; i += 1) {
      const u = Math.random();
      const v = Math.random();
      const theta = 2 * Math.PI * u;
      const phi = Math.acos(2 * v - 1);
      const r = 0.72 + Math.random() * 0.45;
      const x = r * Math.sin(phi) * Math.cos(theta) * 1.05;
      const y = r * Math.cos(phi) * 0.85;
      const z = r * Math.sin(phi) * Math.sin(theta) * 0.95;
      pos[i * 3] = x;
      pos[i * 3 + 1] = y;
      pos[i * 3 + 2] = z;
      spd[i] = 0.4 + Math.random() * 1.2;
      pts.push(new THREE.Vector3(x, y, z));
    }
    const linePos = [];
    for (let i = 0; i < pts.length; i += 1) {
      for (let j = i + 1; j < pts.length; j += 1) {
        const d = pts[i].distanceTo(pts[j]);
        if (d < 0.55 && linePos.length < 240 * 6) {
          linePos.push(pts[i].x, pts[i].y, pts[i].z, pts[j].x, pts[j].y, pts[j].z);
        }
      }
    }
    return { positions: pos, linePositions: new Float32Array(linePos), speeds: spd };
  }, []);"""
new = """function pseudo(i, seed = 1) {
  const x = Math.sin(i * 127.1 + seed * 311.7) * 43758.5453;
  return x - Math.floor(x);
}

function NeuralNetwork({ reducedMotion }) {
  const count = 90;
  const linesGroup = useRef();
  const pointsRef = useRef();
  const { positions, linePositions, speeds } = useMemo(() => {
    const pos = new Float32Array(count * 3);
    const spd = new Float32Array(count);
    const pts = [];
    for (let i = 0; i < count; i += 1) {
      const u = pseudo(i, 1);
      const v = pseudo(i, 2);
      const theta = 2 * Math.PI * u;
      const phi = Math.acos(2 * v - 1);
      const r = 0.72 + pseudo(i, 3) * 0.45;
      const x = r * Math.sin(phi) * Math.cos(theta) * 1.05;
      const y = r * Math.cos(phi) * 0.85;
      const z = r * Math.sin(phi) * Math.sin(theta) * 0.95;
      pos[i * 3] = x;
      pos[i * 3 + 1] = y;
      pos[i * 3 + 2] = z;
      spd[i] = 0.4 + pseudo(i, 4) * 1.2;
      pts.push(new THREE.Vector3(x, y, z));
    }
    const linePos = [];
    for (let i = 0; i < pts.length; i += 1) {
      for (let j = i + 1; j < pts.length; j += 1) {
        const d = pts[i].distanceTo(pts[j]);
        if (d < 0.55 && linePos.length < 240 * 6) {
          linePos.push(pts[i].x, pts[i].y, pts[i].z, pts[j].x, pts[j].y, pts[j].z);
        }
      }
    }
    return { positions: pos, linePositions: new Float32Array(linePos), speeds: spd };
  }, []);"""
if old not in s:
    print('NOT FOUND')
else:
    p.write_text(s.replace(old, new), encoding='utf-8')
    print('ok')
