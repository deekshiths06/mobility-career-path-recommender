from pathlib import Path
p = Path('frontend/src/components/three/AuthBrainScene.jsx')
s = p.read_text(encoding='utf-8')
old = """function FloatingParticles({ reducedMotion }) {
  const ref = useRef();
  const count = 70;
  const positions = useMemo(() => {
    const arr = new Float32Array(count * 3);
    for (let i = 0; i < count; i += 1) {
      arr[i * 3] = (Math.random() - 0.5) * 7;
      arr[i * 3 + 1] = (Math.random() - 0.5) * 5.2;
      arr[i * 3 + 2] = (Math.random() - 0.5) * 3.5;
    }
    return arr;
  }, []);"""
new = """function FloatingParticles({ reducedMotion }) {
  const ref = useRef();
  const count = 70;
  const positions = useMemo(() => {
    const arr = new Float32Array(count * 3);
    for (let i = 0; i < count; i += 1) {
      arr[i * 3] = (pseudo(i, 11) - 0.5) * 7;
      arr[i * 3 + 1] = (pseudo(i, 12) - 0.5) * 5.2;
      arr[i * 3 + 2] = (pseudo(i, 13) - 0.5) * 3.5;
    }
    return arr;
  }, []);"""
if old not in s:
    print('NOT FOUND')
else:
    p.write_text(s.replace(old, new), encoding='utf-8')
    print('ok')
