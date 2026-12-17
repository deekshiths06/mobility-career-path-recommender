from pathlib import Path
p = Path('frontend/src/components/three/AuthBrainScene.jsx')
s = p.read_text(encoding='utf-8')
s = s.replace("function HoloConnections({ reducedMotion }) {", "function HoloConnections() {", 1)
p.write_text(s, encoding='utf-8')
print('ok')
